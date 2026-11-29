# Construction prompt

> Construct a **single**, self-contained, **connected** semantic knowledge graph
> of [resource], optimized for AI reasoning, using Turtle format.
> Save it to [destination].

Replace square-bracket placeholders with the resource and output path.
The default destination is `KNOWLEDGE.ttl`.

If the destination already exists, ask whether to update it, replace it, or use
another path before writing, unless the user has already specified how to proceed.

When writing to an existing `CLAUDE.md` after authorization, preserve applicable
project guidance as Turtle comments or statements in the graph. The complete
resulting file must parse as Turtle.
