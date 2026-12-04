# Semantic Knowledge Graph for Codex

These instructions target `main` as an installation source.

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

### Manual installation

Clone this repository, then copy `skills/semantic-knowledge-graph-codex/` into
`~/.agents/skills/` for personal use or `.agents/skills/` in your project. The
destination folder must contain `SKILL.md`, `LICENSE`, `requirements.txt`, `agents/`,
`references/`, `scripts/`, and `assets/`.

### Post-installation steps

Restart Codex if the installed skill does not appear.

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

#### Anatomy of the creation prompt

| Part             | Example                               | Purpose                                                                                              |
| ---------------- | ------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| Skill invocation | `Use $semantic-knowledge-graph-codex` | Selects the skill; invocation syntax may vary by agent                                               |
| Resource         | `[resource]`                          | The material to model, such as a directory, book, documentation site, language, or API. Include any scope or representation requirements, such as “Use only this page” or “Link to source files rather than embedding their full contents.” |
| Destination      | `Save it to [destination]`            | Optionally chooses the output path; defaults to `KNOWLEDGE.ttl`                                      |
| Graph organization | `Use modular graphs.` | Optionally creates a catalog and related graphs; one graph is the default |

#### Examples

Documents in a local directory:

> Use $semantic-knowledge-graph-codex to construct a knowledge graph of the documents in materials/, using their contents to identify concepts and relationships. Link to the source files rather than embedding their full contents. Save it to KNOWLEDGE.ttl.

Or, using a short page about the history of the Web:

> Use $semantic-knowledge-graph-codex to construct a knowledge graph of https://www.w3.org/People/Berners-Lee/ShortHistory.html. Use only this page as the source, using its contents to identify concepts and relationships. Link to the page rather than embedding its full contents. Save it to KNOWLEDGE.ttl.

### How it works

#### Graph structure

By default, the skill creates a single, connected Turtle graph to support reasoning
by a large language model. It represents key concepts and relationships with concise descriptions
and links to supporting detail. Its organization emerges from the material rather than a
prescribed ontology. After the vocabulary emerges, the agent describes its introduced
classes and properties using RDF Schema in the same Turtle file, making their intended
meanings explicit.

With **modular graphs**, the destination holds a catalog describing the subjects,
locations, and relationships of related Turtle graphs. Those graphs are saved in
`knowledge/` beside the catalog unless you choose another directory:

```text
KNOWLEDGE.ttl
knowledge/
  architecture.ttl
  concurrency.ttl
  testing.ttl
```

These names are illustrative. Boundaries emerge from the material unless you specify
divisions. Shared concepts retain consistent identifiers across files. The catalog
provides enough meaning to select graphs without reproducing their contents.

#### Saving the graph

The default destination is `KNOWLEDGE.ttl`. If the destination already exists, the
agent asks whether to update it, replace it, or use another path, unless you have
already specified how to proceed. For modular output, this applies to the catalog
and affected module files.

The skill writes `AGENTS.md` only when explicitly requested. When an existing
`AGENTS.md` is updated or replaced with authorization, applicable project guidance is
preserved as Turtle comments or graph statements, keeping the complete file valid
Turtle.

#### Loading the graph

For modular output, read the catalog first, then ask the agent to select and read
graphs relevant to the task, including any dependencies described in the catalog.
Reading the catalog does not automatically load the modules. Modules already read
remain in the current context unless the host replaces or compacts it.

For a graph saved separately, ask Codex to read it when needed:

> Read KNOWLEDGE.ttl in full.

If you save the graph to `AGENTS.md`, start a new Codex session for it to load as
project instructions.

