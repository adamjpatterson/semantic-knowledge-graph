"""Run viewer behavior checks when Node.js is available; no browser required."""
from pathlib import Path
import shutil
import subprocess
import unittest


class ViewerTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which('node'), 'Node.js unavailable; viewer behavior checks skipped')
    def test_viewer_behavior(self):
        result = subprocess.run(
            [shutil.which('node'), '--test', str(Path(__file__).with_suffix('.cjs'))],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
