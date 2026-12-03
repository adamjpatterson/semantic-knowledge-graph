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

The motivation for this skill is to explore how making relationships explicit as a
graph in context influences a large language model’s reasoning about a corpus of
knowledge. The
[working hypotheses](docs/working-hypotheses.md) document discusses questions guiding the
development of this skill.

## Choose your agent

- [Codex installation and usage](docs/codex.md)
- [Claude Code installation and usage](docs/claude-code.md)
- [OpenCode installation and usage](docs/opencode.md)

By default, the skill creates one connected graph, saved to `KNOWLEDGE.ttl`.
Add **“Use modular graphs.”** to your request to create a catalog and related graphs
in a companion `knowledge/` directory, which an agent can load as needed. The skill
also provides tools for visualizing both single and modular graphs.

All packages follow the [Agent Skills
specification](https://agentskills.io/specification) and share identical validation and
export scripts, viewer, and runtime requirements.

### What's included

Each skill package contains these components:

| Component                              | Purpose                                                           |
| -------------------------------------- | ----------------------------------------------------------------- |
| `SKILL.md`                             | Instructions for creating, updating, and visualizing a graph       |
| `references/construction-template.md`  | Prompt template for graph construction                            |
| `references/update-graph.md`           | Guidance for revising existing single or modular graphs           |
| `references/modular-graphs.md`         | Instructions for optional catalog and module construction         |
| `references/visualization-template.md` | Prompt template for a separate visualization task                 |
| `references/visualization-tools.md`    | Guidance for running the Python tools                             |
| `scripts/`                             | Python tools for reading, validating, and exporting Turtle graphs |
| `assets/viewer.html`                   | Offline interactive HTML viewer used by the exporter              |
| `requirements.txt`                     | Python runtime dependencies                                       |
| `LICENSE`                              | License for the skill package                                     |

## Working hypotheses

Our [working hypotheses](docs/working-hypotheses.md) describe the ideas guiding
this project, including emergence, provenance, context scale, and cross-model use.

## Development

This is an agent-managed project. Development tools and instructions are in [dev/](dev/).

## Credits

Developed by Adam Patterson in collaboration with OpenAI Codex. Codex contributed the
implementation, Python validation and visualization tools, documentation, and automated
tests. Adam guided the concept, scope, and editorial direction, and conducted practical
testing. Claude Code adapted the package and guide for Claude Code. OpenCode adapted
the package and guide for OpenCode.

## License

This project is licensed under the [MIT License](LICENSE).
