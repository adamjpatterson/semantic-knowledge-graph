# Parameterized construction prompt

Square brackets mark placeholders for the agent to interpret using the user's
task; no template engine or automatic substitution is required. Use the same
placeholder names as the README examples.

| Placeholder | Meaning |
| --- | --- |
| `[resource]` | The book, directory, documentation, language, API, or other materials to model |
| `[sources]` | Optional reference URLs or supplied source materials |
| `[coverage]` | Optional scope and exclusions |
| `[destination]` | Output path; defaults to `KNOWLEDGE.ttl` in the task output directory |
| `[namespace]` | Stable absolute namespace for local terms, such as `urn:subject:`; choose one if unspecified |

Omit unspecified optional fields and resolve the destination and namespace before
using the prompt.

> Construct a **single, self-contained, connected semantic knowledge graph** of
> **[resource]**, optimized for AI reasoning, using **Turtle**.
>
> Sources: [sources].
> Coverage: [coverage].
> Save it to [destination].
> Local namespace: [namespace].
>
> Model the resource's entities and meaningful relationships, including types,
> operations, constraints, dependencies, and conditional rules where supported.
> Apply the representation, evidence, and reasoning requirements in the graph
> contract read alongside this template.
>
> Preserve existing repository guidance if the user explicitly chooses an
> instruction file as the destination. Produce raw Turtle without Markdown
> fences or named-graph partitions.
>
> Validate parsing, resource connectivity, and local definitions. Review evidence
> and domain semantics separately from structural validation. Report limitations
> and link the graph.

For an existing graph, replace “Construct” with “Update” and identify the new
source material or correction. Follow the update instructions in `SKILL.md`.
