"""Integration checks for SKG's validator and ttl-explorer adapter."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
TURTLE = '<urn:a> <urn:p> <urn:b> .'

class CommandLineTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.directory = Path(self.temporary.name)
        self.source = self.directory / 'graph.ttl'
        self.source.write_text(TURTLE)

    def run_command(self, command, *args):
        return subprocess.run([sys.executable, str(ROOT / 'skills/semantic-knowledge-graph-codex/scripts' / command),
                               *map(str, args)], cwd=self.directory, capture_output=True, text=True, timeout=30)

    def test_default_export_is_offline_html(self):
        result = self.run_command('export_graph.py', self.source)
        self.assertEqual(result.returncode, 0, result.stderr)
        output = self.directory / 'visualizations/graph.html'
        self.assertTrue(output.is_file())
        self.assertEqual(json.loads(result.stdout)['outputs'], [str(output)])
        self.assertIn('type="application/json"', output.read_text())
        self.assertEqual(self.source.read_text(), TURTLE)

    def test_custom_stem_and_output_directory(self):
        result = self.run_command('export_graph.py', self.source, '--stem', 'custom', '--output-dir', 'views')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((self.directory / 'views/custom.html').is_file())

    def test_existing_output_needs_force(self):
        self.assertEqual(self.run_command('export_graph.py', self.source).returncode, 0)
        first = (self.directory / 'visualizations/graph.html').read_bytes()
        result = self.run_command('export_graph.py', self.source)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((self.directory / 'visualizations/graph.html').read_bytes(), first)
        self.assertEqual(self.run_command('export_graph.py', self.source, '--force').returncode, 0)

    def test_invalid_input_and_options_create_no_output(self):
        for args in ((self.directory / 'missing.ttl',), (self.source, '--formats', 'svg'),
                     (self.source, '--stem', '../escape')):
            with self.subTest(args=args):
                self.assertNotEqual(self.run_command('export_graph.py', *args).returncode, 0)
                self.assertFalse((self.directory / 'visualizations').exists())

    def test_validator_remains_independent(self):
        result = self.run_command('validate_graph.py', self.source)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(json.loads(result.stdout)['valid'])
        self.source.write_text(TURTLE + '\n<urn:isolated> <urn:value> "x" .')
        report = self.run_command('validate_graph.py', self.source)
        self.assertNotEqual(report.returncode, 0)
        self.assertEqual(json.loads(report.stdout)['resource_components'], 2)

    def test_bad_turtle_creates_no_output(self):
        self.source.write_text('not valid turtle !!')
        self.assertNotEqual(self.run_command('export_graph.py', self.source).returncode, 0)
        self.assertFalse((self.directory / 'visualizations').exists())

if __name__ == '__main__':
    unittest.main()
