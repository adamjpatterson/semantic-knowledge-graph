"""Existing tools support explicit, separately loaded catalog and module files."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import unquote, urlparse

from rdflib import BNode, Graph, Literal, Namespace, RDFS, URIRef, XSD

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = ROOT / 'skills/semantic-knowledge-graph-codex'
sys.path.insert(0, str(PACKAGE / 'scripts'))
from export_graph import export, graph_data, to_mermaid
from graph_io import load_graph, load_graphs
from validate_graph import validate

FIXTURE = ROOT / 'dev/tests/fixtures/modular'
CATALOG = Namespace('urn:example:catalog:')
QUEUE = Namespace('urn:example:queue:')


class ModularGraphTests(unittest.TestCase):
    def test_catalog_links_resolve_and_modules_validate_independently(self):
        catalog = load_graph(FIXTURE / 'KNOWLEDGE.ttl')
        self.assertTrue(validate(catalog, [str(CATALOG)])['valid'])
        files = set(catalog.objects(None, CATALOG.file))
        self.assertEqual(len(files), 2)
        for file in files:
            with self.subTest(file=file):
                parsed = urlparse(str(file))
                self.assertEqual(parsed.scheme, 'file')
                path = Path(unquote(parsed.path))
                self.assertTrue(path.is_file())
                report = validate(load_graph(path), [str(QUEUE)])
                self.assertTrue(report['valid'], report)

    def test_catalog_modules_export_from_hidden_legacy_and_custom_directories(self):
        for location in ('.knowledge', 'knowledge', 'custom modules'):
            with self.subTest(location=location), tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                modules = root / location
                modules.mkdir()
                catalog = root / 'KNOWLEDGE.ttl'
                catalog.write_text(
                    (FIXTURE / 'KNOWLEDGE.ttl').read_text(encoding='utf-8')
                    .replace('knowledge/', location.replace(' ', '%20') + '/'),
                    encoding='utf-8')
                for source in (FIXTURE / 'knowledge').glob('*.ttl'):
                    (modules / source.name).write_bytes(source.read_bytes())
                graph = load_graph(catalog)
                paths = [Path(unquote(urlparse(str(file)).path))
                         for file in graph.objects(None, CATALOG.file)]
                self.assertEqual(len(paths), 2)
                for path in paths:
                    self.assertTrue(path.is_file())
                    self.assertTrue(validate(load_graph(path))['valid'])
                expected = load_graphs(paths)
                result = subprocess.run(
                    [sys.executable, str(PACKAGE / 'scripts/export_graph.py'),
                     str(catalog), '--modules', *map(str, paths), '--formats', 'html',
                     '--output-dir', str(root / 'views')],
                    cwd=temp, capture_output=True, text=True, timeout=30)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                report = json.loads(result.stdout)
                self.assertEqual(report['triples'], len(expected))
                self.assertTrue((root / 'views/KNOWLEDGE.html').is_file())

    def test_shared_concept_identity_is_preserved_across_module_files(self):
        delivery = load_graph(FIXTURE / 'knowledge/delivery.ttl')
        recovery = load_graph(FIXTURE / 'knowledge/recovery.ttl')
        self.assertIn((QUEUE.enqueue, QUEUE.requires, QUEUE.Writable), delivery)
        self.assertIn(QUEUE.Writable, set(recovery.subjects()))
        combined = Graph()
        for graph in (delivery, recovery):
            for triple in graph:
                combined.add(triple)
        self.assertTrue(validate(combined, [str(QUEUE)])['valid'])
        self.assertEqual(set(combined.objects(QUEUE.enqueue, QUEUE.requires)),
                         {QUEUE.Writable})
        self.assertEqual(set(combined.objects(QUEUE.Writable, RDFS.comment)),
                         set(recovery.objects(QUEUE.Writable, RDFS.comment)))

    def test_catalog_export_includes_only_the_explicit_input_graph(self):
        catalog = load_graph(FIXTURE / 'KNOWLEDGE.ttl')
        with tempfile.TemporaryDirectory() as temp:
            paths = export(catalog, temp, formats=['html'])
            html = paths[0].read_text(encoding='utf-8')
            payload = re.search(r'<script id="data" type="application/json">(.*?)</script>',
                                html, re.S).group(1)
            data = json.loads(payload)
            self.assertEqual(len(data['edges']), len(catalog))
            terms = {node['term'] for node in data['nodes']}
            self.assertNotIn(QUEUE.Writable.n3(), terms)
            for file in catalog.objects(None, CATALOG.file):
                self.assertIn(file.n3(), terms)

    def test_cli_validates_and_exports_individual_modular_files(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            for source in (FIXTURE / 'KNOWLEDGE.ttl',
                           FIXTURE / 'knowledge/delivery.ttl',
                           FIXTURE / 'knowledge/recovery.ttl'):
                with self.subTest(source=source):
                    result = subprocess.run(
                        [sys.executable, str(PACKAGE / 'scripts/validate_graph.py'), str(source)],
                        cwd=directory, capture_output=True, text=True, timeout=30)
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                    self.assertTrue(json.loads(result.stdout)['valid'])
                    result = subprocess.run(
                        [sys.executable, str(PACKAGE / 'scripts/export_graph.py'), str(source),
                         '--formats', 'html', 'svg', '--output-dir', str(directory / source.stem)],
                        cwd=directory, capture_output=True, text=True, timeout=30)
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                    outputs = json.loads(result.stdout)['outputs']
                    self.assertEqual(len(outputs), 2)
                    self.assertTrue(all(Path(path).is_file() for path in outputs))

    def test_combined_cli_export_uses_module_contents_and_catalog_filename(self):
        sources = [FIXTURE / 'knowledge/delivery.ttl', FIXTURE / 'knowledge/recovery.ttl']
        expected = load_graphs(sources)
        with tempfile.TemporaryDirectory() as temp:
            result = subprocess.run(
                [sys.executable, str(PACKAGE / 'scripts/export_graph.py'),
                 str(FIXTURE / 'KNOWLEDGE.ttl'), '--modules', *map(str, sources),
                 '--formats', 'html', 'svg', '--output-dir', temp],
                cwd=temp, capture_output=True, text=True, timeout=30)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report['triples'], len(expected))
            self.assertEqual({Path(path).name for path in report['outputs']},
                             {'KNOWLEDGE.html', 'KNOWLEDGE.svg'})
            html = (Path(temp) / 'KNOWLEDGE.html').read_text(encoding='utf-8')
            payload = re.search(r'<script id="data" type="application/json">(.*?)</script>',
                                html, re.S).group(1)
            data = json.loads(payload)
            self.assertEqual(len(data['edges']), len(expected))
            terms = {node['term'] for node in data['nodes']}
            self.assertIn(QUEUE.Writable.n3(), terms)
            self.assertNotIn(CATALOG['index'].n3(), terms)

    def test_union_scopes_blank_nodes_and_retains_numeric_spellings(self):
        turtle = '<urn:root> <urn:child> _:shared . _:shared <urn:value> 01, +1 .'
        with tempfile.TemporaryDirectory() as temp:
            sources = [Path(temp) / name for name in ('a.ttl', 'b.ttl')]
            for path in sources:
                path.write_text(turtle, encoding='utf-8')
            combined = load_graphs(sources)
            children = set(combined.objects(URIRef('urn:root'), URIRef('urn:child')))
            self.assertEqual(len(children), 2)
            self.assertTrue(all(isinstance(term, BNode) for term in children))
            self.assertEqual(len(combined), 6)
            expected = {Literal(value, datatype=XSD.integer, normalize=False)
                        for value in ('01', '+1')}
            for child in children:
                self.assertEqual(set(combined.objects(child, URIRef('urn:value'))), expected)
            repeated = load_graphs([sources[0], sources[0], sources[0].parent / '.' / sources[0].name])
            self.assertEqual(len(repeated), 3)
            reversed_graph = load_graphs(reversed(sources))
            self.assertEqual(to_mermaid(combined), to_mermaid(reversed_graph))
            self.assertEqual(graph_data(combined, 'Combined'),
                             graph_data(reversed_graph, 'Combined'))

    def test_union_preserves_iris_despite_prefix_collisions(self):
        with tempfile.TemporaryDirectory() as temp:
            sources = [Path(temp) / name for name in ('a.ttl', 'b.ttl')]
            for path, namespace in zip(sources, ('urn:first:', 'urn:second:')):
                path.write_text(f'@prefix e: <{namespace}> . e:root e:value "x" .',
                                encoding='utf-8')
            combined = load_graphs(sources)
            self.assertEqual(set(combined.subjects()),
                             {URIRef('urn:first:root'), URIRef('urn:second:root')})
            self.assertEqual(len(combined), 2)

    def test_combined_export_protects_catalog_and_every_module(self):
        for target in ('catalog', 'module', 'module-hardlink'):
            with self.subTest(target=target), tempfile.TemporaryDirectory() as temp:
                directory = Path(temp)
                catalog = directory / 'catalog.md'
                module = directory / 'module.md'
                catalog.write_bytes((FIXTURE / 'KNOWLEDGE.ttl').read_bytes())
                module.write_bytes((FIXTURE / 'knowledge/delivery.ttl').read_bytes())
                original = {path: path.read_bytes() for path in (catalog, module)}
                stem = 'catalog' if target == 'catalog' else 'module'
                if target == 'module-hardlink':
                    stem = 'alias'
                    (directory / 'alias.md').hardlink_to(module)
                result = subprocess.run(
                    [sys.executable, str(PACKAGE / 'scripts/export_graph.py'), str(catalog),
                     '--modules', str(module), '--formats', 'markdown', '--force',
                     '--stem', stem, '--output-dir', str(directory)],
                    capture_output=True, text=True, timeout=30)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('overwrite input', result.stderr)
                for path, content in original.items():
                    self.assertEqual(path.read_bytes(), content)
                self.assertFalse((directory / (stem + '.mermaid-config.json')).exists())

    def test_bad_module_fails_before_creating_output(self):
        for failure in ('missing', 'invalid'):
            with self.subTest(failure=failure), tempfile.TemporaryDirectory() as temp:
                directory = Path(temp)
                bad = directory / 'bad.ttl'
                if failure == 'invalid':
                    bad.write_text('not valid Turtle !!', encoding='utf-8')
                output = directory / 'views'
                result = subprocess.run(
                    [sys.executable, str(PACKAGE / 'scripts/export_graph.py'),
                     str(FIXTURE / 'KNOWLEDGE.ttl'), '--modules',
                     str(FIXTURE / 'knowledge/delivery.ttl'), str(bad),
                     '--output-dir', str(output)],
                    capture_output=True, text=True, timeout=30)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(output.exists())


if __name__ == '__main__':
    unittest.main()
