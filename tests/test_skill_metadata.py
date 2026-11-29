"""Package contract checks; no agent execution or remote documentation needed."""
from pathlib import Path
import re
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
CODEX = ROOT / 'skills/semantic-knowledge-graph-codex'
CLAUDE = ROOT / 'skills/semantic-knowledge-graph-claude'
PACKAGES = [CODEX, CLAUDE]
SHARED = ['LICENSE', 'requirements.txt', 'scripts', 'assets',
          'references/visualization-template.md', 'references/visualization-tools.md']


def frontmatter(package):
    return yaml.safe_load((package / 'SKILL.md').read_text(encoding='utf-8').split('---', 2)[1])


def files(path):
    if path.is_file():
        return {Path(): path.read_bytes()}
    return {item.relative_to(path): item.read_bytes() for item in sorted(path.rglob('*'))
            if item.is_file() and '__pycache__' not in item.parts}


class SkillMetadataTests(unittest.TestCase):
    def test_frontmatter_uses_supported_fields_and_types(self):
        for package in PACKAGES:
            with self.subTest(package=package.name):
                parts = (package / 'SKILL.md').read_text(encoding='utf-8').split('---', 2)
                self.assertEqual(parts[0], '')
                self.assertEqual(len(parts), 3)
                metadata = yaml.safe_load(parts[1])
                self.assertLessEqual(set(metadata), {'name', 'description', 'license', 'compatibility',
                                                   'metadata', 'allowed-tools'})
                self.assertRegex(metadata['name'], r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
                self.assertLessEqual(len(metadata['name']), 64)
                self.assertEqual(metadata['name'], package.name)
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

    def test_packages_share_version(self):
        self.assertEqual({frontmatter(package)['metadata']['version'] for package in PACKAGES}, {'0.2.0'})

    def test_shared_files_are_identical(self):
        for name in SHARED:
            with self.subTest(name=name):
                self.assertEqual(files(CODEX / name), files(CLAUDE / name))

    def test_skill_and_readme_links_resolve_locally(self):
        documents = [package / 'SKILL.md' for package in PACKAGES]
        documents += [ROOT / 'README.md', ROOT / 'docs/codex.md', ROOT / 'docs/claude-code.md']
        for document in documents:
            for link in re.findall(r'\]\(([^)]+)\)', document.read_text(encoding='utf-8')):
                if '://' not in link and not link.startswith('#'):
                    with self.subTest(document=document, link=link):
                        self.assertTrue((document.parent / link.split('#')[0]).exists())

    def test_interface_prompt_invokes_the_skill(self):
        interface = yaml.safe_load((CODEX / 'agents/openai.yaml').read_text(encoding='utf-8'))['interface']
        self.assertIn('$' + frontmatter(CODEX)['name'], interface['default_prompt'])
        self.assertTrue(25 <= len(interface['short_description']) <= 64)

    def test_claude_skill_uses_its_own_directory_and_instruction_file(self):
        text = (CLAUDE / 'SKILL.md').read_text(encoding='utf-8')
        self.assertIn('${CLAUDE_SKILL_DIR}/scripts/validate_graph.py', text)
        self.assertNotIn('$semantic-knowledge-graph', text)
        for path in [CLAUDE / 'SKILL.md', CLAUDE / 'references/construction-template.md']:
            with self.subTest(path=path.name):
                self.assertNotIn('AGENTS.md', path.read_text(encoding='utf-8'))
                self.assertIn('CLAUDE.md', path.read_text(encoding='utf-8'))
        guide = (ROOT / 'docs/claude-code.md').read_text(encoding='utf-8')
        self.assertIn('/' + frontmatter(CLAUDE)['name'], guide)
