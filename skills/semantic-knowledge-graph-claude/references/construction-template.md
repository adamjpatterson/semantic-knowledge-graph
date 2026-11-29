# Construction prompt

> Construct a **single**, self-contained, **connected** semantic knowledge graph
> of [resource], optimized for AI reasoning, using Turtle format.
> Save it to [destination].

Replace square-bracket placeholders with the resource and output path.
The default destination is `KNOWLEDGE.ttl`.

If the destination already exists, ask whether to update it, replace it, or use
another path before writing, unless the user has already specified how to proceed.

Never save the graph to `CLAUDE.md`, and do not modify `CLAUDE.md`. Claude Code
treats `@`-prefixed words in `CLAUDE.md`, such as Turtle's `@prefix`, as file
imports. If the user asks for `CLAUDE.md`, explain this and propose a Turtle
path such as `KNOWLEDGE.ttl` instead.
