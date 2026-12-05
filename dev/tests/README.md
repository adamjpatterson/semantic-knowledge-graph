# Tests

Use the environment and verification commands in [maintenance.md](../maintenance.md).

## Coverage map

| Suite | Behavior checked |
| --- | --- |
| `test_graph_tools.py` | Connectivity, local definitions, RDF identity and lexical spellings, deterministic exports, escaping, file protection, grouping, self-loops |
| `test_modular_graphs.py` | Catalog file links, independent validation, combined module exports, shared IRIs, document-scoped blank nodes, lexical preservation, input protection, and no implicit loading |
| `test_cli.py` | Exit codes, JSON reports, format selection, paths with spaces, Turtle regardless of filename, invalid inputs, replacement policy |
| `test_sync_packages.py` | Missing/stale/new/obsolete copies, platform-file preservation, source failures, file/directory transitions, Python caches |
| `test_packages.py` | Shared versions, synchronization check, root README links |
| `codex/test_codex_skill.py` | Frontmatter, invocation metadata, local skill and guide links |
| `claude-code/test_claude_code_skill.py` | Frontmatter, skill-directory paths, invocation, local links |
| `opencode/test_opencode_skill.py` | Frontmatter, skill-ID invocation, local links |
| `test_viewer.cjs` | Syntax, resource search, ordering, large bounds, zoom, literal display and neighborhoods, triple counts, self-loops, SVG escaping and export sizing |

The graph-tool, CLI, and viewer suites exercise the Codex package's shared code.
Package consistency checks establish that the other packages contain identical
copies. Codex here identifies the package under test, not the maintenance agent.
Platform-specific instruction tests inspect metadata and text, not live agents.

## Test design

Use temporary directories for file-writing tests and synthetic fixtures for source
material. `fixtures/queue.ttl` and `fixtures/queue-reference.md` describe a fictional
API. `fixtures/modular/` supplies a catalog and two related graphs for checking
the existing tools with explicit modular inputs. Temporary projects also exercise
hidden `.knowledge/`, visible `knowledge/`, and custom module directories. These are
software fixtures, not evaluations of model-generated segmentation. Other tests
create small graphs for specific cases.

Retain regressions when refactoring. Add tests for demonstrated failures and observable
behavior rather than exact prose or incidental layout coordinates. The synchronization
suite runs the real build CLI against isolated miniature repositories.

## Verification limits

Viewer tests execute JavaScript with minimal DOM substitutes. Browser rendering,
gestures, actual downloads, accessibility, and visual readability require manual
checks. Export tests inspect Mermaid source without rendering it.

Live agent installation, invocation, and instruction-file loading require manual
checks. Software tests do not establish graph factual accuracy, construction quality,
or improved LLM reasoning.
