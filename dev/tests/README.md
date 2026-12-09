# Tests

Use the environment and verification commands in [maintenance.md](../maintenance.md).

## Coverage map

| Suite | Behavior checked |
| --- | --- |
| `test_graph_tools.py` | Connectivity, local definitions, RDF identity and lexical spellings |
| `test_modular_graphs.py` | Catalog-only and combined HTML views, custom module directories, nonrecursive discovery, and input protection |
| `test_cli.py` | HTML output, custom filenames, invalid inputs, replacement policy, and validation |
| `test_sync_packages.py` | Missing/stale/new/obsolete copies, platform-file preservation, source failures, file/directory transitions, Python caches |
| `test_packages.py` | Shared versions, synchronization check, root README links |
| `codex/test_codex_skill.py` | Frontmatter, invocation metadata, local skill and guide links |
| `claude-code/test_claude_code_skill.py` | Frontmatter, skill-directory paths, invocation, local links |
| `opencode/test_opencode_skill.py` | Frontmatter, skill-ID invocation, local links |

The graph-tool and CLI suites exercise the Codex package's shared code.
Package consistency checks establish that the other packages contain identical
copies. Codex here identifies the package under test, not the maintenance agent.
Platform-specific instruction tests inspect metadata and text, not live agents.

## Test design

Use temporary directories for file-writing tests and synthetic fixtures for source
material. `fixtures/queue.ttl` and `fixtures/queue-reference.md` describe a fictional
API. `fixtures/modular/` supplies a catalog and two related graphs for checking
catalog and module directory viewing. Temporary projects also exercise
hidden `.knowledge/`, visible `knowledge/`, and custom module directories. These are
software fixtures, not evaluations of model-generated segmentation. Other tests
create small graphs for specific cases.

Retain regressions when refactoring. Add tests for demonstrated failures and observable
behavior rather than exact prose or incidental layout coordinates. The synchronization
suite runs the real build CLI against isolated miniature repositories.

## Verification limits

The ttl-explorer package tests cover its viewer. Browser rendering,
gestures, actual downloads, accessibility, and visual readability require manual
checks.

Live agent installation, invocation, and instruction-file loading require manual
checks. Software tests do not establish graph factual accuracy, construction quality,
or improved LLM reasoning.
