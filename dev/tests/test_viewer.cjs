const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const html = fs.readFileSync(path.join(__dirname, '../../skills/semantic-knowledge-graph-codex/assets/viewer.html'), 'utf8');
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


test('zoom preserves direction at scales used to fit very large graphs', () => {
  const context = vm.createContext({});
  const start = script.indexOf('function zoomScale(');
  const end = script.indexOf('function zoom(', start);
  vm.runInContext(script.slice(start, end), context);
  const scale = vm.runInContext('zoomScale', context);
  assert.equal(scale(0.001, 0.5), 0.0005);
  assert.equal(scale(0.001, 1.5), 0.0015);
  assert.equal(scale(0.0001, 0.5), 0.0001);
  assert.equal(scale(25, 1.5), 30);
});

test('literal facts show RDF datatype and language qualifications', () => {
  const box = {children: [], replaceChildren() { this.children = []; },
    append(child) { this.children.push(child); }};
  const nodes = [
    {name: 'ex:subject', label: 'Subject', term: '<urn:subject>', kind: 'Resource'},
    {label: '01', term: '"01"^^<http://www.w3.org/2001/XMLSchema#integer>', kind: 'Literal'},
    {label: 'bonjour', term: '"bonjour"@fr', kind: 'Literal'},
  ];
  const context = vm.createContext({nodes, adjacency: [[0, 1], [0], [1]],
    edges: [[0, 1, 'value', null, 'value'], [0, 2, 'label', null, 'label']],
    $: () => box,
    document: {createElement: tag => ({tag, children: [], append(child) { this.children.push(child); }})},
  });
  const start = script.indexOf('function details(');
  const end = script.indexOf('function search()', start);
  vm.runInContext(script.slice(start, end), context);
  vm.runInContext('details(0)', context);
  const values = box.children.filter(child => child.className === 'fact')
    .flatMap(row => row.children.filter(child => child.tag === 'pre').map(child => child.textContent));
  assert.deepEqual(values.sort(), [nodes[1].term, nodes[2].term].sort());
  const directions = box.children.filter(child => child.className === 'fact')
    .map(row => row.children[0].children[0].textContent);
  assert.deepEqual(directions, ['→', '→']);
  assert.ok(box.children.filter(child => child.className === 'fact')
    .every(row => row.children[0].children.length === 2));
});


test('details count incoming, outgoing, and self-referencing triples once each', () => {
  const box = {children: [], replaceChildren() { this.children = []; },
    append(child) { this.children.push(child); }};
  const context = vm.createContext({
    nodes: [{name: 'ex:subject', label: 'Subject', term: '<urn:subject>', kind: 'Resource'},
      {name: 'ex:other', label: 'Other', term: '<urn:other>', kind: 'Resource'}],
    adjacency: [[0, 1, 2], [0, 1]],
    edges: [[0, 1, 'outgoing', null, 'outgoing'],
      [1, 0, 'incoming', null, 'incoming'], [0, 0, 'self', null, 'self']],
    $: () => box,
    document: {createElement: tag => ({tag, children: [],
      append(child) { this.children.push(child); }, addEventListener() {}})},
  });
  const start = script.indexOf('function details(');
  const end = script.indexOf('function search()', start);
  vm.runInContext(script.slice(start, end), context);
  vm.runInContext('details(0)', context);
  assert.equal(box.children[0].textContent, 'ex:subject');
  assert.equal(box.children[1].textContent, 'Subject');
  assert.equal(box.children[2].textContent, 'Resource · 3 connected RDF triples');
  const facts = box.children.filter(child => child.className === 'fact');
  assert.equal(facts.length, 3);
  assert.deepEqual(facts.map(row => row.children[0].children.map(child => child.textContent)),
    [['→', ' outgoing', ' · ex:other'], ['→', ' self', ' · ex:subject'],
      ['←', ' incoming', ' · ex:other']]);
  vm.runInContext('adjacency[0] = [2]; details(0)', context);
  assert.equal(box.children[2].textContent, 'Resource · 1 connected RDF triple');
});

test('self relationships render as loops while ordinary relationships remain lines', () => {
  const context = vm.createContext({
    positions: new Map([[0, {x: 100, y: 200}], [1, {x: 300, y: 400}]]),
    element: (tag, attrs = {}, text) => ({tag, attrs, text, children: [],
      append(child) { this.children.push(child); }}),
  });
  const start = script.indexOf('function edgeElement(');
  const end = script.indexOf('function render()', start);
  vm.runInContext(script.slice(start, end), context);
  const self = vm.runInContext("edgeElement(0,0,'self relation','all')", context);
  assert.equal(self.tag, 'path');
  assert.match(self.attrs.d, /C /);
  assert.equal(self.attrs.class, 'edge');
  assert.equal(self.attrs['marker-end'], 'url(#arrow)');
  assert.equal(self.children[0].text, 'self relation');
  const ordinary = vm.runInContext("edgeElement(0,1,'relation','overview')", context);
  assert.equal(ordinary.tag, 'line');
  assert.equal(ordinary.attrs.x1, 100);
  assert.equal(ordinary.attrs.x2, 300);
});

test('a selected literal keeps all connected resources and edges in its neighborhood', () => {
  const context = vm.createContext({
    $: () => ({value: 'neighbors'}), selected: 2,
    nodes: [{id: 0, kind: 'Resource'}, {id: 1, kind: 'Resource'},
      {id: 2, kind: 'Literal'}, {id: 3, kind: 'Literal'}],
    edges: [[0, 2, 'value'], [1, 2, 'value'], [0, 3, 'other']],
    adjacency: [[0, 2], [1], [0, 1], [2]],
  });
  const start = script.indexOf(" const mode=$('mode').value;let ids;");
  const end = script.indexOf(' positions=new Map();', start);
  vm.runInContext(script.slice(start, end), context);
  assert.deepEqual(Array.from(context.shown, n => n.id), [0, 1, 2]);
  assert.equal(context.shownEdges.length, 2);
  // Resource neighborhoods continue to omit literal values.
  vm.runInContext('selected=0', context);
  vm.runInContext(`{${script.slice(start, end)}}`, context);
  assert.deepEqual(Array.from(context.shown, n => n.id), [0]);
});

test('SVG export includes measured label and loop bounds, with cleanup on failure', () => {
  let attached = false;
  const host = {style: {}, append() {}, remove() { attached = false; }};
  const attrs = {};
  let fail = false;
  const clone = {
    querySelector: () => ({getBBox() {
      assert.equal(attached, true);
      if (fail) throw new Error('measurement failed');
      // Label extends 300 units left of its node; loop extends above it.
      return {x: -750, y: -70, width: 1100, height: 670};
    }}),
    setAttribute(name, value) { attrs[name] = value; },
    remove() {},
  };
  const context = vm.createContext({document: {
    createElement: () => host,
    body: {append() { attached = true; }},
  }});
  const start = script.indexOf('function sizeExport(');
  const end = script.indexOf("$('export').addEventListener", start);
  vm.runInContext(script.slice(start, end), context);
  context.sizeExport(clone);
  assert.equal(attrs.viewBox, '-770 -90 1140 710');
  assert.equal(attrs.width, 1140);
  assert.equal(attrs.height, 710);
  assert.equal(attached, false);
  fail = true;
  assert.throws(() => context.sizeExport(clone), /measurement failed/);
  assert.equal(attached, false);
});
