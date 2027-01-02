// Browser verification for the CMMMech tree, 2026-12-15. Input: local or hosted Pages base URL.
// Reports counts and a tested record after checking the published category memberships and destinations.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { chromium } = require("playwright");

async function checkLists(page, records, requests) {
  assert.deepEqual(requests, [], "Overview must work before any record list loads");
  const categories = page.locator(".mt-category");
  const first = page.locator(".mt-record").first();
  await page.locator(".mt-group").focus();
  await page.keyboard.press("Tab");
  assert.ok(await categories.first().evaluate(a => a === document.activeElement));
  await page.keyboard.press("Enter");
  await first.waitFor();
  assert.equal(requests.length, 1);
  assert.match(requests[0], /\/tree\/[^/]+-1\.json$/);
  const category = page.url();
  await page.keyboard.press("Tab");
  assert.ok(await first.evaluate(a => a === document.activeElement));
  await page.keyboard.press("Enter");
  await page.locator(".mt-primary-id").waitFor();
  const selected = page.url();
  assert.equal(requests.length, 1, "A listed record already has its native URL");
  await page.goBack();
  await first.waitFor();
  assert.equal(page.url(), category);
  await page.goForward();
  await page.locator(".mt-primary-id").waitFor();
  assert.equal(page.url(), selected);
  assert.equal(await page.locator(".mt-category[aria-current]").getAttribute("href"), new URL(category).hash);

  for (const link of await categories.all()) {
    const kind = await link.locator("span").first().textContent();
    const members = records.filter(r => r.category === kind)
      .sort((a, b) => a.label.localeCompare(b.label) || a.id.localeCompare(b.id));
    await link.click();
    for (let start = 0; start < members.length; start += 50) {
      if (start) await page.getByRole("link", {name: "Next", exact: true}).click();
      await first.waitFor();
      const actual = await page.locator(".mt-record").evaluateAll(links =>
        links.map(a => [a.firstChild.textContent, a.querySelector(".mt-id").textContent]));
      assert.deepEqual(actual, members.slice(start, start + 50).map(r => [r.label, r.id]));
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    }
  }
  assert.ok(requests.every(name => name.includes("/tree/")));
}

async function checkSkip(page, url, scripted = true) {
  await page.goto(url);
  if (scripted) await page.locator(".mt-primary-id").waitFor();
  await page.keyboard.press("Tab");
  await page.keyboard.press("Enter");
  assert.equal(page.url(), scripted ? url : new URL("#main-content", url).href);
  assert.ok(await page.locator("main:focus-visible").count());
  const title = page.locator("main h1");
  const hasRing = () => title.evaluate(el => {
    const style = getComputedStyle(el);
    return style.outlineStyle !== "none" && parseFloat(style.outlineWidth) > 0;
  });
  assert.ok(await hasRing(), "Skip should visibly mark the page title");
  if (scripted) assert.equal(await page.locator(".mt-primary-id").textContent(), "cmmmech:cobaltite");
  await page.keyboard.press("Tab");
  assert.equal(await hasRing(), false, "The title ring should follow keyboard focus");
}

async function checkHistory(page, url) {
  async function visibleFocus(target) {
    const visible = await target.evaluate(async el => {
      // Let the browser finish restoring the scroll position before checking focus.
      let last = scrollY;
      for (let still = 0; still < 4;) {
        await new Promise(requestAnimationFrame);
        still = scrollY === last ? still + 1 : 0;
        last = scrollY;
      }
      const box = el.getBoundingClientRect();
      return el === document.activeElement && box.top >= 0 && box.bottom <= innerHeight;
    });
    assert.ok(visible, "Expected visible focus on " + target);
  }

  await page.goto(url);
  const next = page.getByRole("link", {name: "Next", exact: true});
  await next.focus();
  await visibleFocus(next);
  await page.keyboard.press("Enter");
  const heading = number => page.locator(".mt-heading").filter({hasText: "Page " + number + " of"});
  await visibleFocus(heading(3));
  for (const [action, number] of [["goBack", 2], ["goForward", 3]]) {
    await page[action]();
    await visibleFocus(heading(number));
    await page.keyboard.press("Tab");
    await visibleFocus(page.locator(".mt-record").first());
  }
}

