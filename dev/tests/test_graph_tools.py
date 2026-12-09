import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from rdflib import Graph, Literal, Namespace, RDF, URIRef, XSD
from rdflib.util import from_n3

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'skills' / 'semantic-knowledge-graph-codex' / 'scripts'))
from export_graph import export, graph_data, html_text, svg_text, to_mermaid
from graph_io import load_graph, resource_components
from validate_graph import validate

FIXTURE = ROOT / 'dev' / 'tests' / 'fixtures' / 'queue.ttl'
NS = 'urn:example:queue:'


class GraphToolsTests(unittest.TestCase):
    def setUp(self):
        self.graph = load_graph(FIXTURE)

    def test_connected_and_defined_fixture(self):
        report = validate(self.graph, [NS])
        self.assertTrue(report['valid'], report)
        self.assertEqual(report['resource_components'], 1)
        self.assertEqual(report['triples'], len(self.graph))

    def test_shared_literal_does_not_connect_resources(self):
        graph = Graph().parse(data='@prefix e: <urn:e:> . e:a e:p "same" . e:b e:p "same" .', format='turtle')
        report = validate(graph)
        self.assertFalse(report['valid'])
        self.assertEqual(report['resource_components'], 2)

    def test_missing_local_definition_includes_predicates_and_datatypes(self):
        q = Namespace(NS)
        self.graph.add((q.Queue, q.undefinedProperty, Literal('value', datatype=q.undefinedType)))
        report = validate(self.graph, [NS])
        self.assertEqual(set(report['undefined_local_terms']), {str(q.undefinedProperty), str(q.undefinedType)})
        self.assertFalse(report['valid'])

    def test_empty_graph_fails_validation_and_export(self):
        self.assertFalse(validate(Graph())['valid'])
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                export(Graph(), directory)
            self.assertEqual(list(Path(directory).iterdir()), [])

    def test_viewer_data_roundtrips_every_triple(self):
        data = graph_data(self.graph, 'Queue')
        reconstructed = Graph()
        for a, b, _, _, predicate in data['edges']:
            reconstructed.add((from_n3(data['nodes'][a]['term']), URIRef(predicate), from_n3(data['nodes'][b]['term'])))
        self.assertEqual(set(self.graph), set(reconstructed))
        self.assertEqual(len(data['edges']), len(self.graph))
        self.assertTrue(all(node['name'] for node in data['nodes']))
        self.assertEqual({node['name'] for node in data['nodes'] if node['kind'] == 'Literal'}, {'Literal'})

    def test_loading_and_export_preserve_distinct_literal_spellings(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'lexical.ttl'
            source.write_text('''@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
                <urn:a> <urn:p> "01"^^xsd:integer, "1"^^xsd:integer,
                    "true"^^xsd:boolean, "1"^^xsd:boolean, "Résumé"@fr .''', encoding='utf-8')
            expected = {
                (URIRef('urn:a'), URIRef('urn:p'), literal) for literal in [
                    Literal('01', datatype=XSD.integer, normalize=False),
                    Literal('1', datatype=XSD.integer, normalize=False),
                    Literal('true', datatype=XSD.boolean, normalize=False),
                    Literal('1', datatype=XSD.boolean, normalize=False),
                    Literal('Résumé', lang='fr'),
                ]
            }
            graph = load_graph(source)
            self.assertEqual(set(graph), expected)
            paths = export(graph, Path(directory) / 'views', formats=['html', 'mermaid'])
            html = next(p for p in paths if p.suffix == '.html').read_text(encoding='utf-8')
            data = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', html, re.S).group(1))
            self.assertEqual({n['term'] for n in data['nodes'] if n['kind'] == 'Literal'},
                             {literal.n3() for _, _, literal in expected})
            self.assertEqual(len(data['edges']), len(expected))
            self.assertEqual(len(re.findall(r'^    n\d+ -->', to_mermaid(graph), re.M)), len(expected))

    def test_bare_numeric_literals_preserve_lexical_identity(self):
        values = [('01', XSD.integer), ('1', XSD.integer), ('+1', XSD.integer),
                  ('1.0', XSD.decimal), ('+1.0', XSD.decimal),
                  ('1e0', XSD.double), ('1E+0', XSD.double),
                  ('-0', XSD.integer), ('-0.0', XSD.decimal),
                  ('.5', XSD.decimal), ('1.e0', XSD.double)]
        expected = {Literal(text, datatype=datatype, normalize=False)
                    for text, datatype in values}
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'numeric.ttl'
            source.write_text('<urn:a> <urn:p> ' +
                              ', '.join(text for text, _ in values) + ' .', encoding='utf-8')
            graph = load_graph(source)
            self.assertEqual(set(graph.objects()), expected)
            self.assertEqual(len(graph), len(values))
            data = graph_data(graph, 'Numbers')
            self.assertEqual(len(data['edges']), len(values))
            self.assertEqual({n['term'] for n in data['nodes'] if n['kind'] == 'Literal'},
                             {literal.n3() for literal in expected})
            self.assertEqual(len(re.findall(r'^    n\d+ -->', to_mermaid(graph), re.M)),
                             len(values))

    def test_svg_escapes_xml_forbidden_characters_without_changing_graph_data(self):
        graph = Graph()
        graph.add((URIRef('urn:a'), URIRef('urn:p'), Literal('before\x01after\ufffe')))
        data = graph_data(graph, 'Title\x02')
        root = ET.fromstring(svg_text(data))
        self.assertIn('\\u0001', ''.join(root.itertext()))
        self.assertIn('\\uFFFE', ''.join(root.itertext()))
        self.assertEqual(root.find('{http://www.w3.org/2000/svg}title').text, 'Title\\u0002')
        html = html_text(data)
        payload = json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', html, re.S).group(1))
        self.assertEqual(payload, data)

    def test_mermaid_has_one_edge_per_triple_and_complete_literals(self):
        graph = Graph().parse(data='@prefix e: <urn:e:> . e:a e:p "quote \\\" | <tag> # Ω"@en .', format='turtle')
        text = to_mermaid(graph)
        self.assertEqual(len(re.findall(r'^    n\d+ -->', text, re.M)), len(graph))
        self.assertIn('#34;', text)
        self.assertIn('#124;', text)
        self.assertIn('#937;', text)
        self.assertIn('#64;en', text)

    def test_blank_nodes_have_stable_exports(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'anonymous.ttl'
            source.write_text('@prefix e: <urn:e:> . e:root e:has [ e:value "x" ; e:next [ e:value 2 ] ] .')
            a, b = load_graph(source), load_graph(source)
            self.assertEqual(to_mermaid(a), to_mermaid(b))
            self.assertEqual(graph_data(a, 'test'), graph_data(b, 'test'))

    def test_namespace_and_title_are_parameterized(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'other.ttl'
            source.write_text(FIXTURE.read_text().replace(NS, 'https://example.test/api#'))
            data = graph_data(load_graph(source), 'Another API')
            self.assertEqual(data['title'], 'Another API')
            self.assertTrue(any(edge[3] == 'hasParameter' for edge in data['edges']))
            self.assertNotIn(NS, json.dumps(data))

    def test_html_escapes_script_termination_and_preserves_json(self):
        value = '</script><script>window.pwned=true</script>'
        q = Namespace(NS)
        self.graph.add((q.Queue, q.status, Literal(value)))
        data = graph_data(self.graph, value)
        html = html_text(data)
        self.assertNotIn(value, html)
        payload = re.search(r'<script id="data" type="application/json">(.*?)</script>', html, re.S).group(1)
        self.assertEqual(json.loads(payload), data)
        self.assertNotRegex(html, r'<script[^>]+src=')

    def test_svg_self_relationship_has_visible_loop_geometry(self):
        graph = Graph().parse(data='<urn:self> <urn:rel> <urn:self> .', format='turtle')
        root = ET.fromstring(svg_text(graph_data(graph, 'Self relationship')))
        ns = {'s': 'http://www.w3.org/2000/svg'}
        edge_group = root.find("s:g[@marker-end]", ns)
        loop = edge_group.find('s:path', ns)
        self.assertIsNotNone(loop)
        self.assertIn('C ', loop.attrib['d'])
        self.assertIn('urn:rel', loop.find('s:title', ns).text)
        self.assertIsNone(edge_group.find('s:line', ns))

    def test_svg_matches_graph_and_has_viewbox_for_every_node(self):
        data = graph_data(self.graph, 'Queue & <work>')
        root = ET.fromstring(svg_text(data))
        ns = {'s': 'http://www.w3.org/2000/svg'}
        circles = root.findall('.//s:circle', ns)
        self.assertEqual(len(circles), len(data['nodes']))
        self.assertEqual(len(root.findall('.//s:line', ns)), len(self.graph))
        x, y, w, h = map(float, root.attrib['viewBox'].split())
        for circle in circles:
            self.assertTrue(x <= float(circle.attrib['cx']) <= x+w)
            self.assertTrue(y <= float(circle.attrib['cy']) <= y+h)

    def test_markdown_contains_exact_mermaid_and_config_is_large_enough(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = export(self.graph, directory)
            self.assertEqual(len(paths), 5)
            mmd = (Path(directory) / 'knowledge-graph.mmd').read_text()
            md = (Path(directory) / 'knowledge-graph.md').read_text()
            self.assertEqual(md.split('```mermaid\n', 1)[1].rsplit('```', 1)[0], mmd)
            config = json.loads((Path(directory) / 'knowledge-graph.mermaid-config.json').read_text())
            self.assertGreater(config['maxEdges'], len(self.graph))
            self.assertGreater(config['maxTextSize'], len(mmd.encode('utf-8')))

    def test_export_subset_and_prevent_source_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = export(self.graph, directory, formats=['html'])
            self.assertEqual([p.suffix for p in paths], ['.html'])
            source = Path(directory) / 'source.md'
            source.write_text(FIXTURE.read_text())
            with self.assertRaises(ValueError):
                export(self.graph, directory, stem='source', formats=['markdown'], input_path=source)
            self.assertEqual(source.read_text(), FIXTURE.read_text())
            self.assertFalse((Path(directory) / 'source.mermaid-config.json').exists())

    def test_imports_are_reported_without_dereferencing(self):
        graph = Graph().parse(data='@prefix owl: <http://www.w3.org/2002/07/owl#> . <urn:root> owl:imports <https://does-not-exist.invalid/import.ttl> .', format='turtle')
        report = validate(graph)
        self.assertTrue(report['valid'])
        self.assertEqual(len(report['imports']), 1)
        self.assertTrue(report['warnings'])

    def test_input_overwrite_protection_expands_home_path(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'source.md'
            original = FIXTURE.read_text()
            source.write_text(original)
            home_path = str(Path('~') / os.path.relpath(source, Path.home()))
            with self.assertRaisesRegex(ValueError, 'overwrite input'):
                export(self.graph, directory, stem='source', formats=['markdown'], input_path=home_path)
            self.assertEqual(source.read_text(), original)

    def test_export_rejects_aliased_outputs_before_writing(self):
        for link_type in ('hardlink', 'symlink'):
            with self.subTest(link_type=link_type), tempfile.TemporaryDirectory() as temp:
                directory = Path(temp)
                html = directory / 'graph.html'
                svg = directory / 'graph.svg'
                html.write_text('preserve existing output', encoding='utf-8')
                if link_type == 'hardlink':
                    svg.hardlink_to(html)
                else:
                    svg.symlink_to(html.name)
                original = html.read_bytes()
                with self.assertRaisesRegex(ValueError, 'same file'):
                    export(self.graph, directory, stem='graph', formats=['html', 'svg'], force=True)
                self.assertEqual(html.read_bytes(), original)
                self.assertEqual(svg.read_bytes(), original)
                self.assertEqual(len(list(directory.iterdir())), 2)

    def test_input_overwrite_protection_detects_hard_links(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'source.ttl'
            original = FIXTURE.read_text()
            source.write_text(original)
            output = Path(directory) / 'knowledge-graph.md'
            output.hardlink_to(source)
            with self.assertRaisesRegex(ValueError, 'overwrite input'):
                export(self.graph, directory, formats=['markdown'], input_path=source)
            self.assertEqual(source.read_text(), original)

    def test_cli_invalid_turtle_returns_failure_without_outputs(self):
        with tempfile.TemporaryDirectory() as directory:
            bad = Path(directory) / 'bad.ttl'
            bad.write_text('not valid turtle !!')
            result = subprocess.run([sys.executable, str(ROOT / 'skills' / 'semantic-knowledge-graph-codex' / 'scripts' / 'validate_graph.py'), str(bad)], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(json.loads(result.stdout)['valid'])
            result = subprocess.run([sys.executable, str(ROOT / 'skills' / 'semantic-knowledge-graph-codex' / 'scripts' / 'export_graph.py'), str(bad), '--output-dir', str(Path(directory) / 'out')], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse((Path(directory) / 'out').exists())

    def test_display_does_not_infer_roles_from_custom_names(self):
        graph = Graph().parse(data="""@prefix e: <urn:books:> .
            e:chapter a e:Chapter; e:partOf e:book; e:source e:author .
            e:book a e:Book . e:author a e:Person .""", format='turtle')
        data = graph_data(graph, 'Book')
        chapter = next(n for n in data['nodes'] if n['term'] == '<urn:books:chapter>')
        self.assertEqual(chapter['group'], 'urn:books:Chapter')
        self.assertEqual(chapter['kind'], 'e:Chapter')
        renamed = Graph()
        renamed.bind('e', Namespace('urn:books:'))
        for triple in graph:
            renamed.add(tuple(URIRef(str(t).replace('urn:books:partOf', 'urn:books:contains').replace('urn:books:source', 'urn:books:credits')) for t in triple))
        other = graph_data(renamed, 'Book')
        self.assertEqual(data['nodes'], other['nodes'])
        self.assertEqual(len(data['edges']), len(other['edges']))


if __name__ == '__main__':
    unittest.main()
