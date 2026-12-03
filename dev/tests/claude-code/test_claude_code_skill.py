"""Claude Code package contract checks; no agent execution or remote documentation needed."""
import unittest

from skill_checks import CLAUDE_CODE, ROOT, assert_frontmatter_valid, assert_local_links_resolve, frontmatter


class ClaudeCodeSkillTests(unittest.TestCase):
    def test_frontmatter_uses_supported_fields_and_types(self):
        assert_frontmatter_valid(self, CLAUDE_CODE)

    def test_skill_and_guide_links_resolve_locally(self):
        assert_local_links_resolve(self, [CLAUDE_CODE / 'SKILL.md', ROOT / 'docs/claude-code.md'])

    def test_skill_uses_its_own_directory(self):
        text = (CLAUDE_CODE / 'SKILL.md').read_text(encoding='utf-8')
        self.assertIn('${CLAUDE_SKILL_DIR}/scripts/validate_graph.py', text)
        self.assertNotIn('$semantic-knowledge-graph', text)

    def test_guide_invokes_the_skill(self):
        guide = (ROOT / 'docs/claude-code.md').read_text(encoding='utf-8')
        self.assertIn('/' + frontmatter(CLAUDE_CODE)['name'], guide)


if __name__ == '__main__':
    unittest.main()
