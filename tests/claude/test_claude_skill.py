"""Claude Code package contract checks; no agent execution or remote documentation needed."""
import unittest

from skill_checks import CLAUDE, ROOT, assert_frontmatter_valid, assert_local_links_resolve, frontmatter


class ClaudeSkillTests(unittest.TestCase):
    def test_frontmatter_uses_supported_fields_and_types(self):
        assert_frontmatter_valid(self, CLAUDE)

    def test_skill_and_guide_links_resolve_locally(self):
        assert_local_links_resolve(self, [CLAUDE / 'SKILL.md', ROOT / 'docs/claude.md'])

    def test_skill_uses_its_own_directory(self):
        text = (CLAUDE / 'SKILL.md').read_text(encoding='utf-8')
        self.assertIn('${CLAUDE_SKILL_DIR}/scripts/validate_graph.py', text)
        self.assertNotIn('$semantic-knowledge-graph', text)

    def test_graph_is_never_saved_to_an_instruction_file(self):
        for path in [CLAUDE / 'SKILL.md', CLAUDE / 'references/construction-template.md']:
            with self.subTest(path=path.name):
                text = path.read_text(encoding='utf-8')
                self.assertNotIn('AGENTS.md', text)
                self.assertIn('Never save the graph to `CLAUDE.md`', text)

    def test_guide_invokes_the_skill(self):
        guide = (ROOT / 'docs/claude.md').read_text(encoding='utf-8')
        self.assertIn('/' + frontmatter(CLAUDE)['name'], guide)


if __name__ == '__main__':
    unittest.main()
