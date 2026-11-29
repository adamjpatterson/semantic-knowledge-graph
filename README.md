# Semantic Knowledge Graph

A reusable agent skill for building **one connected, source-grounded semantic
knowledge graph** in Turtle, with offline HTML, SVG, Mermaid, and Markdown views.

Give the agent a resource and its sources. The skill
provides a parameterized construction prompt, a structural validator, and
Python visualization tools. Graph construction is
performed by the agent; the Python scripts validate existing RDF and export it to HTML, SVG, Mermaid,
and Markdown.

## Install the skill

Agents discover skills in different directories. Choose your agent, then
either installation scope, or copy this repository's contents into a folder
named `semantic-knowledge-graph` in the skills directory your agent supports.

### Codex

#### User-level installation

Install for use across projects:

```bash
git clone https://github.com/adamjpatterson/semantic-knowledge-graph.git \
  "$HOME/.agents/skills/semantic-knowledge-graph"
```

#### Project-level installation

Run from your project root to install for that project:

```bash
git clone https://github.com/adamjpatterson/semantic-knowledge-graph.git \
  .agents/skills/semantic-knowledge-graph
```

### Claude

#### User-level installation

Install for use across projects:

```bash
git clone https://github.com/adamjpatterson/semantic-knowledge-graph.git \
  "$HOME/.claude/skills/semantic-knowledge-graph"
```

#### Project-level installation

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

**Codex**

```text
Use $semantic-knowledge-graph to construct a knowledge graph of [resource]. Save it to [destination].
```

**Claude**

```text
/semantic-knowledge-graph Construct a knowledge graph of [resource]. Save it to [destination].
```

#### Anatomy of the creation prompt

| Part | Example | Purpose |
| --- | --- | --- |
| Skill invocation | `Use $semantic-knowledge-graph` (Codex) or `/semantic-knowledge-graph` (Claude) | Selects the skill; Claude also loads it automatically when a request matches its description |
| Resource | `[resource]` | Identifies a book, directory, documentation site, language, API, or collection of materials to model |
| Sources | `[sources]` | Optionally supplies reference URLs or materials with the request |
| Destination | `Save it to [destination]` | Optionally chooses the output path; defaults to `KNOWLEDGE.ttl` |

For example:

Codex:

> Use $semantic-knowledge-graph to construct a knowledge graph of the documents in materials/. Save it to KNOWLEDGE.ttl.

Claude:

> /semantic-knowledge-graph Construct a knowledge graph of the documents in materials/. Save it to KNOWLEDGE.ttl.

The skill's instructions specify a single, self-contained, connected graph,
optimized for AI reasoning, in Turtle.

