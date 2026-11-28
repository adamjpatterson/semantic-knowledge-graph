---
name: semantic-knowledge-graph
description: Build source-grounded, connected semantic knowledge graphs from books, directories, documentation, or other supplied resources in Turtle, and validate or export RDF graphs to offline HTML, SVG, Mermaid, and Markdown. Use for explicit knowledge-graph construction or visualization, rather than ordinary documentation summaries.
license: MIT
compatibility: Python 3.10+ and RDFLib are required for validation and visualization.
metadata:
  author: Adam Patterson
---

# Semantic Knowledge Graph

Turn documented concepts into one self-contained RDF graph that supports lookup,
reasoning, and human exploration. Use the user's chosen domain, sources, scope,
and destination. Default to `KNOWLEDGE.ttl` in the task output directory;
write `AGENTS.md` only if explicitly requested.

Treat graph construction or updating and visualization as separate tasks. Finish
and validate the graph before undertaking a separately requested visualization
task.

## Construct or update a graph

Read [references/prompt-template.md](references/prompt-template.md) for the
parameterized construction prompt and [references/graph-contract.md](references/graph-contract.md)
for the representation and evidence contract. Adapt the prompt to the task; it
is guidance for an agent, not a Python graph generator.

Use supplied documentation or available authoritative sources. For live URLs,
verify the relevant pages using available browsing/fetch tools. Inventory the
intended scope before claiming coverage. Avoid navigation chrome, previous/next
links, and unrelated cross-links as semantic evidence. Where collection is
incomplete, record the actual coverage and remaining unknowns.

Build explicit relationships beyond catalog membership: argument types and order,
constraints scoped to contexts, dependencies, equivalences with stated scope,
and conditional rules with provenance. Preserve unresolved source contradictions
instead of choosing a plausible interpretation silently. Do not infer that an
argument accepts every member of a constant family when individual restrictions
exist. Name collisions require distinct identifiers.

Use one connected RDF graph with meaningful domain relationships. A membership
hub alone does not make a useful semantic graph. Keep the vocabulary in the same
file; external source links are evidence, not imports. Distinguish missing facts
from false facts, and authored interpretations from documented behavior. Describe
natural-language rules as guidance unless executable semantics are implemented.

When updating an existing graph, preserve stable entity IRIs and unaffected
facts. Reconcile evidence and update snapshot/coverage metadata. Regenerate views
only in a separate visualization task. Follow repository instructions and
excluded-directory rules.

## Validate

The helpers require Python 3.10+ and RDFLib:

```bash
python -m pip install -r <skill-dir>/requirements.txt
python <skill-dir>/scripts/validate_graph.py KNOWLEDGE.ttl --namespace urn:my-domain:
```

Choose `--namespace` to match the graph's local vocabulary, not its sources.
For arbitrary external RDF, omit it. This checks Turtle parsing, a nonempty
single graph, resource connectivity, and (when requested) local-term definitions.
It does **not** establish factual completeness, compile examples, execute rules,
or validate OWL consistency. Inspect the evidence and domain semantics separately.
Report verification limits honestly.

## Visualize

Read [references/visualization.md](references/visualization.md) when exporting.
Use the requested output directory, defaulting to `visualizations/`.
Use the bundled helper; it derives counts, labels, namespace-independent roles,
and stable node identities from the input graph:

```bash
python <skill-dir>/scripts/export_graph.py KNOWLEDGE.ttl --output-dir visualizations --stem knowledge-graph
```

This writes one HTML viewer, SVG, Mermaid `.mmd`, fenced Mermaid `.md`, and
Mermaid host configuration JSON. Use `--formats html svg` (or another subset)
when only specific views are requested. The source graph remains authoritative;
filters and clipped display labels do not remove RDF facts from exported data.

For large graphs, prefer offline HTML search and neighborhoods. Mermaid syntax
can be valid while layout is impractical. Verify available interactions in a
browser when feasible; otherwise report static verification only. Do not claim
an HTML viewer is a Mermaid render: it visualizes the same RDF directly.

## Deliver

For construction tasks, link the graph; for visualization tasks, link the generated
views. Summarize scope, validation, unresolved
contradictions, and material gaps. Do not publish, upload, or send artifacts
externally unless the user authorizes that action.
