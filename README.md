# Semantic Knowledge Graph

Agent skills for building a **connected, source-grounded semantic knowledge graph** in
[RDF](https://www.w3.org/RDF/) serialized as [Turtle](https://www.w3.org/TR/turtle/),
with optional offline HTML, SVG, Mermaid, and Markdown views.

The agent constructs the graph from supplied resources. The graph can be read into
context manually or loaded through an agent’s instruction-file mechanism. Packaged
Python tools validate its structure and optionally export visualizations of the graph.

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

| File or directory                                                                  | Purpose                                                                                                            |
| ---------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| [skills/semantic-knowledge-graph-codex/](skills/semantic-knowledge-graph-codex/)   | Self-contained Codex package: instructions, templates, validator, exporter, viewer, and runtime requirements       |
| [skills/semantic-knowledge-graph-claude-code/](skills/semantic-knowledge-graph-claude-code/) | Self-contained Claude Code package: instructions, templates, validator, exporter, viewer, and runtime requirements |
| [skills/semantic-knowledge-graph-opencode/](skills/semantic-knowledge-graph-opencode/) | Self-contained OpenCode package: instructions, templates, validator, exporter, viewer, and runtime requirements |
| [docs/codex.md](docs/codex.md)                                                     | Installation, usage, assumptions, and Codex configuration                                                          |
| [docs/claude-code.md](docs/claude-code.md)                                                   | Installation, usage, assumptions, and Claude Code configuration                                                    |
| [docs/opencode.md](docs/opencode.md)                                               | Installation, usage, assumptions, and OpenCode configuration                                                       |
| [tests/](tests/)                                                                   | Structural, export, CLI, viewer, and package checks                                                                |

## Working hypotheses

Our [graph reasoning hypothesis and
considerations](docs/working-hypotheses/graph-reasoning.md) record the ideas guiding
prompt development. Working notes live in `docs/working-hypotheses/`; they are revisable
research notes, separate from the installed skill’s instructions.

## Development

### Software tests

The full test suite requires Python 3.10+ and Node.js 22+. From the repository root, use
your chosen Python environment and run:

```bash
python -m pip install -r requirements-dev.txt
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

Shared files (`LICENSE`, `requirements.txt`, `scripts/`, `assets/`, and the
visualization references) must stay identical across packages; the tests enforce this.
Change them in every package together.

### Releases

For each release, keep the quoted `metadata.version` in each package's `SKILL.md`
aligned with the release tag and publish only after CI passes for the release commit.

### Evaluations (under development)

Agent-output evaluations are not yet operational. Draft cases and a proposed comparison
procedure are available in [evals/](evals/README.md). No evaluation runs have been
completed.

## Credits

Developed by Adam Patterson in collaboration with OpenAI Codex. Codex contributed the
implementation, Python validation and visualization tools, documentation, and automated
tests. Adam guided the concept, scope, and editorial direction, and conducted practical
testing. Claude Code adapted the package and guide for Claude Code. OpenCode adapted
the package and guide for OpenCode.

## License

This project is licensed under the [MIT License](LICENSE).
