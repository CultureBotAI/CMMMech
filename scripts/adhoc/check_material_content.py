"""Check CMMMech content facets against material records and generated pages (fleet #663, 2026-12-12).

Reads the current checkout and prints a distribution for each optional section.
Pass --check-site to verify the generated table, strip marks and linked detail sections.
"""

import argparse
import re
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

import yaml

ROOT = Path(__file__).resolve().parents[2]
KEYS = ('criticality', 'symbol', 'diagram')


class MaterialRows(HTMLParser):
    def __init__(self, material_prefix):
        super().__init__()
        self.rows = {}
        self.current = None
        self.material_prefix = material_prefix

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'tr' and 'data-content-vector' in attrs:
            self.current = (attrs['data-content-vector'], {})
        elif self.current and tag == 'a':
            slug = Path(attrs.get('href', '')).stem
            assert attrs['href'] == self.material_prefix + slug + '.html', attrs['href']
            assert slug not in self.rows, slug
            self.rows[slug] = self.current
        elif self.current and 'data-feature' in attrs:
            self.current[1][attrs['data-feature']] = attrs['data-state']

    def handle_endtag(self, tag):
        if tag == 'tr':
            self.current = None


def check_browser(url, expected):
    from playwright.sync_api import expect, sync_playwright

    with sync_playwright() as runner:
        browser = runner.chromium.launch(channel='chrome')
        for width in (1280, 390):
            page = browser.new_page(viewport={'width': width, 'height': 850})
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.goto(url + '?entry=pilot')
            panel = page.locator('.content-filters')
            panel.locator('summary').focus()
            page.keyboard.press('Enter')
            expect(panel).to_have_attribute('open', '')
            rows = page.locator('#record-table tbody tr:visible')

            def select(key, state):
                page.locator(f'[data-content-filter="{key}"]').select_option(state)

            def matches(criteria):
                wanted = sorted(slug for slug, vector in expected.items()
                                if all(vector[i] == code for i, code in criteria.items()))
                expect(page.locator('#record-count')).to_have_text(f'{len(wanted)} of {len(expected)} materials shown')
                actual = rows.evaluate_all("rs => rs.map(r=>r.querySelector('a').pathname.split('/').pop().slice(0, -5))")
                assert sorted(actual) == wanted

            for i, key in enumerate(KEYS):
                for state, code in [('present', '+'), ('missing', '-')]:
                    select(key, state)
                    matches({i: code})
                select(key, '')
            select('criticality', 'missing')
            select('diagram', 'present')
            matches({0: '-', 2: '+'})
            page.select_option('#record-sort', 'name-desc')
            bookmark = page.url
            page.reload()
            expect(page).to_have_url(bookmark)
            matches({0: '-', 2: '+'})
            rows.first.locator('a').first.click()
            expect(page.locator('figure.causal-diagram').first).to_be_visible()
            page.go_back()
            matches({0: '-', 2: '+'})
            page.fill('#record-query', '<irrelevant>')
            expect(page.locator('#record-empty')).to_be_visible()
            page.locator('#record-filters [type=reset]').click()
            matches({})
            page.goto(url + '?content-diagram=unassessed')
            expect(page.locator('#record-empty')).to_be_visible()
            expect(page.locator('[data-content-filter="diagram"]')).to_have_value('unassessed')
            expect(page.locator('option[data-bookmark]:checked')).to_have_count(1)
            page.locator('#record-filters [type=reset]').click()
            matches({})
            expect(page.locator('option[data-bookmark]')).to_have_count(0)
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            assert not errors, errors
            page.close()
        degraded = browser.new_page()
        degraded.route('**/record-facets.js', lambda route: route.abort())
        degraded.goto(url + '?content-diagram=present&from=retry')
        expect(degraded.locator('#content-unavailable')).to_be_visible()
        expect(degraded.locator('#record-table tbody tr:visible')).to_have_count(0)
        expect(degraded.locator('#record-count')).to_be_hidden()
        degraded.locator('#content-unavailable').evaluate("""node => {
          window.statusChanges = 0;
          new MutationObserver(changes => window.statusChanges += changes.length)
              .observe(node, {childList: true, characterData: true, subtree: true});
        }""")
        degraded.fill('#record-query', 'no-material-by-this-name')
        expect(degraded.locator('#record-empty')).to_be_hidden()
        assert degraded.evaluate('window.statusChanges') == 0
        assert 'content-diagram=present' in degraded.url
        degraded.locator('#record-filters [type=reset]').click()
        expect(degraded.locator('#record-empty')).to_be_hidden()
        expect(degraded).to_have_url(url + '?from=retry')
        degraded.unroute('**/record-facets.js')
        degraded.reload()
        expect(degraded.locator('#record-count')).to_have_text(f'{len(expected)} of {len(expected)} materials shown')
        expect(degraded.locator('#content-unavailable')).to_be_hidden()
        degraded.close()
        kind = min((ROOT / 'pages/kinds').glob('*.html'), key=lambda page: page.stat().st_size)
        route_url = urljoin(url, 'kinds/' + kind.name)
        for fault in ('invalid vector', 'missing control', 'missing panel', 'unknown bookmark'):
            page = browser.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            if fault != 'unknown bookmark':
                def change_document(route):
                    response = route.fetch()
                    if fault == 'invalid vector':
                        pattern, replacement = r'data-content-vector="[+?/-]+"', 'data-content-vector="invalid"'
                    elif fault == 'missing control':
                        pattern, replacement = r'<label><span>IMA mineral symbol</span>.*?</label>', ''
                    else:
                        pattern, replacement = r'<details class="content-filters".*?</details>', ''
                    html, changes = re.subn(pattern, replacement, response.text(), count=1, flags=re.S)
                    assert changes == 1
                    route.fulfill(response=response, body=html)
                page.route(route_url + '*', change_document)
            clean = route_url + '?ref=reader&content-layout=list'
            signed = clean + '&content-symbol=' + ('future' if fault == 'unknown bookmark' else 'present')
            page.goto(signed)
            expect(page).to_have_url(signed)
            expect(page.locator('#content-unavailable')).to_contain_text('selected content filters are unavailable')
            expect(page.locator('#record-table tbody tr:visible')).to_have_count(0)
            expect(page.locator('#record-count')).to_be_hidden()
            page.get_by_role('button', name='Clear filters').click()
            expect(page).to_have_url(clean)
            expect(page.locator('#record-table tbody tr:visible').first).to_be_visible()
            if fault == 'invalid vector':
                expect(page.get_by_text('Content assessment unavailable', exact=True)).to_be_visible()
            page.locator('#record-query').fill('no-record-by-this-name')
            expect(page.locator('#record-empty')).to_be_visible()
            assert not errors, errors
            page.close()
        offline = browser.new_page(java_script_enabled=False)
        offline.goto(url)
        assert offline.locator('[data-content-vector] .mech-content-strip[aria-label]').count() == len(expected)
        link = offline.locator('#record-table tbody tr a').first
        target = urljoin(url, link.get_attribute('href'))
        link.click()
        expect(offline).to_have_url(target)
        browser.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check-site', action='store_true')
    parser.add_argument('--url', help='Browse URL for Chrome checks')
    args = parser.parse_args()
    expected = {}
    subsets = defaultdict(set)
    for file in sorted((ROOT / 'data/records').glob('*.yaml')):
        doc = yaml.load(file.read_bytes(), Loader=yaml.CSafeLoader)
        values = (doc.get('criticality'), doc.get('ima_symbol'), doc.get('causal_graphs'))
        expected[file.stem] = ''.join('+' if value else '-' for value in values)
        subsets['kinds/' + doc.get('material_kind', 'other') + '.html'].add(file.stem)
        for mechanism in doc.get('mechanisms') or []:
            if mechanism.get('process'):
                subsets['processes/' + mechanism['process'] + '.html'].add(file.stem)
    print(f'{len(expected)} material records')
    for i, key in enumerate(KEYS):
        print(key, dict(Counter(vector[i] for vector in expected.values())))
    if args.check_site:
        reader = MaterialRows('materials/')
        reader.feed((ROOT / 'pages/browse.html').read_text())
        assert reader.rows.keys() == expected.keys()
        for slug, vector in expected.items():
            actual, cells = reader.rows[slug]
            assert actual == vector, slug
            assert cells == {key: 'present' if code == '+' else 'missing' for key, code in zip(KEYS, vector)}, slug
            detail = (ROOT / 'pages/materials' / (slug + '.html')).read_text()
            assert ('<figure class="causal-diagram">' in detail) == (vector[2] == '+'), slug
            assert ('title="IMA Mineral Symbol"' in detail) == (vector[1] == '+'), slug
            assert ('<h2>Criticality Designations</h2>' in detail) == (vector[0] == '+'), slug
        pages = ROOT / 'pages'
        files = {path.relative_to(pages).as_posix()
                 for folder in ('kinds', 'processes') for path in (pages / folder).glob('*.html')}
        listed = set(re.findall(r'href="((?:kinds|processes)/[^"/]+\.html)"', (pages / 'index.html').read_text()))
        assert listed and files == listed, files.symmetric_difference(listed)
        for name in listed:
            members = subsets[name]
            assert members, name
            subset = MaterialRows('../materials/')
            subset.feed((pages / name).read_text())
            assert subset.rows == {slug: reader.rows[slug] for slug in members}, name
        print(f'{len(listed)} subset tables match their source membership, links and strips')
    if args.url:
        check_browser(args.url, expected)


if __name__ == '__main__':
    main()
