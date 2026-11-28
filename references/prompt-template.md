# Parameterized construction prompt

Replace the braces using the user's task. Optional fields may be omitted.

> Construct a **single, self-contained, connected semantic knowledge graph** of
> **{subject}**, optimized for AI reasoning, using **Turtle**.
>
> Sources: {authoritative_reference_urls_or_supplied_materials}.
> Coverage: {scope_and_exclusions}.
> Output: {output_path, default knowledge-graph.ttl}.
> Local namespace: {stable_absolute_namespace, e.g. urn:subject:}.
> Optional views: {html, svg, mermaid, markdown; or none}.
>
> Model the subject's entities, categories, types, operations, ordered arguments,
> defaults, constants, execution contexts, dependencies, constraints, conditional
> rules, and pitfalls where supported. Connect them through meaningful semantic
> relationships, not only shared membership. Include the vocabulary definitions
> in the same graph and use stable, unambiguous entity identifiers.
>
> Ground documented assertions in specific source material. Record the actual
> retrieval or source dates and the scope inspected. Distinguish documented
> behavior, authored inference, and unresolved contradictions. Preserve exact
> API spellings and formal signatures where available; avoid guessing types,
> defaults, availability, or accepted argument values. Keep illustrative code
> separate from confirmed runtime behavior and state how it was verified.
>
> Use an open-world interpretation: missing information is unknown, not false.
> Give rules explicit preconditions, consequences, participating entities, and
> provenance. State whether rules are executable or natural-language guidance.
> Describe the graph's coverage honestly; do not claim an exhaustive API from
> an incomplete crawl. Do not turn navigation links into semantic dependencies.
>
> Produce raw Turtle without Markdown fences or named-graph partitions. Source
> URLs may remain external provenance links; no external imports are needed to
> interpret the graph's local vocabulary. Preserve existing repository guidance
> if the user explicitly chooses an instruction file as the output destination.
>
> Validate parsing, resource connectivity, and local definitions. Review evidence
> and domain semantics separately from structural validation. Generate requested
> views with the bundled Python exporter, preserving every original triple in
> the complete representations. Report limitations and link the outputs.

For an existing graph, replace “Construct” with “Update,” identify the new source
material or correction, and preserve stable IRIs and unrelated facts.