Platform-specific considerations for that destination appear under [Configuration and
troubleshooting](#configuration-and-troubleshooting).

### Work with the graph

After constructing the graph and loading it into context, continue with the task it
is intended to support. For a graph of a software repository, for example:

> Review this repository for bugs involving interactions between components. Use the knowledge graph to guide the investigation, consult the source files for implementation details, and verify findings with reproductions or tests where possible.

The graph provides an organization of the material to build on during the work.
Source files remain available for detail and verification. If the investigation
reveals an error or omission in the graph, discuss revising it as a separate task.

### Update the graph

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

| Part | Purpose |
| --- | --- |
| Skill invocation | Selects the installed skill using your agent's syntax |
| Graph path | Identifies the existing graph, or the catalog for modular graphs; replace `KNOWLEDGE.ttl` with your path |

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

| Part             | Example                               | Purpose                                                                                         |
| ---------------- | ------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Skill invocation | `Use $semantic-knowledge-graph-codex` | Selects the skill; invocation syntax may vary by agent                                          |
| Graph path       | `[graph path]`                        | Identifies the existing Turtle graph, such as `KNOWLEDGE.ttl` or a Turtle-formatted `AGENTS.md` |
| Formats          | `[formats]`                           | Chooses HTML, SVG, Mermaid, Markdown, or a combination                                          |
| Output directory | `[output directory]`                  | Optionally chooses where to save the generated views; defaults to `visualizations/`             |

For example:

> Use $semantic-knowledge-graph-codex to visualize KNOWLEDGE.ttl as HTML and SVG. Save the views to visualizations/.

Generating the files does not require a browser. If one is available, open the HTML to
explore the graph offline. Alternatively, use an SVG-capable viewer for the static
diagram or a Mermaid-capable viewer for the Mermaid exports.

The HTML viewer embeds everything it needs: no server, network access, JavaScript
package installation, or CDN is needed. Search for an entity, click a node to inspect
its neighbors and RDF facts, drag to pan, and scroll to zoom. Choose a view according to
what you want to explore:

| View                      | Shows                                                                                      |
| ------------------------- | ------------------------------------------------------------------------------------------ |
| **Overview**              | Up to 60 resources with the most connections, and the relationships between them           |
| **Selected neighborhood** | The selected node and its directly connected resources; selecting a node opens this view   |
| **All resources**         | Every nonliteral subject/object node and the relationships between those nodes             |
| **Complete graph**        | Every subject/object node, including literal values, with one directed edge per RDF triple |

Literal values include text, numbers, and dates. All triples remain embedded in the
HTML; the view changes only what is displayed. **Export view as SVG** saves all nodes
and edges in the selected view, including those outside the visible area after panning
or zooming. Selecting a node also shows its number of connected RDF triples in the
details panel.

Output filenames follow the input graph name. Existing outputs require an explicit
replacement request or a different output directory or filename stem.

Available exports include a complete static SVG, Mermaid `.mmd`, fenced Mermaid `.md`,
and Mermaid host configuration `.mermaid-config.json`, alongside HTML. The HTML
visualizes the RDF directly and is independent of Mermaid.

Large graphs may be too dense for a useful static image. Use search and local
neighborhoods in HTML. Mermaid has host size limits and can be expensive to lay out even
when syntax is valid; see [visualization
tools](../skills/semantic-knowledge-graph-codex/references/visualization-tools.md).

## Assumptions and limitations

- **Resource access:** The agent needs access to the resource or supplied materials.
- **Scope:** The construction request or existing Headers should identify the
  resource and intended scope clearly enough for the agent to determine what to model.
- **Repository sources:** Untracked files ignored by Git are excluded by default.
  Tracked files remain eligible even if they match ignore patterns. Explicitly
  requested files or directories can override this default; the Headers record the
  selection rule and any overrides.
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
- **LLM reasoning:** Supporting reasoning by a large language model is an
  intended outcome, not a measured guarantee. A source link does not supply the
  source’s contents; the graph needs enough meaning for interpretation, and the
  agent needs access to retrieve further detail. See the
  [working hypothesis and considerations](working-hypotheses.md).

## Configuration and troubleshooting

### Codex

#### Choosing AGENTS.md as the destination

Saving the graph to `AGENTS.md` may be preferable when it should inform every session:
Codex loads applicable `AGENTS.md` instructions at startup, placing the graph early in
context rather than after a later file-reading tool call. Keeping that content stable
can improve opportunities for prompt-prefix cache reuse. Caching is based on matching
eligible input prefixes, not filenames, so this placement does not guarantee a cache
hit; other included content can also be cached. See the [Codex instruction
guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md) and [prompt-caching
guide](https://developers.openai.com/api/docs/guides/prompt-caching).

#### A graph saved to AGENTS.md is not fully loaded

Codex's `project_doc_max_bytes` setting limits the combined instruction content loaded
from applicable instruction files; the default is 32 KiB. A large graph saved to
`AGENTS.md` can exceed that limit. This is an instruction-loading limit, not a Turtle
file-size or prompt-cache limit.

To increase it, set `project_doc_max_bytes` at the top level of your Codex `config.toml`
(normally `~/.codex/config.toml`). For example, 128 KiB:

```toml
project_doc_max_bytes = 131072
```

Choose a value that accommodates the graph and other applicable instructions.
Alternatively, keep the graph in a separate Turtle file and use a short `AGENTS.md`
instruction asking the agent to read it when needed. A reference to the file does not
automatically include its contents in the prompt. See the [Codex AGENTS.md
guide](https://learn.chatgpt.com/docs/agent-configuration/agents-md#how-codex-discovers-guidance).
