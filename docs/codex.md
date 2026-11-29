# Semantic Knowledge Graph for Codex

Codex reads the interface metadata in [agents/openai.yaml](../agents/openai.yaml).
Return to the [README](../README.md) for what the skill does and its limitations.

## Install the skill

Choose either installation scope below, or copy this repository's contents into
a folder named `semantic-knowledge-graph` in the skills directory Codex
supports.

### User-level installation

Install for use across projects:

```bash
git clone https://github.com/adamjpatterson/semantic-knowledge-graph.git \
  "$HOME/.agents/skills/semantic-knowledge-graph"
```

### Project-level installation

Run from your project root to install for that project:

```bash
git clone https://github.com/adamjpatterson/semantic-knowledge-graph.git \
  .agents/skills/semantic-knowledge-graph
```

## Use the skill

### Create the graph

Invoke the installed skill, replacing square-bracket placeholders with your
values:

```text
Use $semantic-knowledge-graph to construct a knowledge graph of [resource]. Save it to [destination].
```

For example:

> Use $semantic-knowledge-graph to construct a knowledge graph of the documents in materials/. Save it to KNOWLEDGE.ttl.

#### Anatomy of the creation prompt

| Part | Example | Purpose |
| --- | --- | --- |
| Skill invocation | `Use $semantic-knowledge-graph` | Selects the skill |
| Resource | `[resource]` | Identifies a book, directory, documentation site, language, API, or collection of materials to model |
| Sources | `[sources]` | Optionally supplies reference URLs or materials with the request |
| Destination | `Save it to [destination]` | Optionally chooses the output path; defaults to `KNOWLEDGE.ttl` |

### Visualize the graph

Use an existing Turtle graph as the input:

```text
Use $semantic-knowledge-graph to visualize [graph path] as [formats]. Save the views to [output directory].
```

For example:

> Use $semantic-knowledge-graph to visualize KNOWLEDGE.ttl as HTML and SVG. Save the views to visualizations/.

#### Anatomy of the visualization prompt

| Part | Example | Purpose |
| --- | --- | --- |
| Skill invocation | `Use $semantic-knowledge-graph` | Selects the skill |
| Graph path | `[graph path]` | Identifies the existing Turtle graph, such as `KNOWLEDGE.ttl` or a Turtle-formatted `AGENTS.md` |
| Formats | `[formats]` | Chooses HTML, SVG, Mermaid, Markdown, or a combination |
| Output directory | `[output directory]` | Optionally chooses where to save the generated views; defaults to `visualizations/` |

## Configuration and troubleshooting

### Choosing AGENTS.md as the destination

Saving the graph to `AGENTS.md` may be preferable when it should inform every
session: Codex loads applicable `AGENTS.md` instructions at startup, placing the
graph early in context rather than after a later file-reading tool call. Keeping
that content stable can improve opportunities for prompt-prefix cache reuse.
Caching is based on matching eligible input prefixes, not filenames, so this
placement does not guarantee a cache hit; other included content can also be
cached. See the [Codex instruction guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
and [prompt-caching guide](https://developers.openai.com/api/docs/guides/prompt-caching).

### A graph saved to AGENTS.md is not fully loaded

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
