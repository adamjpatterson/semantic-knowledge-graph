"""Codex package contract checks; no agent execution or remote documentation needed."""
import unittest

import yaml

from skill_checks import CODEX, ROOT, assert_frontmatter_valid, assert_local_links_resolve, frontmatter


class CodexSkillTests(unittest.TestCase):
    def test_frontmatter_uses_supported_fields_and_types(self):
        assert_frontmatter_valid(self, CODEX)

    def test_skill_and_guide_links_resolve_locally(self):
        assert_local_links_resolve(self, [CODEX / 'SKILL.md', ROOT / 'docs/codex.md'])

    def test_interface_prompt_invokes_the_skill(self):
        interface = yaml.safe_load((CODEX / 'agents/openai.yaml').read_text(encoding='utf-8'))['interface']
        self.assertIn('$' + frontmatter(CODEX)['name'], interface['default_prompt'])
        self.assertTrue(25 <= len(interface['short_description']) <= 64)


if __name__ == '__main__':
    unittest.main()
