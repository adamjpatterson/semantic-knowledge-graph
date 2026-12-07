# Semantic Knowledge Graph for Codex

Construct a semantic knowledge graph using Codex.

## Introduction

By default, the skill creates one connected graph, saved to `KNOWLEDGE.ttl`. It supports
optionally creating a catalog and related modular graphs in a companion `.knowledge/`
directory, which an agent can load as needed. It also provides tools for visualizing
both single and modular graphs.

## Contents

- [Install the skill](#install-the-skill)
- [Use the skill](#use-the-skill)
- [Configuration and troubleshooting](#configuration-and-troubleshooting)

## Install the skill

Choose either the [user-level installation](#user-level-installation) or the
[project-level installation](#project-level-installation) to avoid duplicate entries.

### User-level installation

Enter this in Codex for use across projects:

```text
Use $skill-installer to install the semantic-knowledge-graph-codex skill from adamjpatterson/semantic-knowledge-graph, path skills/semantic-knowledge-graph-codex, using --ref main into ~/.agents/skills using --dest.
```

### Project-level installation

Open Codex in the destination project and enter:

```text
Use $skill-installer to install the semantic-knowledge-graph-codex skill from adamjpatterson/semantic-knowledge-graph, path skills/semantic-knowledge-graph-codex, using --ref main into this project's .agents/skills directory using --dest.
```

### Post-installation steps

Restart Codex if the installed skill does not appear.

### Update the skill

Enter this in your agent:

```text
Update the installed semantic-knowledge-graph-codex skill from https://github.com/adamjpatterson/semantic-knowledge-graph, branch main, directory skills/semantic-knowledge-graph-codex. Keep its current installation location and preserve any local edits.
```

## Use the skill

### Create the graph

The agent reads the resource, constructs and saves the Turtle graph, then runs
structural validation and reports the results.

Invoke the installed skill, replacing square-bracket placeholders with your values:

```text
Use $semantic-knowledge-graph-codex to construct a knowledge graph of [resource]. Save it to [destination].
```

To create a catalog and separately loadable graphs instead of one graph, add
**“Use modular graphs.”**:

```text
Use $semantic-knowledge-graph-codex to construct a knowledge graph of [resource]. Save it to [destination]. Use modular graphs.
```

**Before committing or sharing a graph, review it for information you do not intend
to disclose, including information derived from Git-ignored resources.**

#### Anatomy of the creation prompt

| Part               | Example                               | Purpose                                                                                                                                                                                                                                     |
| ------------------ | ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Skill invocation   | `Use $semantic-knowledge-graph-codex` | Selects the skill; invocation syntax may vary by agent                                                                                                                                                                                      |
| Resource           | `[resource]`                          | The material to model, such as a directory, book, documentation site, language, or API. Include any scope or representation requirements, such as “Use only this page” or “Link to source files rather than embedding their full contents.” |
| Destination        | `Save it to [destination]`            | Optionally chooses the output path; defaults to `KNOWLEDGE.ttl`                                                                                                                                                                             |
| Graph organization | `Use modular graphs.`                 | Optionally creates a catalog and related graphs; one graph is the default                                                                                                                                                                   |

#### Examples

Documents in a local directory:

> Use $semantic-knowledge-graph-codex to construct a knowledge graph of the documents in materials/, using their contents to identify concepts and relationships. Link to the source files rather than embedding their full contents. Save it to KNOWLEDGE.ttl.

Or, using a short page about the history of the Web:

> Use $semantic-knowledge-graph-codex to construct a knowledge graph of https://www.w3.org/People/Berners-Lee/ShortHistory.html. Use only this page as the source, using its contents to identify concepts and relationships. Link to the page rather than embedding its full contents. Save it to KNOWLEDGE.ttl.

### How it works

#### Default graph structure

By default, the skill creates a single, connected Turtle graph to support reasoning
by a large language model. It represents key concepts and relationships with concise descriptions
and links to supporting detail. Its organization emerges from the material rather than a
prescribed ontology. After the vocabulary emerges, the agent describes its introduced
classes and properties using RDF Schema in the same Turtle file, making their intended
meanings explicit.

#### Modular graphs

With **modular graphs**, the destination holds a catalog describing the subjects,
locations, and relationships of related Turtle graphs. Those graphs are saved in
`.knowledge/` beside the catalog unless you choose another directory:

```text
.
├── KNOWLEDGE.ttl
└── .knowledge/
    ├── architecture.ttl
    ├── concurrency.ttl
    └── testing.ttl
```

These names are illustrative. Boundaries emerge from the material unless you specify
divisions. Shared concepts retain consistent identifiers across files. The catalog
provides enough meaning to select graphs without reproducing their contents.

### Load the graph

#### Load the graph manually

Ask Codex to read it when needed:

> Read KNOWLEDGE.ttl in full.

#### Load the graph using your agent's instruction mechanism

You can add an instruction to `AGENTS.md` asking Codex to read the graph at the
start of a session. The skill keeps graph data in separate Turtle files.

You can also manually embed the validated graph in a fenced section of `AGENTS.md`.
Remember to update the embedded copy whenever you update `KNOWLEDGE.ttl`. Validation
and visualization use the separate Turtle files.

### Work with the graph

After constructing the graph and loading it into context, continue with the task it
is intended to support. For a graph of a software repository, for example:

> Review this repository for bugs involving interactions between components. Use the knowledge graph to guide the investigation, consult the source files for implementation details, and verify findings with reproductions or tests where possible.

### Update the graph

Graph updates require your request or approval; project edits do not trigger them
automatically. The agent may suggest an update at a meaningful milestone or when
stale graph information affects the task, then waits for approval.

The graph's **Headers** are Turtle `# Resource:` and `# Scope:` comments recording
what it models. For modular graphs, they appear in the catalog. Relative resource
paths resolve from the file containing the Headers.

```text
Use $semantic-knowledge-graph-codex to update KNOWLEDGE.ttl.
```

The agent reviews the recorded resource and scope, including additions and removals,
revises affected concepts and relationships, and validates the result. Identifiers
stay stable where meanings remain the same; the organization can evolve.

#### Anatomy of the update prompt

| Part             | Purpose                                                                                                  |
| ---------------- | -------------------------------------------------------------------------------------------------------- |
| Skill invocation | Selects the installed skill using your agent's syntax                                                    |
| Graph path       | Identifies the existing graph, or the catalog for modular graphs; replace `KNOWLEDGE.ttl` with your path |

You can qualify the request with a specific correction or a new resource or scope.
The agent updates the Headers when you change the target and asks for clarification
if it cannot determine the target. For modular graphs, it also updates catalog
descriptions and dependencies when affected.

### Visualize the graph

In a separate task, the agent reads the saved graph and exports the requested views. You
can then open them in a compatible viewer.

The same prompt works for modular graphs: supply the catalog path, and the agent
reads it, gathers the referenced modules, and combines their contents into one
visualization. Shared concept identifiers appear as the same node. The catalog
guides assembly; its metadata is not included in that combined view. You can
explicitly request a catalog-only view or name an individual module instead.

Use an existing Turtle graph as the input:

```text
Use $semantic-knowledge-graph-codex to visualize [graph path] as [formats]. Save the views to [output directory].
```

#### Anatomy of the visualization prompt

| Part             | Example                               | Purpose                                                                             |
| ---------------- | ------------------------------------- | ----------------------------------------------------------------------------------- |
| Skill invocation | `Use $semantic-knowledge-graph-codex` | Selects the skill; invocation syntax may vary by agent                              |
| Graph path       | `[graph path]`                        | Identifies the existing Turtle graph, such as `KNOWLEDGE.ttl`                       |
| Formats          | `[formats]`                           | Chooses HTML, SVG, Mermaid, Markdown, or a combination                              |
| Output directory | `[output directory]`                  | Optionally chooses where to save the generated views; defaults to `visualizations/` |

For example:

> Use $semantic-knowledge-graph-codex to visualize KNOWLEDGE.ttl as HTML and SVG. Save the views to visualizations/.

Open the generated HTML file to explore the graph offline. Its **Help** section
explains the views, search, navigation, and SVG download.

Alternatively, use an SVG-capable viewer for the static diagram or a Mermaid-capable
viewer for Mermaid exports. Large graphs may be too dense for a useful static image.

## Configuration and troubleshooting

### Manually embedding a graph in AGENTS.md

A manually embedded copy can inform every session:
Codex loads applicable `AGENTS.md` instructions at startup, placing the graph early in
context rather than after a later file-reading tool call. Keeping that content stable
can improve opportunities for prompt-prefix cache reuse. Caching is based on matching
eligible input prefixes, not filenames, so this placement does not guarantee a cache
hit; other included content can also be cached. See the [Codex instruction
guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md) and [prompt-caching
guide](https://developers.openai.com/api/docs/guides/prompt-caching).

### An embedded graph is not fully loaded

Codex's `project_doc_max_bytes` setting limits the combined instruction content loaded
from applicable instruction files; the default is 32 KiB. A large graph embedded in
`AGENTS.md` can exceed that limit. This is an instruction-loading limit, not a Turtle
file-size or prompt-cache limit.

To increase it, set `project_doc_max_bytes` at the top level of your Codex `config.toml`
(normally `~/.codex/config.toml`). For example, 128 KiB:

```toml
project_doc_max_bytes = 131072
```

Choose a value that accommodates the graph and other applicable instructions.
Alternatively, keep the graph in a separate Turtle file and use a short `AGENTS.md`
instruction asking the agent to read it when needed. See the [Codex AGENTS.md
guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md#how-codex-discovers-guidance).
