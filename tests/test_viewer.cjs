const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const html = fs.readFileSync(path.join(__dirname, '../skills/semantic-knowledge-graph-codex/assets/viewer.html'), 'utf8');
const script = html.match(/<script>\s*([\s\S]*?)<\/script>/)[1];

test('viewer script has valid JavaScript syntax', () => {
  new vm.Script(script);
});

test('search ignores case and surrounding whitespace and ranks exact matches first', () => {
  const nodes = [
    {id: 0, label: 'Portfolio design', term: '<urn:example:project>', kind: 'Resource'},
    {id: 1, label: 'Portfolio', term: '<urn:example:work>', kind: 'Resource'},
    {id: 2, label: 'Education', term: '<urn:example:TRANSCRIPT>', kind: 'Resource'},
    {id: 3, label: 'portfolio literal', term: '"portfolio literal"', kind: 'Literal'},
  ];
  const results = {
    children: [], textContent: '',
    replaceChildren() { this.children = []; this.textContent = ''; },
    append(child) { this.children.push(child); },
  };
  const input = {value: ''};
  const status = {textContent: ''};
  let selected;
  const context = vm.createContext({nodes, select: id => selected = id,
    $: id => id === 'search' ? input : id === 'searchStatus' ? status : results,
    document: {createElement: () => ({addEventListener(event, callback) { this.click = callback; }})},
  });
  const start = script.indexOf('function search()');
  const end = script.indexOf("$('search').addEventListener", start);
  vm.runInContext(script.slice(start, end), context);
  function search(query) {
    input.value = query;
    vm.runInContext('search()', context);
    return results.children.map(child => child.textContent);
  }
  assert.deepEqual(search('  PORTFOLIO  '), ['Portfolio · Resource', 'Portfolio design · Resource']);
  assert.deepEqual(search('portfolio'), search('PoRtFoLiO'));
  results.children[0].click();
  assert.equal(selected, 1);
  assert.deepEqual(search('transcript'), ['Education · Resource']);
  assert.deepEqual(search('unknown'), []);
  assert.equal(results.textContent, 'No matching resource labels or identifiers.');
  assert.deepEqual(search('  '), []);
  assert.equal(results.textContent, '');
  nodes.push({id: 4, label: 'Résumé', term: '<urn:example:cv>', kind: 'Resource'});
  assert.deepEqual(search('RÉSUMÉ'), ['Résumé · Resource']);
  for (let i = 0; i < 50; i++) {
    nodes.push({id: i + 5, label: `Project ${i}`, term: `<urn:example:item${i}>`, kind: 'Resource'});
  }
  assert.equal(search('Project').length, 40);
  assert.equal(status.textContent, 'Showing 40 of 51 matching resources.');
  search('');
  assert.equal(status.textContent, '');
});

test('bounds calculation handles large graphs without argument spreading', () => {
  const context = vm.createContext({points: Array.from({length: 200000}, (_, i) => ({x: i, y: -i}))});
  const start = script.indexOf('function bounds(');
  const end = script.indexOf('function fit()', start);
  vm.runInContext(script.slice(start, end), context);
  const result = vm.runInContext('bounds(points)', context);
  assert.deepEqual({...result}, {minX: 0, maxX: 199999, minY: -199999, maxY: -0});
});

test('SVG download text escapes XML-forbidden characters and retains Unicode', () => {
  const context = vm.createContext({});
  const start = script.indexOf('function xmlSafeText(');
  const end = script.indexOf('function bounds(', start);
  vm.runInContext(script.slice(start, end), context);
  const convert = vm.runInContext('xmlSafeText', context);
  assert.equal(convert('before\x01after\ufffe'), 'before\\u0001after\\uFFFE');
  assert.equal(convert('Résumé 😀\n\t'), 'Résumé 😀\n\t');
});
