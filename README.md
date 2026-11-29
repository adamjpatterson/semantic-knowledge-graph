# Semantic Knowledge Graph

A reusable agent skill for building **one connected, source-grounded semantic
knowledge graph** in Turtle, with offline HTML, SVG, Mermaid, and Markdown views.

Give the agent a resource and its sources. The skill
provides a parameterized construction prompt, a structural validator, and
Python visualization tools. Graph construction is
performed by the agent; the Python scripts validate existing RDF and export it to HTML, SVG, Mermaid,
and Markdown.

## Use the skill

Install the skill and see the exact prompts for your agent in its guide:

- [Codex installation and usage](docs/codex.md)
- [Claude installation and usage](docs/claude.md)

Other agents that support the Agent Skills format can use the same skill; copy
this repository's contents into a folder named `semantic-knowledge-graph` in the
skills directory your agent supports.

### Create the graph

The agent reads the resource, constructs and saves the Turtle graph, then runs
structural validation and reports the results. Validation checks structure, not
factual accuracy.

#### Anatomy of the creation prompt

| Part | Example | Purpose |
| --- | --- | --- |
| Skill invocation | Agent-specific; see your [agent's guide](#use-the-skill) | Selects the skill |
| Resource | `[resource]` | Identifies a book, directory, documentation site, language, API, or collection of materials to model |
| Sources | `[sources]` | Optionally supplies reference URLs or materials with the request |
| Destination | `Save it to [destination]` | Optionally chooses the output path; defaults to `KNOWLEDGE.ttl` |

The skill's instructions specify a single, self-contained, connected graph,
optimized for AI reasoning, in Turtle.

The skill writes `AGENTS.md` only when explicitly requested. When an existing
file is updated or replaced with authorization, applicable project guidance is
preserved as Turtle comments or graph statements, keeping the complete file
valid Turtle. Platform-specific considerations for that destination appear in
the [Codex](docs/codex.md#configuration-and-troubleshooting) and
[Claude](docs/claude.md#configuration-and-troubleshooting) guides.

### Visualize the graph

In a separate task, the agent reads the saved graph and exports the requested
views. You can then open them in a compatible viewer. The input is an existing
Turtle graph.

#### Anatomy of the visualization prompt

| Part | Example | Purpose |
| --- | --- | --- |
| Skill invocation | Agent-specific; see your [agent's guide](#use-the-skill) | Selects the skill |
| Graph path | `[graph path]` | Identifies the existing Turtle graph, such as `KNOWLEDGE.ttl` or a Turtle-formatted `AGENTS.md` |
| Formats | `[formats]` | Chooses HTML, SVG, Mermaid, Markdown, or a combination |
| Output directory | `[output directory]` | Optionally chooses where to save the generated views; defaults to `visualizations/` |

Generating the files does not require a browser. If one is available, open the
HTML to explore the graph offline. Alternatively, use an SVG-capable viewer for
the static diagram or a Mermaid-capable viewer for the Mermaid exports.

The HTML viewer embeds everything it needs: no server, network access,
JavaScript package installation, or CDN is needed. Search for an entity, click
a node to inspect its neighbors and RDF facts, drag to pan, and scroll to zoom.
The **Complete graph** view includes every subject/object node and one directed
edge per triple. Export the current view as SVG.

Output filenames follow the input graph name. Existing outputs require an
explicit replacement request or a different output directory or filename stem.

Available exports include a complete static SVG, Mermaid `.mmd`, fenced Mermaid
`.md`, and Mermaid host configuration `.mermaid-config.json`, alongside HTML.
The HTML visualizes the RDF directly and is independent of Mermaid.

Large graphs may be too dense for a useful static image. Use search and local
neighborhoods in HTML. Mermaid has host size limits and can be expensive to lay
out even when syntax is valid; see [visualization tools](references/visualization-tools.md).

## Assumptions and limitations

- **Resource access:** The agent needs access to the resource or supplied materials.
- **Scope:** The request should identify the resource and intended scope clearly
  enough for the agent to determine what to model.
- **Destination:** If none is specified, the skill uses `KNOWLEDGE.ttl`. If the
  destination already exists, the agent asks whether to update it, replace it,
  or use another path, unless the user has already specified how to proceed.
- **Visualization input:** The supplied graph must be Turtle, regardless of its
  filename.
- **Helper requirements:** Validation and visualization require Python 3.10+
  and RDFLib in an available Python environment.
- **Validation limits:** Structural checks do not establish factual correctness
  or completeness.
- **Visualization limits:** Large graphs can be difficult to read in static
  views or impractical to render with Mermaid.
- **AI reasoning:** “Optimized for AI reasoning” is an intended outcome, not a
  measured guarantee. What makes a graph effective for that purpose remains
  to be tested through actual use before prescribing a particular structure.

## What's included

| File or directory | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Agent workflow and resource routing |
| [docs/codex.md](docs/codex.md) | Codex installation, prompts, and troubleshooting |
| [docs/claude.md](docs/claude.md) | Claude installation, prompts, and troubleshooting |
| [agents/openai.yaml](agents/openai.yaml) | Codex interface metadata |
| [references/construction-template.md](references/construction-template.md) | Resource and destination |
| [references/visualization-template.md](references/visualization-template.md) | Graph path, formats, and output directory |
| [references/visualization-tools.md](references/visualization-tools.md) | Exporter usage and limitations |
| [scripts/validate_graph.py](scripts/validate_graph.py) | Turtle parsing, resource connectivity, and optional local-definition checks |
| [scripts/export_graph.py](scripts/export_graph.py) | Complete graph exports |
| [assets/viewer.html](assets/viewer.html) | Offline graph exploration |
| [tests/](tests/) | Structural and export behavior checks |

The validator does not certify factual correctness, source coverage, domain
semantics, executable rules, or example-code execution.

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

Only RDFLib is a runtime dependency (`rdflib>=7.1,<8`). No package is installed by
opening the HTML. Scripts read explicitly supplied local Turtle files and do
not dereference source URLs or imports. Use trusted graph inputs and normal
resource limits for very large files.

For each release, keep the quoted `metadata.version` in `SKILL.md` aligned with
the release tag and publish only after CI passes for the release commit.

## Credits

Developed by Adam Patterson in collaboration with OpenAI Codex and Anthropic
Claude. Codex contributed the implementation, Python validation and
visualization tools, documentation, and automated tests. Claude contributed the
Claude-specific installation, invocation, and `AGENTS.md` troubleshooting
documentation. Adam guided the concept, scope, and editorial direction, and
conducted practical testing.

## License

This project is licensed under the [MIT License](LICENSE).
