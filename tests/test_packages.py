"""Check package copies against authoritative shared sources and package contracts."""
import subprocess
import sys
import unittest

from skill_checks import PACKAGES, ROOT, assert_local_links_resolve, frontmatter



class PackageTests(unittest.TestCase):
    def test_packages_share_version(self):
        versions = [frontmatter(package)['metadata']['version'] for package in PACKAGES]
        self.assertTrue(all(versions))
        self.assertEqual(len(set(versions)), 1)

    def test_packages_match_shared_sources(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / 'scripts/sync_packages.py'), '--check'],
            cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_readme_links_resolve_locally(self):
        assert_local_links_resolve(self, [ROOT / 'README.md'])


if __name__ == '__main__':
    unittest.main()
