# Test suite

Run from the repository root in a chosen Python 3.10+ environment with Node.js
22+ available:

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
node --test tests/test_viewer.cjs
```

Both commands must exit successfully. The Python runner does not invoke or
silently skip the JavaScript suite. Node.js and PyYAML are development
requirements; graph export needs only Python and RDFLib.

| Suite | Contract checked |
| --- | --- |
| `test_graph_tools.py` | Structural validation, RDF preservation, deterministic exports, escaping, file protection, and generic display grouping |
| `test_cli.py` | Public command exit codes and JSON reports, default and selected outputs, paths with spaces, Turtle in `AGENTS.md`, and failure behavior |
| `test_skill_metadata.py` | Supported frontmatter fields, metadata types, UI invocation, identical shared files across the Codex and Claude Code packages, Claude Code skill paths, and local documentation links |
| `test_viewer.cjs` | JavaScript syntax, case-insensitive resource search, result ordering and selection, large-graph bounds calculations, search result counts, and SVG text escaping |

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
