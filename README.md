# Semantic Knowledge Graph

Agent skills for building **one connected, source-grounded semantic knowledge
graph** in [RDF](https://www.w3.org/RDF/) serialized as [Turtle](https://www.w3.org/TR/turtle/), with optional offline HTML, SVG, Mermaid, and Markdown views.

The agent constructs the graph from supplied resources. Python tools validate
its structure and export visualizations.

Making relationships explicit as a graph in context may help a large language model reason about a corpus of knowledge. That is the hypothesis explored here.

## Choose your agent

- [Codex installation and usage](docs/codex.md)
- [Claude Code installation and usage](docs/claude.md)

Each agent implementation is in its own folder under `skills/`, with its client
guide under `docs/`. Both packages follow the
[Agent Skills specification](https://agentskills.io/specification) and share
identical validation and export scripts, viewer, and runtime requirements.

## What's included

| File or directory                                                                  | Purpose                                                                                                            |
| ---------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| [skills/semantic-knowledge-graph-codex/](skills/semantic-knowledge-graph-codex/)   | Self-contained Codex package: instructions, templates, validator, exporter, viewer, and runtime requirements       |
| [skills/semantic-knowledge-graph-claude/](skills/semantic-knowledge-graph-claude/) | Self-contained Claude Code package: instructions, templates, validator, exporter, viewer, and runtime requirements |
| [docs/codex.md](docs/codex.md)                                                     | Installation, usage, assumptions, and Codex configuration                                                          |
| [docs/claude.md](docs/claude.md)                                                   | Installation, usage, assumptions, and Claude Code configuration                                                    |
| [tests/](tests/)                                                                   | Structural, export, CLI, viewer, and package checks                                                                |

## Working hypotheses

Our [graph reasoning hypothesis and considerations](docs/design/graph-reasoning.md)
record the ideas guiding prompt development. Working notes live in `docs/design/`;
they are revisable research notes, separate from the installed skill’s instructions.

## Development

The full test suite requires Python 3.10+ and Node.js 22+. From the repository
root, use your chosen Python environment and run:

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
node --test tests/test_viewer.cjs
```

Both test commands must pass. CI runs them on Linux and macOS with Python 3.10
and 3.14, plus Python 3.13 on Linux. See [tests/README.md](tests/README.md) for
coverage and verification limits. No browser is required for these checks.

Agent-output evaluations are separate from the software tests. See
[evals/](evals/README.md) for the initial construction cases and comparison
procedure.

Only RDFLib is a runtime dependency (`rdflib>=7.1,<8`). The generated HTML viewer works offline. Scripts read explicitly supplied local Turtle files and do
not dereference source URLs or imports. Use trusted graph inputs and normal
resource limits for very large files.

Shared files (`LICENSE`, `requirements.txt`, `scripts/`, `assets/`, and the
visualization references) must stay identical across packages; the tests
enforce this. Change them in both packages together.

For each release, keep the quoted `metadata.version` in each package's
`SKILL.md` aligned with the release tag and publish only after CI passes for
the release commit.

## Credits

Developed by Adam Patterson in collaboration with OpenAI Codex. Codex contributed
the implementation, Python validation and visualization tools, documentation,
and automated tests. Adam guided the concept, scope, and editorial direction,
and conducted practical testing. Claude Code adapted the package and guide for
Claude Code.

## License

This project is licensed under the [MIT License](LICENSE).
