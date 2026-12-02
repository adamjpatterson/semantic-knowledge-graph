"""Check package copies against authoritative shared sources and package contracts."""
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

    def test_packages_match_shared_sources(self):
        for name in SHARED:
            with self.subTest(name=name):
                source = ROOT / 'LICENSE' if name == 'LICENSE' else ROOT / 'shared' / name
                self.assertTrue(source.exists(), f'Missing shared source: {source}')
                reference = files(source)
                for package in PACKAGES:
                    with self.subTest(package=package.name):
                        self.assertEqual(files(package / name), reference,
                                         f'{package.name}/{name} is stale; run make sync')

    def test_readme_links_resolve_locally(self):
        assert_local_links_resolve(self, [ROOT / 'README.md'])


if __name__ == '__main__':
    unittest.main()
