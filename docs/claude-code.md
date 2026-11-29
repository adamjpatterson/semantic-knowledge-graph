# Semantic Knowledge Graph for Claude Code

These instructions target `main`. The Claude Code package is not part of release
`v0.2.0`.

## Install the skill

Copy the complete `skills/semantic-knowledge-graph-claude/` folder into your
chosen skills directory. Install at one scope to avoid duplicate entries.

### User-level installation

For use across projects, clone this repository and copy the package into
`~/.claude/skills/`:

```bash
git clone https://github.com/adamjpatterson/semantic-knowledge-graph.git
cp -R semantic-knowledge-graph/skills/semantic-knowledge-graph-claude ~/.claude/skills/
```

### Project-level installation

From the destination project's root, copy the package into `.claude/skills/`:

```bash
mkdir -p .claude/skills
cp -R /path/to/semantic-knowledge-graph/skills/semantic-knowledge-graph-claude .claude/skills/
```

The destination folder must contain `SKILL.md`, `LICENSE`, `requirements.txt`,
`references/`, `scripts/`, and `assets/`. Claude Code detects new skills in
these directories during a session; if the skill does not appear, run
`/reload-skills` or restart Claude Code. See the
[Claude Code skills guide](https://code.claude.com/docs/en/skills).

## Use the skill

### Create the graph

The agent reads the resource, constructs and saves the Turtle graph, then runs
structural validation and reports the results. Validation checks structure, not
factual accuracy.

Invoke the installed skill, replacing square-bracket placeholders with your
values:

```text
/semantic-knowledge-graph-claude Construct a knowledge graph of [resource]. Save it to [destination].
```

#### Anatomy of the creation prompt

| Part | Example | Purpose |
| --- | --- | --- |
| Skill invocation | `/semantic-knowledge-graph-claude` | Runs the skill; Claude may also select it automatically from a request that matches its description |
| Resource | `[resource]` | Identifies a book, directory, documentation site, language, API, or collection of materials to model |
| Sources | `[sources]` | Optionally supplies reference URLs or materials with the request |
| Destination | `Save it to [destination]` | Optionally chooses the output path; defaults to `KNOWLEDGE.ttl` |

For example:

> /semantic-knowledge-graph-claude Construct a knowledge graph of the documents in materials/. Save it to KNOWLEDGE.ttl.

The skill's instructions specify a single, self-contained, connected graph,
optimized for AI reasoning, in Turtle.

The skill writes `CLAUDE.md` only when explicitly requested. When an existing
file is updated or replaced with authorization, applicable project guidance is
preserved as Turtle comments or graph statements, keeping the complete file
valid Turtle. Platform-specific considerations for that destination appear under
[Configuration and troubleshooting](#configuration-and-troubleshooting).

### Visualize the graph

In a separate task, the agent reads the saved graph and exports the requested
views. You can then open them in a compatible viewer.

Use an existing Turtle graph as the input:

```text
/semantic-knowledge-graph-claude Visualize [graph path] as [formats]. Save the views to [output directory].
```

#### Anatomy of the visualization prompt

| Part | Example | Purpose |
| --- | --- | --- |
| Skill invocation | `/semantic-knowledge-graph-claude` | Runs the skill |
| Graph path | `[graph path]` | Identifies the existing Turtle graph, such as `KNOWLEDGE.ttl` or a Turtle-formatted `CLAUDE.md` |
| Formats | `[formats]` | Chooses HTML, SVG, Mermaid, Markdown, or a combination |
| Output directory | `[output directory]` | Optionally chooses where to save the generated views; defaults to `visualizations/` |

For example:

> /semantic-knowledge-graph-claude Visualize KNOWLEDGE.ttl as HTML and SVG. Save the views to visualizations/.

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
out even when syntax is valid; see [visualization tools](../skills/semantic-knowledge-graph-claude/references/visualization-tools.md).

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

## Configuration and troubleshooting

### Claude Code

#### Choosing CLAUDE.md as the destination

Saving the graph to `CLAUDE.md` may be preferable when it should inform every
session: Claude Code loads `CLAUDE.md` files in the working directory and its
ancestors in full at launch, placing the graph early in context rather than
after a later file-reading tool call. The loaded content is part of the cached
session prefix, so keeping it stable can help prompt-cache reuse. Edits to a
root `CLAUDE.md` take effect after `/clear`, `/compact`, or a restart. See the
[Claude Code memory guide](https://code.claude.com/docs/en/memory) and
[prompt-caching guide](https://code.claude.com/docs/en/prompt-caching).

#### A graph saved to CLAUDE.md is large

Every line of a `CLAUDE.md` loaded at launch consumes context in every session.
The memory guide recommends keeping each file short; Claude Code warns at
startup and in `/status` when a file, or the combined instruction files, are
too long, and skips files larger than 4 MiB. `CLAUDE.md` files in
subdirectories load only when Claude works with files there and may be
truncated.

For a large graph, keep it in a separate Turtle file and add a short
`CLAUDE.md` instruction asking Claude to read it when needed. A plain reference
to the file does not include its contents in the prompt. An `@KNOWLEDGE.ttl`
import line would load the file at launch, but the memory guide does not
document importing non-Markdown files, and an import costs as much context as
the file itself. If you try it, confirm with `/context` that the graph loaded
and check its size.
