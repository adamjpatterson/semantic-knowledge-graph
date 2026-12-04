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

All packages follow the [Agent Skills
specification](https://agentskills.io/specification) and share identical validation and
export scripts, viewer, and runtime requirements.

### What's included

Each skill package contains these components:

| Component | Purpose |
| -------------------------------------- | ----------------------------------------------------------------- |
| `SKILL.md` | Instructions for creating, updating, and visualizing a graph |
| `references/construction-template.md` | Prompt template for graph construction |
| `references/update-graph.md` | Guidance for revising existing single or modular graphs |
| `references/modular-graphs.md` | Instructions for optional catalog and module construction |
| `references/visualization-template.md` | Prompt template for a separate visualization task |
| `references/visualization-tools.md` | Guidance for running the Python tools |
| `scripts/` | Python tools for reading, validating, and exporting Turtle graphs |
| `assets/viewer.html` | Offline interactive HTML viewer used by the exporter |
| `requirements.txt` | Python runtime dependencies |
| `LICENSE` | License for the skill package |

## Development

This is an agent-managed project. Development tools and instructions are in [dev/](dev/).

## License

This project is licensed under the [MIT License](LICENSE).
