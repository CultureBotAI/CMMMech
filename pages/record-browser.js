/* CMMMech client-side record filtering */
(function () {
  'use strict';
  var form = document.getElementById('record-filters');
  if (!form) return;
  var panel = form.querySelector('.content-filters');
  var profile = {"features": [{"key": "criticality", "label": "Criticality designations", "short": "List"}, {"key": "symbol", "label": "IMA mineral symbol", "short": "IMA"}, {"key": "diagram", "label": "Causal diagram", "short": "Fig"}], "version": 1};
  var labels = {"inapplicable": "Inapplicable", "missing": "Not recorded", "present": "Recorded", "unassessed": "Not assessed"};
  var keys = profile.features.map(feature => feature.key);
  var selected = new Map();
  var controls = panel ? Array.from(panel.querySelectorAll('[data-content-filter]')) : [];
  var unavailable = document.getElementById('content-unavailable');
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
      id: (row.dataset.id || '').toLowerCase(),
      text: (row.textContent.replace(strip ? strip.textContent : '', '') + ' ' + (row.dataset.search || '')).toLowerCase(),
      vector: row.dataset.contentVector,
      kind: row.dataset.kind || '',
      mechanism: (row.dataset.mechanisms || '').split(' '),
      mechCount: parseInt(row.dataset.mechCount || '0', 10) || 0,
      orgCount: parseInt(row.dataset.orgCount || '0', 10) || 0,
      critical: row.dataset.critical || ''
    };
  });
  var counts;
  var content = readContent();
  if (panel) panel.hidden = !content;

  function readContent() {
    if (!panel || controls.length !== keys.length ||
        !keys.every(key => controls.some(control => control.dataset.contentFilter === key))) return null;
    try {
      var reader = window.MechContentFacets.create(profile);
      try {
        counts = reader.counts(rows.map(item => item.vector));
      } catch {
        var valid = reader.matching({});
        rows.forEach(function (item) {
          try { valid(item.vector); }
          catch { item.row.querySelector('.mech-content-strip')?.replaceWith('Content assessment unavailable'); }
        });
        return null;
      }
      return reader;
    } catch { return null; }
  }

  function readUrlParams() {
    var params = new URLSearchParams(window.location.search);
    selected.clear();
    keys.forEach(function (key) {
      var state = params.get('content-' + key);
      if (state) selected.set(key, state);
    });
    controls.forEach(function (control) {
      var key = control.dataset.contentFilter;
      var state = selected.get(key) || '';
      control.value = state;
      if (control.selectedIndex < 0) {
        var known = Object.hasOwn(labels, state);
        var label = known ? labels[state] : 'Unsupported content state';
        label += content && known ? ' (' + counts[key][state] + ')' : ' (count unavailable)';
        var option = new Option(label, state, false, true);
        option.dataset.bookmark = '';
        control.add(option);
      }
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
    keys.forEach(function (key) {
      if (selected.has(key)) params.set('content-' + key, selected.get(key));
      else params.delete('content-' + key);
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
    controls.forEach(function (control) {
      control.querySelectorAll('option[data-bookmark]:not(:checked)').forEach(option => option.remove());
    });
    var blocked = selected.size > 0 && (!content ||
      Array.from(selected.values()).some(state => !Object.hasOwn(labels, state)));
    var matchesContent = selected.size && !blocked && content.matching(Object.fromEntries(selected));
    // A query that is exactly a record's own id finds that record alone: a slug
    // can begin another slug (cmmmech:cobalt, cmmmech:cobaltite), so a substring
    // match would answer one identifier with several records.
    var exactId = term && rows.some(function (r) { return r.id === term; }) ? term : '';

    sortRows(selectedSort);

    rows.forEach(function (r) {
      var matchText = exactId ? r.id === exactId : (!term || r.text.indexOf(term) !== -1);
      var matchKind = !selectedKind || r.kind === selectedKind;
      var matchMech = !selectedMech || r.mechanism.indexOf(selectedMech) !== -1;
      var matchCrit = !selectedCrit || (selectedCrit === 'critical' ? r.critical === 'true' : r.critical !== 'true');

      var match = !blocked && matchText && matchKind && matchMech && matchCrit && (!matchesContent || matchesContent(r.vector));
      r.row.hidden = !match;
      if (match) visible += 1;
    });

    if (count) {
      count.hidden = blocked;
      count.textContent = visible + ' of ' + rows.length + ' materials shown';
    }
    if (empty) {
      empty.hidden = blocked || visible !== 0;
    }
    if (unavailable) {
      unavailable.hidden = Boolean(content) && !blocked;
      var message = blocked
        ? 'Results for the selected content filters are unavailable. Clear the filters to browse all materials.'
        : 'Content filters are unavailable. Search and other filters are available.';
      if (unavailable.textContent !== message) unavailable.textContent = message;
    }
    syncUrlParams();
  }

  form.addEventListener('submit', function (e) { e.preventDefault(); });
  function applyChange(event) {
    var control = event.target;
    if (controls.includes(control)) {
      if (control.value) selected.set(control.dataset.contentFilter, control.value);
      else selected.delete(control.dataset.contentFilter);
    }
    apply();
  }
  form.addEventListener('input', applyChange);
  form.addEventListener('change', applyChange);
  form.addEventListener('reset', function () {
    selected.clear();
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
