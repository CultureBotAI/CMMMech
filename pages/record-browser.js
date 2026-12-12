/* CMMMech client-side record filtering */
(function () {
  'use strict';
  var form = document.getElementById('record-filters');
  if (!form) return;
  var panel = form.querySelector('.content-filters');
  var profile = document.getElementById('content-profile');
  var content = panel && profile && window.MechContentFacets &&
    window.MechContentFacets.create(JSON.parse(profile.textContent));
  var controls = content ? Array.from(panel.querySelectorAll('[data-content-filter]')) : [];
  var labels = content ? JSON.parse(panel.dataset.stateLabels) : {};
  if (panel && !content) {
    panel.hidden = true;
    document.getElementById('content-unavailable').hidden = false;
  }
  var query = document.getElementById('record-query');
  var kind = document.getElementById('record-kind');
  var mechanism = document.getElementById('record-mechanism');
  var criticality = document.getElementById('record-criticality');
  var sortSelect = document.getElementById('record-sort');
  var count = document.getElementById('record-count');
  var empty = document.getElementById('record-empty');
  var tbody = document.querySelector('#record-table tbody');
  var rows = Array.from(document.querySelectorAll('#record-table tbody tr')).map(function (row, idx) {
    var strip = row.querySelector('.mech-content-strip');
    return {
      row: row,
      idx: idx,
      name: row.dataset.name || (row.textContent || '').trim().toLowerCase(),
      text: (row.textContent.replace(strip ? strip.textContent : '', '') + ' ' + (row.dataset.search || '')).toLowerCase(),
      vector: row.dataset.contentVector,
      kind: row.dataset.kind || '',
      mechanism: (row.dataset.mechanisms || '').split(' '),
      mechCount: parseInt(row.dataset.mechCount || '0', 10) || 0,
      orgCount: parseInt(row.dataset.orgCount || '0', 10) || 0,
      critical: row.dataset.critical || ''
    };
  });

  function readUrlParams() {
    var params = new URLSearchParams(window.location.search);
    controls.forEach(function (control) {
      var state = params.get('content-' + control.dataset.contentFilter);
      control.value = Object.hasOwn(labels, state) ? state : '';
      if (control.selectedIndex < 0) control.add(new Option(labels[state] + ' (0)', state, false, true));
      if (control.value) control.closest('details').open = true;
    });
    if (query && params.has('q')) query.value = params.get('q') || '';
    if (kind && params.has('kind')) kind.value = params.get('kind') || '';
    if (mechanism && params.has('process')) mechanism.value = params.get('process') || '';
    if (criticality && params.has('criticality')) criticality.value = params.get('criticality') || '';
    if (sortSelect && params.has('sort')) sortSelect.value = params.get('sort') || 'name-asc';
  }

  function syncUrlParams() {
    if (!window.history || !window.history.replaceState) return;
    var params = new URLSearchParams(window.location.search);
    var qVal = query ? query.value.trim() : '';
    var kVal = kind ? kind.value : '';
    var mVal = mechanism ? mechanism.value : '';
    var cVal = criticality ? criticality.value : '';
    var sVal = sortSelect ? sortSelect.value : 'name-asc';
    controls.forEach(function (control) {
      var key = 'content-' + control.dataset.contentFilter;
      if (control.value) params.set(key, control.value);
      else params.delete(key);
    });

    if (qVal) params.set('q', qVal); else params.delete('q');
    if (kVal) params.set('kind', kVal); else params.delete('kind');
    if (mVal) params.set('process', mVal); else params.delete('process');
    if (cVal) params.set('criticality', cVal); else params.delete('criticality');
    if (sVal && sVal !== 'name-asc') params.set('sort', sVal); else params.delete('sort');

    var qs = params.toString();
    var newUrl = window.location.pathname + (qs ? '?' + qs : '') + window.location.hash;
    window.history.replaceState(null, '', newUrl);
  }

  function sortRows(mode) {
    if (!tbody) return;
    var sorted = rows.slice().sort(function (a, b) {
      if (mode === 'name-desc') return b.name.localeCompare(a.name);
      if (mode === 'mechs-desc') return (b.mechCount - a.mechCount) || a.name.localeCompare(b.name);
      if (mode === 'orgs-desc') return (b.orgCount - a.orgCount) || a.name.localeCompare(b.name);
      if (mode === 'kind-asc') return a.kind.localeCompare(b.kind) || a.name.localeCompare(b.name);
      if (mode === 'crit-desc') {
        var ac = a.critical === 'true' ? 0 : 1;
        var bc = b.critical === 'true' ? 0 : 1;
        return (ac - bc) || a.name.localeCompare(b.name);
      }
      return a.name.localeCompare(b.name) || (a.idx - b.idx);
    });
    sorted.forEach(function (item) {
      tbody.appendChild(item.row);
    });
  }

  function apply() {
    var term = query ? query.value.trim().toLowerCase() : '';
    var selectedKind = kind ? kind.value : '';
    var selectedMech = mechanism ? mechanism.value : '';
    var selectedCrit = criticality ? criticality.value : '';
    var selectedSort = sortSelect ? sortSelect.value : 'name-asc';
    var visible = 0;
    var selection = {};
    controls.forEach(function (control) {
      if (control.value) selection[control.dataset.contentFilter] = control.value;
    });
    var matchesContent = content && content.matching(selection);

    sortRows(selectedSort);

    rows.forEach(function (r) {
      var matchText = !term || r.text.indexOf(term) !== -1;
      var matchKind = !selectedKind || r.kind === selectedKind;
      var matchMech = !selectedMech || r.mechanism.indexOf(selectedMech) !== -1;
      var matchCrit = !selectedCrit || (selectedCrit === 'critical' ? r.critical === 'true' : r.critical !== 'true');

      var match = matchText && matchKind && matchMech && matchCrit && (!content || matchesContent(r.vector));
      r.row.hidden = !match;
      if (match) visible += 1;
    });

    if (count) {
      count.textContent = visible + ' of ' + rows.length + ' materials shown';
    }
    if (empty) {
      empty.hidden = visible !== 0;
    }
    syncUrlParams();
  }

  form.addEventListener('submit', function (e) { e.preventDefault(); });
  form.addEventListener('input', apply);
  form.addEventListener('change', apply);
  form.addEventListener('reset', function () {
    if (panel && !content) {
      var url = new URL(window.location.href);
      panel.querySelectorAll('[data-content-filter]').forEach(function (control) {
        url.searchParams.delete(control.name);
      });
      window.history.replaceState(null, '', url);
    }
    setTimeout(apply, 0);
  });
  form.hidden = false;
  readUrlParams();
  window.addEventListener('pageshow', function () {
    readUrlParams();
    apply();
  });
  apply();
})();