async function check(browser, base, width, checkLocalFiles) {
  const page = await browser.newPage({viewport: {width, height: 850}});
  const errors = [];
  page.on("pageerror", error => errors.push(error.message));
  try {
    const response = await page.request.get(new URL("index.json", base).href);
    assert.ok(response.ok());
    const records = (await response.json()).map(row => ({
      id: row.id, label: row.name, group: "Materials", category: row.material_kind.replaceAll("_", " "), page: row.page,
    }));
    assert.equal(new Set(records.map(row => row.id)).size, records.length);
    const counts = new Map();
    for (const row of records) {
      if (checkLocalFiles) assert.ok(fs.existsSync(path.join(__dirname, "../../pages", row.page)), row.page);
      const route = new URLSearchParams({group: row.group, category: row.category}).toString();
      counts.set(route, (counts.get(route) || 0) + 1);
    }
    const minerals = new URL("catalogue-tree.html#group=Materials&category=mineral&page=2", base).href;
    const plain = await browser.newPage({viewport: page.viewportSize(), javaScriptEnabled: false});
    try { await checkSkip(plain, minerals, false); }
    finally { await plain.close(); }
    await checkSkip(page, minerals + "&record=cmmmech%3Acobaltite");
    await page.goto("about:blank");
    await checkHistory(page, minerals);
    await page.goto(new URL("index.html", base).href);
    const requests = [];
    page.on("request", request => {
      const file = new URL(request.url()).pathname;
      if (file.endsWith(".json")) requests.push(file);
    });
    await page.getByRole("link", {name: "Explore the material tree"}).click();
    await page.locator(".mt-chart-link").first().waitFor();
    await page.getByRole("link", {name: "Material tree overview", exact: true}).focus();
    const actual = await page.locator(".mt-category").evaluateAll(links => links.map(link => [
      link.hash.slice(1), Number(link.querySelector(".mt-count").textContent.replaceAll(",", "")),
    ]));
    assert.equal(actual.length, counts.size);
    assert.deepEqual(new Map(actual), counts);
    await checkLists(page, records, requests);
    await page.goto(new URL("catalogue-tree.html", base).href);
    await page.reload(); // Cold ID lookup, before any list has populated the cache.
    const row = records[0];
    const lookup = page.getByRole("textbox", {name: "Open a record by ID"});
    for (const id of ["cmmmech:cobalt", "cmmmech:cobaltite", "cmmmech:cobal"]) {
      await lookup.fill(id);
      await lookup.press("Enter");
      const match = records.find(r => r.id === id);
      if (match) {
        await page.waitForFunction(id => document.querySelector(".mt-primary-id")?.textContent === id, id);
        assert.equal(await page.locator(".mt-source").getAttribute("href"), new URL(match.page, base).href);
      } else {
        await page.getByText("This identifier has no local record.", {exact: true}).waitFor();
      }
    }
    await lookup.fill(row.id);
    await lookup.press("Enter");
    const full = page.getByRole("link", {name: "Open full record"});
    await full.waitFor();
    assert.equal(await page.locator(".mt-primary-id").textContent(), row.id);
    const selected = page.url();
    const target = new URL(row.page, base).href;
    assert.equal(await full.getAttribute("href"), target);
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
    const [nativeResponse] = await Promise.all([
      page.waitForResponse(response => response.url() === target && response.request().isNavigationRequest()),
      page.waitForURL(url => url.href === target), full.click(),
    ]);
    assert.ok(nativeResponse.ok(), target);
    assert.ok((await page.locator("h1").textContent()).includes(row.label));
    await page.goBack();
    await full.waitFor();
    assert.equal(page.url(), selected);
    await page.reload();
    await full.waitFor();
    assert.equal(await page.locator(".mt-primary-id").textContent(), row.id);
    const [category, size] = [...counts].find(([, count]) => count > 50) || counts.entries().next().value;
    const route = new URL("catalogue-tree.html#" + category + (size > 50 ? "&page=2" : ""), base);
    await page.goto("about:blank");
    const coldPage = await page.goto(route.href + "&record=missing");
    assert.ok(coldPage?.ok(), "Expected a fresh tree document for the missing identifier.");
    await page.getByRole("link", {name: "Return to category"}).click();
    await page.locator(".mt-record").first().waitFor();
    assert.equal(page.url(), route.href);
    assert.deepEqual(errors, []);
    console.log(width + "px: " + records.length + " indexed records, " + counts.size
      + " category counts and " + row.id + " HTTP navigation verified."
      + (checkLocalFiles ? " All indexed files exist in the local build." : ""));
  } finally { await page.close(); }
}
async function main() {
  const {parseArgs} = require("node:util");
  const {values, positionals} = parseArgs({
    options: {"local-files": {type: "boolean"}}, allowPositionals: true,
  });
  if (positionals.length !== 1) throw new Error("Pass one Pages directory or tree page URL.");
  const base = new URL(positionals[0]);
  if (base.pathname.endsWith(".html")) base.pathname = new URL(".", base).pathname;
  if (!base.pathname.endsWith("/")) base.pathname += "/";
  base.search = "";
  base.hash = "";
  const checkLocalFiles = values["local-files"];
  if (checkLocalFiles && !["localhost", "127.0.0.1", "[::1]"].includes(base.hostname)) {
    throw new Error("--local-files requires the URL of the local preview.");
  }
  const browser = await chromium.launch({executablePath: process.env.BROWSER});
  try { for (const width of [320, 390, 1280]) await check(browser, base, width, checkLocalFiles); }
  finally { await browser.close(); }
}
main().catch(error => { console.error(error); process.exitCode = 1; });
