"""Exercise synchronization through its public CLI in isolated repositories."""
from pathlib import Path
import shutil
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


class SynchronizationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / 'repository'
        self.root.mkdir(parents=True)
        (self.root / 'dev').mkdir()
        shutil.copyfile(ROOT / 'dev/build.py', self.root / 'dev/build.py')
        for name in ('requirements.txt', 'scripts/tool.py', 'assets/viewer.html',
                     'references/modular-graphs.md', 'references/update-graph.md',
                     'references/visualization-template.md',
                     'references/visualization-tools.md'):
            self.write('shared/' + name, 'source: ' + name)
        self.write('LICENSE', 'license')
        self.package = 'skills/semantic-knowledge-graph-codex/'

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def run_sync(self, *args):
        return subprocess.run([sys.executable, str(self.root / 'dev/build.py'), *args],
                              cwd=self.temp.name, capture_output=True, text=True)

    def synchronize(self):
        result = self.run_sync()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_missing_copies_and_check_mode_does_not_write(self):
        result = self.run_sync('--check')
        self.assertEqual(result.returncode, 1)
        self.assertIn('Stale or missing:', result.stdout)
        self.assertFalse((self.root / 'skills').exists())
        self.synchronize()
        for client in ('codex', 'claude-code', 'opencode'):
            package = self.root / 'skills' / f'semantic-knowledge-graph-{client}'
            self.assertEqual((package / 'scripts/tool.py').read_text(), 'source: scripts/tool.py')
            self.assertEqual((package / 'LICENSE').read_text(), 'license')
        self.assertEqual(self.run_sync('--check').returncode, 0)

    def test_stale_copy_is_detected_without_writing_and_repaired(self):
        self.synchronize()
        destination = self.write(self.package + 'requirements.txt', 'stale')
        self.assertEqual(self.run_sync('--check').returncode, 1)
        self.assertEqual(destination.read_text(), 'stale')
        self.synchronize()
        self.assertEqual(destination.read_bytes(), (self.root / 'shared/requirements.txt').read_bytes())
        self.assertEqual(self.run_sync('--check').returncode, 0)

    def test_new_nested_shared_files_are_discovered(self):
        self.synchronize()
        self.write('shared/scripts/nested/new.py', 'new script')
        self.write('shared/assets/new.css', 'new asset')
        self.assertEqual(self.run_sync('--check').returncode, 1)
        self.synchronize()
        self.assertEqual((self.root / self.package / 'scripts/nested/new.py').read_text(), 'new script')
        self.assertEqual((self.root / self.package / 'assets/new.css').read_text(), 'new asset')
        self.assertEqual(self.run_sync('--check').returncode, 0)

    def test_obsolete_files_removed_only_in_managed_directories(self):
        self.synchronize()
        (self.root / 'shared/scripts/tool.py').unlink()
        obsolete = self.write(self.package + 'assets/old.svg', 'obsolete')
        preserved = [self.write(self.package + name, 'platform specific') for name in
                     ('SKILL.md', 'references/construction-template.md', 'references/custom.md',
                      'agents/openai.yaml', 'custom.txt')]
        result = self.run_sync('--check')
        self.assertEqual(result.returncode, 1)
        self.assertIn('Obsolete:', result.stdout)
        self.assertTrue(obsolete.exists())
        self.synchronize()
        self.assertFalse(obsolete.exists())
        self.assertFalse((self.root / self.package / 'scripts/tool.py').exists())
        for path in preserved:
            self.assertEqual(path.read_text(), 'platform specific')
        self.assertEqual(self.run_sync('--check').returncode, 0)

    def test_missing_authoritative_source_fails_before_changes(self):
        (self.root / 'shared/requirements.txt').unlink()
        result = self.run_sync()
        self.assertEqual(result.returncode, 1)
        self.assertIn('shared source', result.stdout)
        self.assertFalse((self.root / 'skills').exists())

    def test_unreadable_shared_directory_fails_without_deleting_copies(self):
        self.synchronize()
        directory = self.root / 'shared/scripts'
        directory.chmod(0)
        try:
            if os.access(directory, os.R_OK):
                self.skipTest('User can bypass directory permissions')
            for args in ((), ('--check',)):
                result = self.run_sync(*args)
                self.assertEqual(result.returncode, 1)
                self.assertIn('Permission denied', result.stdout)
                self.assertTrue((self.root / self.package / 'scripts/tool.py').exists())
        finally:
            directory.chmod(0o755)

    def test_managed_file_can_become_directory(self):
        self.synchronize()
        (self.root / 'shared/scripts/tool.py').unlink()
        self.write('shared/scripts/tool.py/child.py', 'replacement')
        self.assertEqual(self.run_sync('--check').returncode, 1)
        self.synchronize()
        self.assertEqual((self.root / self.package / 'scripts/tool.py/child.py').read_text(), 'replacement')
        self.assertEqual(self.run_sync('--check').returncode, 0)

    def test_managed_directory_can_become_file(self):
        self.write('shared/assets/previous/nested/child.txt', 'old')
        self.synchronize()
        shutil.rmtree(self.root / 'shared/assets/previous')
        self.write('shared/assets/previous', 'replacement')
        self.assertEqual(self.run_sync('--check').returncode, 1)
        self.synchronize()
        self.assertEqual((self.root / self.package / 'assets/previous').read_text(), 'replacement')
        self.assertEqual(self.run_sync('--check').returncode, 0)

    def test_directory_to_file_replacement_removes_only_its_caches(self):
        self.write('shared/scripts/old/module.py', 'old module')
        self.synchronize()
        for client in ('codex', 'claude-code', 'opencode'):
            package = f'skills/semantic-knowledge-graph-{client}/'
            self.write(package + 'scripts/old/__pycache__/module.pyc', 'old cache')
            self.write(package + 'scripts/old/module.pyc', 'legacy cache')
            self.write(package + 'scripts/__pycache__/other.pyc', 'keep cache')
        shutil.rmtree(self.root / 'shared/scripts/old')
        self.write('shared/scripts/old', 'replacement')
        self.assertEqual(self.run_sync('--check').returncode, 1)
        self.assertTrue((self.root / self.package / 'scripts/old/module.py').exists())
        self.synchronize()
        for client in ('codex', 'claude-code', 'opencode'):
            package = self.root / 'skills' / f'semantic-knowledge-graph-{client}'
            self.assertEqual((package / 'scripts/old').read_text(), 'replacement')
            self.assertEqual((package / 'scripts/__pycache__/other.pyc').read_text(), 'keep cache')
        self.assertEqual(self.run_sync('--check').returncode, 0)

    def test_python_caches_are_ignored(self):
        self.write('shared/scripts/__pycache__/tool.pyc', 'cache')
        self.write('shared/scripts/tool.pyc', 'cache')
        self.synchronize()
        cache = self.write(self.package + 'scripts/__pycache__/local.pyc', 'local cache')
        self.assertEqual(self.run_sync('--check').returncode, 0)
        self.synchronize()
        self.assertTrue(cache.exists())
        self.assertFalse((self.root / self.package / 'scripts/tool.pyc').exists())


if __name__ == '__main__':
    unittest.main()
