"""Cross-package checks: what the Codex, Claude Code, and OpenCode packages must keep in common."""
from pathlib import Path
import unittest

from skill_checks import PACKAGES, ROOT, assert_local_links_resolve, frontmatter

SHARED = ['LICENSE', 'requirements.txt', 'scripts', 'assets',
          'references/visualization-template.md', 'references/visualization-tools.md']


def files(path):
    if path.is_file():
        return {Path(): path.read_bytes()}
    return {item.relative_to(path): item.read_bytes() for item in sorted(path.rglob('*'))
            if item.is_file() and '__pycache__' not in item.parts}


class PackageTests(unittest.TestCase):
    def test_packages_share_version(self):
        versions = [frontmatter(package)['metadata']['version'] for package in PACKAGES]
        self.assertTrue(all(versions))
        self.assertEqual(len(set(versions)), 1)

    def test_shared_files_are_identical(self):
        for name in SHARED:
            with self.subTest(name=name):
                reference = files(PACKAGES[0] / name)
                for package in PACKAGES[1:]:
                    self.assertEqual(files(package / name), reference,
                                     f'{package.name} differs from {PACKAGES[0].name} in {name}')

    def test_readme_links_resolve_locally(self):
        assert_local_links_resolve(self, [ROOT / 'README.md'])


if __name__ == '__main__':
    unittest.main()
