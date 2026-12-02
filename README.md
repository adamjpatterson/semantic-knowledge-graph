# Semantic Knowledge Graph

Agent skills for building a **connected, emergent semantic knowledge graph** in
[RDF](https://www.w3.org/RDF/) serialized as [Turtle](https://www.w3.org/TR/turtle/),
with optional offline HTML, SVG, Mermaid, and Markdown views.

## Introduction

This skill guides an agent in constructing an RDF graph whose vocabulary and
organization emerge from specified resources. The graph makes concepts and
relationships explicit and links to supporting files or URLs instead of embedding
their full contents. It can be read into context manually or loaded through an
agent’s instruction-file mechanism. Packaged Python tools validate its structure and
optionally export visualizations of the graph.

This skill explores whether making relationships explicit as a graph in context helps a
large language model reason about a corpus of knowledge. _Does the structure itself
improve reasoning?_ That is the hypothesis explored here.

## Choose your agent

- [Codex installation and usage](docs/codex.md)
- [Claude Code installation and usage](docs/claude-code.md)
- [OpenCode installation and usage](docs/opencode.md)

Each agent skill implementation is in its own folder under `skills/`, with its client
guide under `docs/`. All packages follow the [Agent Skills
specification](https://agentskills.io/specification) and share identical validation and
export scripts, viewer, and runtime requirements.

### What's included

Each skill package contains these components:

| Component                              | Purpose                                                           |
| -------------------------------------- | ----------------------------------------------------------------- |
| `SKILL.md`                             | Instructions for creating and visualizing a knowledge graph       |
| `references/construction-template.md`  | Prompt template for graph construction                            |
| `references/visualization-template.md` | Prompt template for a separate visualization task                 |
| `references/visualization-tools.md`    | Guidance for running the Python tools                             |
| `scripts/`                             | Python tools for reading, validating, and exporting Turtle graphs |
| `assets/viewer.html`                   | Offline interactive HTML viewer used by the exporter              |
| `requirements.txt`                     | Python runtime dependencies                                       |
| `LICENSE`                              | License for the skill package                                     |

## Working hypotheses

Our [working hypotheses](docs/working-hypotheses.md) describe the ideas guiding
this project, including emergence, provenance, context scale, and cross-model use.
These revisable notes are separate from the installed skill's instructions.

## Development

### Software tests

The full test suite requires Python 3.10+ and Node.js 22+. From the repository root, use
your chosen Python environment and run:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
node --test tests/test_viewer.cjs
```

Both test commands must pass. CI runs them on Linux and macOS with Python 3.10 and 3.14,
plus Python 3.13 on Linux. See [tests/README.md](tests/README.md) for coverage and
verification limits. No browser is required for these checks.

### Runtime dependencies

Only RDFLib is a runtime dependency (`rdflib>=7.1,<8`). The generated HTML viewer works
offline. Scripts read explicitly supplied local Turtle files and do not dereference
source URLs or imports. Use trusted graph inputs and normal resource limits for very
large files.

### Maintaining all packages

Edit common Python scripts, viewer, runtime requirements, and visualization references
in `shared/`. The root `LICENSE` is the source for package licenses. Synchronize the
installable copies with:

```bash
python scripts/sync_packages.py
python scripts/sync_packages.py --check
```

`--check` reports stale, missing, or obsolete copies without changing files.
The `scripts/` and `assets/` directories in each package are fully managed: new
shared files are copied automatically, and obsolete package files are removed when
synchronizing. Only the named visualization references, requirements, and license
are managed outside those directories. The script uses
only the Python standard library and can run from any working directory.
Commit the shared sources and package copies together; installing a skill does not
require running the script. Platform-specific instructions and construction templates are maintained
separately in each package.

### Milestone tags

Use commits for iteration and tags for milestones. When tagging a version, align the
quoted `metadata.version` in each package's `SKILL.md` with the tag and confirm CI
passes for that commit. Installations follow `main`, which can include changes since
the last tag. GitHub releases and ZIP assets are not part of the current workflow.

### Practical exploration

Exploration will proceed through demanding applications that require reasoning across
many interacting concepts and constraints. The [working hypotheses](docs/working-hypotheses.md)
record the open questions. Software tests check the tools' behavior separately.

## Credits

Developed by Adam Patterson in collaboration with OpenAI Codex. Codex contributed the
implementation, Python validation and visualization tools, documentation, and automated
tests. Adam guided the concept, scope, and editorial direction, and conducted practical
testing. Claude Code adapted the package and guide for Claude Code. OpenCode adapted
the package and guide for OpenCode.

## License

This project is licensed under the [MIT License](LICENSE).