The skill writes `AGENTS.md` only when explicitly requested. When an existing
file is updated or replaced with authorization, applicable project guidance is
preserved as Turtle comments or graph statements, keeping the complete file
valid Turtle. Platform-specific considerations for that destination appear under
[Configuration and troubleshooting](#configuration-and-troubleshooting).

### Visualize the graph

In a separate task, the agent reads the saved graph and exports the requested
views. You can then open them in a compatible viewer.

Use an existing Turtle graph as the input:

**Codex**

```text
Use $semantic-knowledge-graph to visualize [graph path] as [formats]. Save the views to [output directory].
```

**Claude**

```text
/semantic-knowledge-graph Visualize [graph path] as [formats]. Save the views to [output directory].
```

#### Anatomy of the visualization prompt

| Part | Example | Purpose |
| --- | --- | --- |
| Skill invocation | `Use $semantic-knowledge-graph` (Codex) or `/semantic-knowledge-graph` (Claude) | Selects the skill; Claude also loads it automatically when a request matches its description |
| Graph path | `[graph path]` | Identifies the existing Turtle graph, such as `KNOWLEDGE.ttl` or a Turtle-formatted `AGENTS.md` |
| Formats | `[formats]` | Chooses HTML, SVG, Mermaid, Markdown, or a combination |
| Output directory | `[output directory]` | Optionally chooses where to save the generated views; defaults to `visualizations/` |

For example:

Codex:

> Use $semantic-knowledge-graph to visualize KNOWLEDGE.ttl as HTML and SVG. Save the views to visualizations/.

Claude:

> /semantic-knowledge-graph Visualize KNOWLEDGE.ttl as HTML and SVG. Save the views to visualizations/.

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
out even when syntax is valid; see [visualization tools](references/visualization-tools.md).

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

### Codex

#### Choosing AGENTS.md as the destination

Saving the graph to `AGENTS.md` may be preferable when it should inform every
session: Codex loads applicable `AGENTS.md` instructions at startup, placing the
graph early in context rather than after a later file-reading tool call. Keeping
that content stable can improve opportunities for prompt-prefix cache reuse.
Caching is based on matching eligible input prefixes, not filenames, so this
placement does not guarantee a cache hit; other included content can also be
cached. See the [Codex instruction guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
and [prompt-caching guide](https://developers.openai.com/api/docs/guides/prompt-caching).

#### A graph saved to AGENTS.md is not fully loaded

Codex's `project_doc_max_bytes` setting limits the combined instruction content
loaded from applicable instruction files; the default is 32 KiB. A large graph
saved to `AGENTS.md` can exceed that limit. This is an instruction-loading limit,
not a Turtle file-size or prompt-cache limit.

To increase it, set `project_doc_max_bytes` at the top level of your Codex
`config.toml` (normally `~/.codex/config.toml`). For example, 128 KiB:

```toml
project_doc_max_bytes = 131072
```

Choose a value that accommodates the graph and other applicable instructions.
Alternatively, keep the graph in a separate Turtle file and use a short
`AGENTS.md` instruction asking the agent to read it when needed. A reference to
the file does not automatically include its contents in the prompt.
See the [Codex AGENTS.md guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md#how-codex-discovers-guidance).

### Claude

#### Choosing AGENTS.md as the destination

Saving the graph to `AGENTS.md` may be preferable when it should inform every
session: Claude Code (v2.1.277 or later) loads applicable `AGENTS.md` files at
session start, placing the graph in context from the beginning rather than after
a later file-reading tool call. This is the same file Codex reads, so one graph
can serve both agents. See the
[Claude Code memory guide](https://code.claude.com/docs/en/memory#agents-md).

#### A graph saved to AGENTS.md is not loaded or is too large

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

#### Turtle `@` lines in instruction files

Claude Code treats `@path` outside Markdown code spans and fenced code blocks as
an import. Turtle uses the same character for `@prefix` and `@base` directives
and for language tags such as `"text"@en`. A graph saved directly to `AGENTS.md`
or `CLAUDE.md` cannot be fenced without ceasing to be valid Turtle, so those
lines are exposed to import parsing. How Claude Code handles them has not been
tested for this skill. If you see unexpected import behavior, keep the graph in
`KNOWLEDGE.ttl` and link it from `AGENTS.md` or `CLAUDE.md` with a plain
instruction instead of an import:

```markdown
When you need project knowledge, read `KNOWLEDGE.ttl`.
```

The backticks keep the path literal, so Claude reads the file with its Read tool
when needed. Avoid `@KNOWLEDGE.ttl`: an import expands the file into context at
session start, and imported files can themselves import other files, so the
graph's `@prefix` lines would be parsed again.

## What's included

| File or directory | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Agent workflow and resource routing |
| [references/construction-template.md](references/construction-template.md) | Resource and destination |
| [references/visualization-template.md](references/visualization-template.md) | Graph path, formats, and output directory |
| [references/visualization-tools.md](references/visualization-tools.md) | Exporter usage and limitations |
| [scripts/validate_graph.py](scripts/validate_graph.py) | Turtle parsing, resource connectivity, and optional local-definition checks |
| [scripts/export_graph.py](scripts/export_graph.py) | Complete graph exports |
| [assets/viewer.html](assets/viewer.html) | Offline graph exploration |
| [tests/](tests/) | Structural and export behavior checks |

The validator does not certify factual correctness, source coverage, domain
semantics, executable rules, or example-code execution.

## Development

The full test suite requires Python 3.10+ and Node.js 22+. From the repository
root, use your chosen Python environment and run:

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
node --test tests/test_viewer.cjs
```

Both test commands must pass. CI runs them on Linux and macOS with Python 3.10
and 3.14, plus Python 3.13 on Linux. See [tests/README.md](tests/README.md) for
coverage and verification limits. No browser is required for these checks.

Only RDFLib is a runtime dependency (`rdflib>=7.1,<8`). No package is installed by
opening the HTML. Scripts read explicitly supplied local Turtle files and do
not dereference source URLs or imports. Use trusted graph inputs and normal
resource limits for very large files.

For each release, keep the quoted `metadata.version` in `SKILL.md` aligned with
the release tag and publish only after CI passes for the release commit.

## Credits

Developed by Adam Patterson in collaboration with OpenAI Codex and Anthropic
Claude. Codex contributed the implementation, Python validation and
visualization tools, documentation, and automated tests. Claude contributed the
Claude-specific installation, invocation, and `AGENTS.md` troubleshooting
documentation. Adam guided the concept, scope, and editorial direction, and
conducted practical testing.

## License

This project is licensed under the [MIT License](LICENSE).
