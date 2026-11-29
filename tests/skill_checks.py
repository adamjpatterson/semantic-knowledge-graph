"""Shared helpers for package contract tests; not a test module itself."""
from pathlib import Path
import re

import yaml

ROOT = Path(__file__).resolve().parents[1]
CODEX = ROOT / 'skills/semantic-knowledge-graph-codex'
CLAUDE_CODE = ROOT / 'skills/semantic-knowledge-graph-claude-code'
OPENCODE = ROOT / 'skills/semantic-knowledge-graph-opencode'
PACKAGES = [CODEX, CLAUDE_CODE, OPENCODE]


def frontmatter(package):
    return yaml.safe_load((package / 'SKILL.md').read_text(encoding='utf-8').split('---', 2)[1])


def assert_frontmatter_valid(test, package):
    parts = (package / 'SKILL.md').read_text(encoding='utf-8').split('---', 2)
    test.assertEqual(parts[0], '')
    test.assertEqual(len(parts), 3)
    metadata = yaml.safe_load(parts[1])
    test.assertLessEqual(set(metadata), {'name', 'description', 'license', 'compatibility',
                                         'metadata', 'allowed-tools'})
    test.assertRegex(metadata['name'], r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
    test.assertLessEqual(len(metadata['name']), 64)
    test.assertEqual(metadata['name'], package.name)
    for key, limit in [('description', 1024), ('compatibility', 500)]:
        if key == 'description' or key in metadata:
            test.assertIsInstance(metadata[key], str)
            test.assertTrue(1 <= len(metadata[key]) <= limit)
    for key in ['license', 'allowed-tools']:
        if key in metadata:
            test.assertIsInstance(metadata[key], str)
    for key, value in metadata.get('metadata', {}).items():
        test.assertIsInstance(key, str)
        test.assertIsInstance(value, str)


def assert_local_links_resolve(test, documents):
    for document in documents:
        for link in re.findall(r'\]\(([^)]+)\)', document.read_text(encoding='utf-8')):
            if '://' not in link and not link.startswith('#'):
                with test.subTest(document=document, link=link):
                    test.assertTrue((document.parent / link.split('#')[0]).exists())
