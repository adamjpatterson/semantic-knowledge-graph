# Semantic Knowledge Graph

A reusable agent skill for building **one connected, source-grounded semantic
knowledge graph** in Turtle, with offline HTML, SVG, Mermaid, and Markdown views.

Give the agent a language, API, or documented domain and its sources. The skill
provides a parameterized construction prompt, evidence and modeling guidance,
a structural validator, and Python visualization tools. Graph construction is
performed by the agent; the Python scripts validate and export existing RDF.

## Install the skill

Clone this repository into your personal skills directory (or copy its contents
into a directory named `semantic-knowledge-graph` there):

```bash
git clone https://github.com/adamjpatterson/semantic-knowledge-graph.git \
  "$HOME/.agents/skills/semantic-knowledge-graph"
```

Codex discovers personal skills in `$HOME/.agents/skills`. Other agents may use
a different discovery directory; place the skill folder in the location your
agent supports.

## Use the skill

Invoke the installed skill:

> Use $semantic-knowledge-graph to construct a single, self-contained, connected
> semantic knowledge graph of [language or API], optimized for AI reasoning,
> using Turtle format. Save it to `results/api.ttl`.

### Anatomy of the prompt

| Part | Example | Purpose |
| --- | --- | --- |
| Skill instruction | `Use $semantic-knowledge-graph` | Selects the skill |
| Subject | `[language or API]` | Identifies what to model; replace the placeholder with your subject |
| Graph requirements | `single, self-contained, connected semantic knowledge graph` | Specifies one graph with its vocabulary included and its entities connected |
| Intended use | `optimized for AI reasoning` | States how the graph will be used |
| Format | `using Turtle format` | Specifies the RDF serialization |
| Destination | `Save it to results/api.ttl` | Chooses where to save the graph |

You can include a reference URL or supply documentation with the request.
To request visualizations, add: “Also generate an offline HTML explorer and SVG.”

If you omit the destination, the default is `knowledge-graph.ttl`. The skill does
not replace `AGENTS.md` unless you explicitly choose that destination.

Saving the graph to `AGENTS.md` may be preferable when it should inform every
session: Codex loads applicable `AGENTS.md` instructions at startup, placing the
graph early in context rather than after a later file-reading tool call. Keeping
that content stable can improve opportunities for prompt-prefix cache reuse.
Caching is based on matching eligible input prefixes, not filenames, so this
placement does not guarantee a cache hit; other included content can also be
cached. See the [Codex instruction guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
and [prompt-caching guide](https://developers.openai.com/api/docs/guides/prompt-caching).
Large graphs may require increasing the instruction-loading limit described in
[Configuration and troubleshooting](#configuration-and-troubleshooting).

## Try the tools

The optional Python helpers require Python 3.10+ and RDFLib. From the installed
skill directory, install their single direct dependency in your chosen Python
environment:

```bash
cd "$HOME/.agents/skills/semantic-knowledge-graph"
python -m pip install -r requirements.txt
```

Then use the bundled fictional Queue API example:

```bash
python scripts/validate_graph.py tests/fixtures/queue.ttl --namespace urn:example:queue:
python scripts/export_graph.py tests/fixtures/queue.ttl \
  --output-dir results --stem queue --title "Example Queue API"
```

Open `results/queue.html` in a browser. Everything is embedded: no server,
network access, JavaScript package installation, or CDN is needed. Search for
`enqueue`, click a node to inspect its neighbors and all RDF facts, drag to pan,
and scroll to zoom. The **Complete graph** view includes every subject/object
node and one directed edge per triple. Export the current view as SVG.

The exporter also writes a complete static `.svg`, Mermaid `.mmd`, a fenced
Mermaid `.md`, and `.mermaid-config.json`. Limit output with `--formats html svg`
or another subset. The HTML visualizes the RDF directly; it is independent of
Mermaid and uses deterministic grouping rather than a Mermaid layout.

Large graphs may be too dense for a useful static image. Use search and local
neighborhoods in HTML. Mermaid has host size limits and can be expensive to lay
out even when syntax is valid; see [visualization notes](references/visualization.md).

## Configuration and troubleshooting

### A graph saved to AGENTS.md is not fully loaded

Codex's `project_doc_max_bytes` setting limits the combined instruction content
loaded from applicable instruction files; the default is 32 KiB. A large graph
saved to `AGENTS.md` can exceed that limit. This is an instruction-loading limit,
not a Turtle file-size or prompt-cache limit.

To increase it, set `project_doc_max_bytes` at the top level of your Codex
`config.toml` (normally `~/.codex/config.toml`). For example, 128 KiB:

```toml
project_doc_max_bytes = 131072
```

Choose a value that accommodates the graph and other applicable instructions.
Alternatively, keep the graph in a separate Turtle file and use a short
`AGENTS.md` instruction asking the agent to read it when needed. A reference to
the file does not automatically include its contents in the prompt.
See the [Codex AGENTS.md guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md#how-codex-discovers-guidance).

## What's included

- [SKILL.md](SKILL.md): agent workflow and resource routing.
- [Parameterized prompt](references/prompt-template.md): domain, sources, scope,
  namespace, destination, and optional output views.
- [Graph contract](references/graph-contract.md): identity, evidence, conditional
  reasoning, open-world interpretation, and validation boundaries.
- `scripts/validate_graph.py`: local Turtle parsing, resource connectivity, and
  optional local-definition checks.
- `scripts/export_graph.py` and `assets/viewer.html`: complete graph exports and
  offline exploration, independent of any specific documentation domain.
- `tests/`: structural and export behavior checks, including adversarial labels
  and anonymous RDF resources.

The validator does not certify factual correctness, source coverage, domain
semantics, executable rules, or example-code execution. Source contradictions
and unverified examples must remain explicit in the graph.

## Development

```bash
python -m unittest discover -s tests -v
```

Only RDFLib is a runtime dependency (`rdflib>=7.1,<8`). No package is installed by
opening the HTML. Scripts read explicitly supplied local Turtle files and do
not dereference source URLs or imports. Use trusted graph inputs and normal
resource limits for very large files. See [LICENSE](LICENSE) for the MIT license.
