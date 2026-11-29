"""OpenCode package contract checks; no agent execution or remote documentation needed."""
import unittest

from skill_checks import OPENCODE, ROOT, assert_frontmatter_valid, assert_local_links_resolve, frontmatter


class OpenCodeSkillTests(unittest.TestCase):
    def test_frontmatter_uses_supported_fields_and_types(self):
        assert_frontmatter_valid(self, OPENCODE)

    def test_skill_and_guide_links_resolve_locally(self):
        assert_local_links_resolve(self, [OPENCODE / 'SKILL.md', ROOT / 'docs/opencode.md'])

    def test_guide_invokes_the_skill_by_id(self):
        guide = (ROOT / 'docs/opencode.md').read_text(encoding='utf-8')
        self.assertIn('@' + frontmatter(OPENCODE)['name'], guide)


if __name__ == '__main__':
    unittest.main()
