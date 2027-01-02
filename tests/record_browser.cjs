// Run the shipped filter against rows with overlapping identifiers.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const rows = ['cobalt', 'cobaltite', 'zinc'].map(name => ({
  querySelector: () => null,
  dataset: {name, id: 'cmmmech:' + name}, textContent: 'cmmmech:' + name
}));
const visible = () => rows.filter(row => !row.hidden).map(row => row.dataset.name);
const handlers = {};
const form = {querySelector: () => null, addEventListener(event, fn) { handlers[event] = fn; }};
const query = {value: ''};
const document = {
  getElementById: id => ({'record-filters': form, 'record-query': query})[id],
  querySelector: () => null,
  querySelectorAll: () => rows
};
const window = {location: {search: '?q=cmmmech%3Acobalt'}, addEventListener() {}};

vm.runInNewContext(fs.readFileSync(process.argv[2], 'utf8'), {document, window, URLSearchParams});
assert.deepEqual(visible(), ['cobalt']);
query.value = 'CMMMech:COBALTITE';
handlers.input({target: query});
assert.deepEqual(visible(), ['cobaltite']);
query.value = 'cmmmech:cobal';
handlers.input({target: query});
assert.deepEqual(visible(), ['cobalt', 'cobaltite']);
