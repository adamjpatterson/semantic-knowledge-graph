---
name: semantic-knowledge-graph-claude
description: Build source-grounded, connected semantic knowledge graphs from books, directories, documentation, or other supplied resources in Turtle, and validate or export RDF graphs to offline HTML, SVG, Mermaid, and Markdown. Use for explicit knowledge-graph construction or visualization, rather than ordinary documentation summaries.
license: MIT
compatibility: Designed for Claude Code. Python 3.10+ and RDFLib are required for validation and visualization.
metadata:
  author: Adam Patterson
  version: "0.2.0"
---

# Semantic Knowledge Graph

## Create the graph

Use [the construction prompt](references/construction-template.md), replacing
`[resource]` and `[destination]` with the user's choices. Default to
`KNOWLEDGE.ttl`. Do not save the graph itself to `CLAUDE.md`. When explicitly
requested, add a plain instruction there to read the separate graph file.

After creating a graph, tell the user that later sessions do not load it
automatically: they can ask Claude to read it, or add an instruction to
`CLAUDE.md` to read it when relevant.

## Validate the graph

Run structural validation after construction to check Turtle syntax and resource
connectivity, and address any reported errors before delivery.

Use an available Python 3.10+ environment, respecting the user’s chosen
environment. Install RDFLib from `${CLAUDE_SKILL_DIR}/requirements.txt` only if
missing. Use the chosen graph path:

```bash
python "${CLAUDE_SKILL_DIR}/scripts/validate_graph.py" KNOWLEDGE.ttl
```

Validation checks structure, not factual correctness. Use `--namespace` to
optionally check local definitions; see `validate_graph.py --help` for options.

## Visualize the graph

Visualization is a separate task after graph creation and validation. Use
[the visualization prompt](references/visualization-template.md) with the user's
graph path, formats, and output directory. Follow
[the tool documentation](references/visualization-tools.md) to generate the
views, where `<skill-dir>` is `${CLAUDE_SKILL_DIR}`.

Link the graph or generated views and report validation results.
