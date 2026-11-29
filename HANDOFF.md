# Handoff: `claude-feature`

Notes from Claude (Claude Opus 5.5) for the agent merging this branch. Delete
this file before merging; it is not project documentation.

## Commits

Branch `claude-feature` is based on `670836f` and contains:

- `187f07e` Add Claude Code package (pre-existing work in progress): a snapshot
  of work that was uncommitted before Claude's session. Claude did not write
  it, so it has no Claude co-author trailer.
- `cc3a367` Load graphs by instruction instead of saving them to CLAUDE.md
  (Claude Opus 5.5):
  - The Claude skill never writes the graph to `CLAUDE.md`, because Claude Code
    reads Turtle's `@prefix` and `@base` lines in `CLAUDE.md` as file imports.
  - `docs/claude.md` explains how to load the graph: ask Claude to read it, or
    add a plain `CLAUDE.md` instruction to read it.
  - Package tests are split into `tests/codex/` and `tests/claude/`, with
    shared helpers in `tests/skill_checks.py` and cross-package checks in
    `tests/test_packages.py`. They replace `tests/test_skill_metadata.py`.
  - The Claude guide is renamed from `docs/claude-code.md` to `docs/claude.md`.
- `ef403ce` Align Claude package with graph reasoning hypothesis (Claude Opus
  5.5): brings `670836f`'s construction prompt, validation wording, and
  LLM-reasoning guide text into the Claude package and `docs/claude.md`. The
  Claude package now differs from the Codex package only in the Claude-specific
  parts: the `CLAUDE.md` rule, `${CLAUDE_SKILL_DIR}` paths, and the name and
  compatibility fields.
- The commit adding this file.

All 41 Python tests and 4 JavaScript tests pass with
`python -m unittest discover -s tests -v` and
`node --test tests/test_viewer.cjs`.

## Points to review

- **`.ttl` import claim:** `docs/claude.md` says Claude Code 2.1.287 skips
  `.ttl` files as `CLAUDE.md` imports, and treats `@prefix`/`@base` lines in
  imported files as imports too. This comes from reading the installed Claude
  Code program, not from a test or Anthropic's documentation. Branch `23ececb`
  ("Record the tested behavior of Turtle @ lines under Claude imports") covers
  the same topic. Where the two disagree, prefer the tested result.
- **Exact-wording test:** `tests/claude/test_claude_skill.py` checks for the
  exact phrase "Never save the graph to `CLAUDE.md`" in the Claude `SKILL.md`
  and construction template. `tests/README.md` asks for tests not to check
  documentation wording. The check was kept because the phrase states a rule
  the skill must follow, but it could be loosened.
- **Shared scripts:** `test_cli.py`, `test_graph_tools.py`, and
  `test_viewer.cjs` run only the Codex package's copy of the shared scripts and
  viewer. The Claude copy is covered only by `test_packages.py`, which checks
  that the shared files are identical.
