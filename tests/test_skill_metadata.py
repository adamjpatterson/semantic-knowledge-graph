"""Package contract checks; no agent execution or remote documentation needed."""
from pathlib import Path
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]


class SkillMetadataTests(unittest.TestCase):
    def test_frontmatter_uses_supported_fields_and_types(self):
        parts = (ROOT / 'SKILL.md').read_text(encoding='utf-8').split('---', 2)
        self.assertEqual(parts[0], '')
        self.assertEqual(len(parts), 3)
        metadata = yaml.safe_load(parts[1])
        self.assertLessEqual(set(metadata), {'name', 'description', 'license', 'compatibility',
                                           'metadata', 'allowed-tools'})
        self.assertRegex(metadata['name'], r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
        self.assertLessEqual(len(metadata['name']), 64)
        for key, limit in [('description', 1024), ('compatibility', 500)]:
            if key == 'description' or key in metadata:
                self.assertIsInstance(metadata[key], str)
                self.assertTrue(1 <= len(metadata[key]) <= limit)
        for key in ['license', 'allowed-tools']:
            if key in metadata:
                self.assertIsInstance(metadata[key], str)
        for key, value in metadata.get('metadata', {}).items():
            self.assertIsInstance(key, str)
            self.assertIsInstance(value, str)

    def test_skill_and_readme_links_resolve_locally(self):
        documents = ['SKILL.md', 'README.md', *sorted(
            path.relative_to(ROOT).as_posix() for path in (ROOT / 'docs').glob('*.md'))]
        for name in documents:
            base = (ROOT / name).parent
            for link in re.findall(r'\]\(([^)]+)\)', (ROOT / name).read_text(encoding='utf-8')):
                if '://' not in link and not link.startswith('#'):
                    with self.subTest(document=name, link=link):
                        self.assertTrue((base / link.split('#')[0]).exists())

    def test_interface_prompt_invokes_the_skill(self):
        metadata = yaml.safe_load((ROOT / 'SKILL.md').read_text(encoding='utf-8').split('---', 2)[1])
        interface = yaml.safe_load((ROOT / 'agents/openai.yaml').read_text(encoding='utf-8'))['interface']
        self.assertIn('$' + metadata['name'], interface['default_prompt'])
        self.assertTrue(25 <= len(interface['short_description']) <= 64)
