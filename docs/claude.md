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
| Destination | `Save it to [destination]` | Optionally chooses the output path; defaults to `KNOWLEDGE.ttl`. Prefer `KNOWLEDGE.ttl` over `AGENTS.md`; see [Turtle `@` lines in instruction files](#turtle--lines-in-instruction-files) |

The skill's instructions specify a single, self-contained, connected graph,
optimized for AI reasoning, in Turtle.

The skill writes `AGENTS.md` only when explicitly requested. When an existing
file is updated or replaced with authorization, applicable project guidance is
preserved as Turtle comments or graph statements, keeping the complete file
valid Turtle. Platform-specific considerations for that destination appear under
[Configuration and troubleshooting](#configuration-and-troubleshooting).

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
| Graph path | `[graph path]` | Identifies the existing Turtle graph, such as `KNOWLEDGE.ttl`. Do not specify a Turtle-formatted `AGENTS.md`; see [Turtle `@` lines in instruction files](#turtle--lines-in-instruction-files) |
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

### Choosing AGENTS.md as the destination

Claude Code (v2.1.277 or later) loads applicable `AGENTS.md` files at session
start, which would place a graph saved there in context from the beginning
rather than after a later file-reading tool call. This is the same file Codex
reads, so one graph could serve both agents. See the
[Claude Code memory guide](https://code.claude.com/docs/en/memory#agents-md).

For Claude, this guide nevertheless recommends `KNOWLEDGE.ttl`. A graph in
`AGENTS.md` must remain valid Turtle, and its `@prefix` lines are parsed as
imports by Claude Code; see
[Turtle `@` lines in instruction files](#turtle--lines-in-instruction-files).
The sections below apply if you save the graph to `AGENTS.md` anyway.

### A graph saved to AGENTS.md is not loaded or is too large

By default, Claude reads `AGENTS.md` only when there is no `CLAUDE.md`,
`.claude/CLAUDE.md`, or `CLAUDE.local.md` in the working directory or any
directory above it. If one exists, Claude reads those files instead and ignores
`AGENTS.md`. To fix this, either:

- type `/config` and set **Project instructions** to `claude-md-and-agents-md`; or
- put an `@AGENTS.md` import at the top of the `CLAUDE.md`. A sentence asking
  Claude to read the file is not an import.

Some sessions cannot read `AGENTS.md` directly, such as older Claude Code
versions or a disabled built-in plugin; use the `@AGENTS.md` import there.

Claude Code recommends keeping each instruction file under 200 lines, warns at
startup about longer ones, and skips files over 4 MiB. Because a graph is
loaded into context every session, a large graph in `AGENTS.md` is costly even
below those limits. Alternatively, keep the graph in a separate Turtle file and
tell Claude in `AGENTS.md` to read it when needed. Do not use an `@KNOWLEDGE.ttl`
import for this: imported files load with the file that imports them, so an
import does not reduce context cost.
See the [Claude Code memory guide](https://code.claude.com/docs/en/memory#my-claude-md-is-too-large).

### Turtle `@` lines in instruction files

Claude Code treats `@path` outside Markdown code spans and fenced code blocks as
an import. Turtle uses the same character for `@prefix` and `@base` directives
and for language tags such as `"text"@en`. A graph saved directly to `AGENTS.md`
or `CLAUDE.md` cannot be fenced without ceasing to be valid Turtle, so those
lines are exposed to import parsing.

In a check with Claude Code 2.1.287, an `AGENTS.md` beginning with
`@prefix q: <urn:example:queue:> .` was loaded normally, and no warning
appeared for the unresolved imports. When a file named `prefix` existed next to
the `AGENTS.md`, Claude Code imported its contents into context, treating
`@prefix` as a path. Directives are therefore usually harmless but can pull in
an unrelated file whose name matches a directive such as `prefix` or `base`.
Language tags were not tested.

To keep the graph in `KNOWLEDGE.ttl` and still give Claude the file's text
unparsed, choose one of these.

#### Read it on demand

Link the file from `AGENTS.md` or `CLAUDE.md` with a plain instruction:

```markdown
When you need project knowledge, read `KNOWLEDGE.ttl`.
```

The backticks keep the path literal, so Claude reads the file with its Read tool
when needed. Nothing is loaded at session start, and the file has no size limit.

#### Load it at session start with a hook

A `SessionStart` hook adds its output to Claude's context at the start of the
session, as plain text with no import parsing. Add this to `.claude/settings.json`
(shareable with your project) or `~/.claude/settings.json`:

```json
{
  "hooks": {
    "SessionStart": [
      {
        "hooks": [
          { "type": "command", "command": "cat \"$CLAUDE_PROJECT_DIR/KNOWLEDGE.ttl\"" }
        ]
      }
    ]
  }
}
```

In a check with Claude Code 2.1.287, a 2.4 KB graph arrived complete, and a file
named `prefix` next to it was not imported. Hook output is capped at 10,000
characters. A 30 KB test graph was saved to a file instead, and Claude received
only a preview of about 2 KB, cut off partway through, with a note giving the
saved file's path. Use the hook only for graphs under that limit, and use the
on-demand instruction for larger ones. See the
[Claude Code hooks documentation](https://code.claude.com/docs/en/hooks).

#### Import it with `@KNOWLEDGE.ttl`

An `@KNOWLEDGE.ttl` import is a valid way to load the file at session start. It
adds the whole graph to context every session, like saving the graph to
`AGENTS.md`, and Claude Code recommends keeping instruction files under about
200 lines. Imported files can import other files, so the graph's `@prefix`
lines may be parsed as imports as well; this was not tested.
