# Test suite

Run from the repository root in a chosen Python 3.10+ environment with Node.js
22+ available:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
node --test tests/test_viewer.cjs
```

Both commands must exit successfully. Discovery from `tests` includes the
package suites in `codex/`, `claude-code/`, and `opencode/`. The Python runner does not
invoke or silently skip the JavaScript suite. Node.js and PyYAML are development
requirements; graph export needs only Python and RDFLib.

| Suite | Contract checked |
| --- | --- |
| `test_graph_tools.py` | Structural validation, RDF preservation, deterministic exports, escaping, file protection, and generic display grouping |
| `test_cli.py` | Public command exit codes and JSON reports, default and selected outputs, paths with spaces, Turtle in `AGENTS.md`, and failure behavior |
| `codex/test_codex_skill.py` | Codex package: supported frontmatter fields and metadata types, `agents/openai.yaml` invocation, and local links in its skill and guide |
| `claude-code/test_claude_code_skill.py` | Claude Code package: supported frontmatter fields and metadata types, `${CLAUDE_SKILL_DIR}` paths, guide invocation, and local links in its skill and guide |
| `opencode/test_opencode_skill.py` | OpenCode package: supported frontmatter fields and metadata types, `@`-ID invocation in the guide, and local links in its skill and guide |
| `test_sync_packages.py` | Synchronization CLI: missing and stale copies, new shared files, obsolete managed outputs, preservation of platform-specific files, missing sources, unreadable directories, file/directory transitions, and Python cache exclusion |
| `test_packages.py` | Cross-package: shared version, package copies matching authoritative shared sources, and local links in the root README |
| `test_viewer.cjs` | JavaScript syntax, case-insensitive resource search, result ordering and selection, large-graph bounds calculations, search result counts, zoom scale limits, literal datatype and language display, selected-node triple counts, SVG text escaping, and self-relationship loop geometry |

File-writing tests use temporary directories. Fixtures are synthetic and contain
no personal materials. Existing regressions should be retained when behavior is
refactored; add tests for demonstrated failures or public behavior, rather than
exact documentation wording or layout coordinates.

The viewer unit tests execute its search and bounds functions in Node.js with
minimal DOM substitutes. They do not verify browser rendering, pan/zoom gestures,
SVG downloads, accessibility, or visual readability. The export tests verify
Mermaid source generation but do not render it with Mermaid. These suites also
do not assess graph factual accuracy or the agent's construction quality.

GitHub Actions runs both suites on Linux and macOS with Python 3.10 and 3.14,
and on Linux with Python 3.13. CI installs Node.js 22 explicitly, so viewer tests
are required in every job.

The CLI, graph-tool, and JavaScript suites exercise the Codex copy of the shared
implementation. The package check invokes the synchronization script in `--check` mode to establish
that all three packages contain the
scripts and viewer from `shared/`. Run `python build.py` after editing shared sources;
add `--check` to check copies without writing files.
Platform-specific agent behavior, including instruction-file handling, requires manual
checks; documentation text assertions
do not establish that behavior.
