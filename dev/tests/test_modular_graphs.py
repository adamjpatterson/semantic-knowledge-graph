"""Catalog and module directory visualization checks."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from rdflib import Namespace

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = ROOT / 'skills/semantic-knowledge-graph-codex'
sys.path.insert(0, str(PACKAGE / 'scripts'))
from graph_io import load_graph
from validate_graph import validate

FIXTURE = ROOT / 'dev/tests/fixtures/modular'
CATALOG = Namespace('urn:example:catalog:')
QUEUE = Namespace('urn:example:queue:')

def data(path):
    html = path.read_text()
    return json.loads(re.search(r'<script id="data" type="application/json">(.*?)</script>', html, re.S).group(1))

class ModularGraphTests(unittest.TestCase):
    def run_export(self, *args):
        return subprocess.run([sys.executable, str(PACKAGE / 'scripts/export_graph.py'), *map(str, args)],
                              capture_output=True, text=True, timeout=30)

    def test_catalog_and_modules_validate_independently(self):
        catalog = load_graph(FIXTURE / 'KNOWLEDGE.ttl')
        self.assertTrue(validate(catalog)['valid'])
        for module in (FIXTURE / 'knowledge').glob('*.ttl'):
            self.assertTrue(validate(load_graph(module))['valid'])

    def test_catalog_only_omits_module_content(self):
        with tempfile.TemporaryDirectory() as temp:
            result = self.run_export(FIXTURE / 'KNOWLEDGE.ttl', '--output-dir', temp)
            self.assertEqual(result.returncode, 0, result.stderr)
            terms = {n['term'] for n in data(Path(temp) / 'KNOWLEDGE.html')['nodes']}
            self.assertNotIn(QUEUE.Writable.n3(), terms)
            self.assertIn(CATALOG['index'].n3(), terms)

    def test_catalog_and_direct_child_modules_are_combined(self):
        with tempfile.TemporaryDirectory() as temp:
            result = self.run_export(FIXTURE / 'KNOWLEDGE.ttl', '--module-dir', 'knowledge', '--output-dir', temp)
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = data(Path(temp) / 'KNOWLEDGE.html')
            terms = {n['term'] for n in payload['nodes']}
            self.assertIn(QUEUE.Writable.n3(), terms)
            self.assertIn(CATALOG['index'].n3(), terms)
            self.assertGreater(len(payload['edges']), len(load_graph(FIXTURE / 'KNOWLEDGE.ttl')))

    def test_custom_directory_and_nested_files_are_not_loaded(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            catalog = root / 'KNOWLEDGE.ttl'
            catalog.write_bytes((FIXTURE / 'KNOWLEDGE.ttl').read_bytes())
            modules = root / 'custom modules'
            modules.mkdir()
            (modules / 'part.ttl').write_text('<urn:included> <urn:p> <urn:value> .')
            (modules / 'nested').mkdir()
            (modules / 'nested/part.ttl').write_text('<urn:excluded> <urn:p> <urn:value> .')
            result = self.run_export(catalog, '--module-dir', 'custom modules', '--output-dir', root/'views')
            self.assertEqual(result.returncode, 0, result.stderr)
            terms = {n['term'] for n in data(root/'views/KNOWLEDGE.html')['nodes']}
            self.assertIn('<urn:included>', terms)
            self.assertNotIn('<urn:excluded>', terms)

    def test_missing_or_bad_module_does_not_create_output(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            catalog = root / 'KNOWLEDGE.ttl'
            catalog.write_text('<urn:a> <urn:p> <urn:b> .')
            for content in (None, 'not valid Turtle !!'):
                modules = root / 'modules'
                modules.mkdir(exist_ok=True)
                bad = modules / 'bad.ttl'
                if content is not None:
                    bad.write_text(content)
                result = self.run_export(catalog, '--module-dir', modules, '--output-dir', root/'views')
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse((root/'views').exists())

    def test_module_output_hardlink_is_protected(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            catalog = root/'catalog.ttl'
            catalog.write_text('<urn:a> <urn:p> <urn:b> .')
            modules = root/'modules'
            modules.mkdir()
            module = modules/'part.ttl'
            module.write_text('<urn:b> <urn:p> <urn:c> .')
            output = root/'catalog.html'
            output.hardlink_to(module)
            result = self.run_export(catalog, '--module-dir', modules, '--output-dir', root, '--force')
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(module.read_text(), '<urn:b> <urn:p> <urn:c> .')

if __name__ == '__main__':
    unittest.main()
