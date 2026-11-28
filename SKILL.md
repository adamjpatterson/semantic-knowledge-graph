---
name: semantic-knowledge-graph
description: Build source-grounded, connected semantic knowledge graphs from books, directories, documentation, or other supplied resources in Turtle, and validate or export RDF graphs to offline HTML, SVG, Mermaid, and Markdown. Use for explicit knowledge-graph construction or visualization, rather than ordinary documentation summaries.
license: MIT
compatibility: Python 3.10+ and RDFLib are required for validation and visualization.
metadata:
  author: Adam Patterson
---

# Semantic Knowledge Graph

## Create the graph

Use [the construction prompt](references/prompt-template.md), replacing
`[resource]` and `[destination]` with the user's choices. Default to
`KNOWLEDGE.ttl`; write `AGENTS.md` only when explicitly requested.

## Validate the graph

The Python helpers require Python 3.10+ and RDFLib. Replace `<skill-dir>` with
the installed skill directory and use the chosen graph path:

```bash
python -m pip install -r <skill-dir>/requirements.txt
python <skill-dir>/scripts/validate_graph.py KNOWLEDGE.ttl
```

Validation checks structure, not factual correctness. Use `--namespace` to
optionally check local definitions; see `validate_graph.py --help` for options.

## Visualize the graph

Visualization is a separate task after graph creation and validation. Read
[the visualization notes](references/visualization.md) when requested.

```bash
python <skill-dir>/scripts/export_graph.py KNOWLEDGE.ttl --output-dir visualizations
```

Use the requested output directory, defaulting to `visualizations/`. Select
requested formats with `--formats`, for example `--formats html svg`.
Link the graph or generated views and report validation results.
