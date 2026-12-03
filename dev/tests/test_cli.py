"""Integration tests of the public commands, using isolated local files."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
TURTLE = '@prefix e: <urn:book:> . e:book e:chapter e:intro . e:intro e:title "Introduction" .'


class CommandLineTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.directory = Path(self.temporary.name).resolve()
        self.source = self.directory / 'materials with spaces' / 'AGENTS.md'
        self.source.parent.mkdir()
        self.source.write_text('# Existing project guidance\n' + TURTLE, encoding='utf-8')

    def run_command(self, command, *args):
        return subprocess.run(
            [sys.executable, str(ROOT / 'skills' / 'semantic-knowledge-graph-codex' / 'scripts' / command), *map(str, args)],
            cwd=self.directory, capture_output=True, text=True, timeout=30,
        )

    def test_validate_turtle_in_markdown_named_file_from_another_directory(self):
        result = self.run_command('validate_graph.py', self.source)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(json.loads(result.stdout)['valid'])
        self.assertEqual(json.loads(result.stdout)['triples'], 2)

    def test_default_export_creates_all_formats_and_preserves_input(self):
        original = self.source.read_bytes()
        result = self.run_command('export_graph.py', self.source)
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        output = self.directory / 'visualizations'
        expected = {output / ('AGENTS' + suffix) for suffix in
                    ['.html', '.svg', '.mmd', '.md', '.mermaid-config.json']}
        self.assertEqual(set(map(Path, report['outputs'])), expected)
        self.assertEqual(set(output.iterdir()), expected)
        self.assertTrue(all(path.stat().st_size for path in expected))
        ET.parse(output / 'AGENTS.svg')
        self.assertEqual(self.source.read_bytes(), original)

    def test_requested_formats_title_and_output_path(self):
        output = self.directory / 'views with spaces'
        result = self.run_command('export_graph.py', self.source, '--formats', 'svg',
                                  '--output-dir', output, '--stem', 'my-book',
                                  '--title', 'Résumé & education')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(set(output.iterdir()), {output / 'my-book.svg'})
        root = ET.parse(output / 'my-book.svg').getroot()
        self.assertEqual(root.find('{http://www.w3.org/2000/svg}title').text, 'Résumé & education')

    def test_missing_input_reports_failure_without_creating_outputs(self):
        for command in ['validate_graph.py', 'export_graph.py']:
            with self.subTest(command=command):
                result = self.run_command(command, self.directory / 'missing.ttl')
                self.assertNotEqual(result.returncode, 0)
                if command == 'validate_graph.py':
                    self.assertFalse(json.loads(result.stdout)['valid'])
                else:
                    self.assertIn('Export failed:', result.stderr)
        self.assertFalse((self.directory / 'visualizations').exists())

    def test_invalid_options_do_not_create_outputs(self):
        for args in [('--formats', 'pdf'), ('--stem', '../escape')]:
            with self.subTest(args=args):
                result = self.run_command('export_graph.py', self.source, *args)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse((self.directory / 'visualizations').exists())

    def test_output_directory_cannot_be_a_file(self):
        target = self.directory / 'existing.txt'
        target.write_text('retain this', encoding='utf-8')
        result = self.run_command('export_graph.py', self.source, '--output-dir', target)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(target.read_text(encoding='utf-8'), 'retain this')

    def test_namespace_validation_is_opt_in_and_repeatable(self):
        result = self.run_command('validate_graph.py', self.source, '--namespace', 'urn:book:',
                                  '--namespace', 'urn:other:')
        self.assertNotEqual(result.returncode, 0)
        report = json.loads(result.stdout)
        self.assertFalse(report['valid'])
        self.assertEqual(set(report['undefined_local_terms']), {'urn:book:chapter', 'urn:book:title'})

    def test_disconnected_input_fails_validation(self):
        self.source.write_text(TURTLE + '\n<urn:isolated> <urn:value> "x" .', encoding='utf-8')
        result = self.run_command('validate_graph.py', self.source)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout)['resource_components'], 2)

    def test_existing_outputs_need_explicit_replacement(self):
        first = self.run_command('export_graph.py', self.source, '--formats', 'svg')
        self.assertEqual(first.returncode, 0, first.stderr)
        output = self.directory / 'visualizations' / 'AGENTS.svg'
        original = output.read_bytes()
        again = self.run_command('export_graph.py', self.source, '--formats', 'svg', '--title', 'Revised')
        self.assertNotEqual(again.returncode, 0)
        self.assertIn('--force', again.stderr)
        self.assertEqual(output.read_bytes(), original)
        forced = self.run_command('export_graph.py', self.source, '--formats', 'svg', '--title', 'Revised', '--force')
        self.assertEqual(forced.returncode, 0, forced.stderr)
        self.assertEqual(ET.parse(output).getroot().find('{http://www.w3.org/2000/svg}title').text, 'Revised')

    def test_different_inputs_get_different_default_outputs(self):
        other = self.directory / 'portfolio.ttl'
        other.write_text(TURTLE, encoding='utf-8')
        for source in [self.source, other]:
            result = self.run_command('export_graph.py', source, '--formats', 'svg')
            self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual({p.name for p in (self.directory / 'visualizations').iterdir()},
                         {'AGENTS.svg', 'portfolio.svg'})

    def test_force_never_overwrites_the_source_graph(self):
        original = self.source.read_bytes()
        result = self.run_command('export_graph.py', self.source, '--formats', 'markdown',
                                  '--output-dir', self.source.parent, '--force')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('overwrite input', result.stderr)
        self.assertEqual(self.source.read_bytes(), original)
