"""Cross-package checks: what the Codex and Claude Code packages must keep in common."""
from pathlib import Path
import unittest

from skill_checks import CLAUDE, CODEX, ROOT, assert_local_links_resolve, frontmatter

SHARED = ['LICENSE', 'requirements.txt', 'scripts', 'assets',
          'references/visualization-template.md', 'references/visualization-tools.md']


def files(path):
    if path.is_file():
        return {Path(): path.read_bytes()}
    return {item.relative_to(path): item.read_bytes() for item in sorted(path.rglob('*'))
            if item.is_file() and '__pycache__' not in item.parts}


class PackageTests(unittest.TestCase):
    def test_packages_share_version(self):
        versions = [frontmatter(package)['metadata']['version'] for package in [CODEX, CLAUDE]]
        self.assertTrue(versions[0])
        self.assertEqual(versions[0], versions[1])

    def test_shared_files_are_identical(self):
        for name in SHARED:
            with self.subTest(name=name):
                self.assertEqual(files(CODEX / name), files(CLAUDE / name))

    def test_readme_links_resolve_locally(self):
        assert_local_links_resolve(self, [ROOT / 'README.md'])


if __name__ == '__main__':
    unittest.main()
