# Semantic Knowledge Graph for Claude

Return to the [README](../README.md) for what the skill does and its limitations.

## Install the skill

Choose either installation scope below, or copy this repository's contents into
a folder named `semantic-knowledge-graph` in the skills directory Claude Code
supports.

### User-level installation

Install for use across projects:

```bash
git clone https://github.com/adamjpatterson/semantic-knowledge-graph.git \
  "$HOME/.claude/skills/semantic-knowledge-graph"
```

### Project-level installation

Run from your project root to install for that project; commit it to share the
skill with your team:

```bash
git clone https://github.com/adamjpatterson/semantic-knowledge-graph.git \
  .claude/skills/semantic-knowledge-graph
```

## Use the skill

### Create the graph

The agent reads the resource, constructs and saves the Turtle graph, then runs
structural validation and reports the results. Validation checks structure, not
factual accuracy.

Invoke the installed skill, replacing square-bracket placeholders with your
values:

```text
/semantic-knowledge-graph Construct a knowledge graph of [resource]. Save it to [destination].
```

For example:

> /semantic-knowledge-graph Construct a knowledge graph of the documents in materials/. Save it to KNOWLEDGE.ttl.

#### Anatomy of the creation prompt

| Part | Example | Purpose |
| --- | --- | --- |
| Skill invocation | `/semantic-knowledge-graph` | Selects the skill; Claude Code also loads it automatically when a request matches its description |
| Resource | `[resource]` | Identifies a book, directory, documentation site, language, API, or collection of materials to model |
| Sources | `[sources]` | Optionally supplies reference URLs or materials with the request |
| Destination | `Save it to [destination]` | Optionally chooses the output path; defaults to `KNOWLEDGE.ttl` |

The skill's instructions specify a single, self-contained, connected graph,
optimized for AI reasoning, in Turtle.

Platform-specific considerations for making the graph available to Claude appear
under [Configuration and troubleshooting](#configuration-and-troubleshooting).

### Visualize the graph

In a separate task, the agent reads the saved graph and exports the requested
views. You can then open them in a compatible viewer. The input is an existing
Turtle graph.

Invoke the installed skill, replacing square-bracket placeholders with your
values:

```text
/semantic-knowledge-graph Visualize [graph path] as [formats]. Save the views to [output directory].
```

For example:

> /semantic-knowledge-graph Visualize KNOWLEDGE.ttl as HTML and SVG. Save the views to visualizations/.

#### Anatomy of the visualization prompt

| Part | Example | Purpose |
| --- | --- | --- |
| Skill invocation | `/semantic-knowledge-graph` | Selects the skill; Claude Code also loads it automatically when a request matches its description |
| Graph path | `[graph path]` | Identifies the existing Turtle graph, such as `KNOWLEDGE.ttl` |
| Formats | `[formats]` | Chooses HTML, SVG, Mermaid, Markdown, or a combination |
| Output directory | `[output directory]` | Optionally chooses where to save the generated views; defaults to `visualizations/` |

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
out even when syntax is valid; see [visualization tools](../references/visualization-tools.md).

## Configuration and troubleshooting

### Keeping the graph available to Claude

Save the graph to a Turtle file such as `KNOWLEDGE.ttl`. To let Claude find it
in every session, add a plain instruction to your project's `CLAUDE.md`:

```markdown
When you need project knowledge, read `KNOWLEDGE.ttl`.
```

The backticks keep the path literal, so Claude reads the file with its Read tool
when needed. The file is not import-parsed, and it has no size limit. Nothing is
loaded at session start.

### Why not paste or import the graph?

Claude Code treats `@path` outside Markdown code spans and fenced code blocks as
an import. Turtle uses the same character for `@prefix` and `@base` directives
and for language tags such as `"text"@en`, so a graph pasted into `CLAUDE.md`
would be exposed to import parsing.

In a check with Claude Code 2.1.287, a `CLAUDE.md` beginning with
`@prefix q: <urn:example:queue:> .` was loaded normally, and no warning
appeared for the unresolved imports. When a file named `prefix` existed next to
the `CLAUDE.md`, Claude Code imported its contents into context, treating
`@prefix` as a path. Directives are therefore usually harmless but can pull in
an unrelated file whose name matches a directive such as `prefix` or `base`.
Language tags were not tested.

Pasting the graph also loads all of it every session, and Claude Code
recommends keeping instruction files under about 200 lines. Two other ways of
loading the graph at session start are not suitable for typical graphs:

- **`@KNOWLEDGE.ttl` import:** Claude Code documents that imported files can
  import other files, so the graph's own `@prefix` lines are exposed to the same
  parsing. The import also loads the whole graph every session.
- **`SessionStart` hook that prints the file:** Hook output is capped at 10,000
  characters. In a check with Claude Code 2.1.287, a 30 KB graph was reduced to
  a preview of about 2 KB, cut off partway through.
