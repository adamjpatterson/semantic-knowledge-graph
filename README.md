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
  "${CODEX_HOME:-$HOME/.codex}/skills/semantic-knowledge-graph"
cd "${CODEX_HOME:-$HOME/.codex}/skills/semantic-knowledge-graph"
```

Other agents that support `SKILL.md` can use the same skill folder. Python 3.10+
is required for the optional helpers. Install their single direct dependency in
your chosen Python environment:

```bash
python -m pip install -r requirements.txt
```

Invoke the installed skill:

> Use $semantic-knowledge-graph to construct a connected Turtle knowledge graph
> of this API from its official reference. Save it to `results/api.ttl` and
> generate an offline HTML explorer and SVG.

The default graph destination is `knowledge-graph.ttl`. The skill does not
replace `AGENTS.md` unless you explicitly choose that destination.

## Try the tools

From this repository, use the bundled fictional Queue API example:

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

The initial workflow grew out of a thinkScript knowledge-graph project. This
repository contains the generalized skill and an authored fictional example;
it does not redistribute a scraped vendor manual or a prebuilt API catalog.

## Development

```bash
python -m unittest discover -s tests -v
```

Only RDFLib is a runtime dependency (`rdflib>=7.1,<8`). No package is installed by
opening the HTML. Scripts read explicitly supplied local Turtle files and do
not dereference source URLs or imports. Use trusted graph inputs and normal
resource limits for very large files. See [LICENSE](LICENSE) for the MIT license.
