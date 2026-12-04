# Semantic Knowledge Graph for Claude Code

These instructions target `main` as an installation source.

## Install the skill

Choose either the [user-level installation](#user-level-installation) or the
[project-level installation](#project-level-installation) to avoid duplicate entries.

### User-level installation

For use across projects, clone this repository and copy the package into
`~/.claude/skills/`:

```bash
git clone https://github.com/adamjpatterson/semantic-knowledge-graph.git
mkdir -p "$HOME/.claude/skills"
cp -R semantic-knowledge-graph/skills/semantic-knowledge-graph-claude-code "$HOME/.claude/skills/"
```

### Project-level installation

From the destination project's root, copy the package into `.claude/skills/`:

```bash
mkdir -p .claude/skills
cp -R /path/to/semantic-knowledge-graph/skills/semantic-knowledge-graph-claude-code .claude/skills/
```

The destination folder must contain `SKILL.md`, `LICENSE`, `requirements.txt`,
`references/`, `scripts/`, and `assets/`.

### Post-installation steps

Claude Code detects new skills in these directories during a session; if the skill
does not appear, run `/reload-skills` or restart Claude Code. See the [Claude Code skills
guide](https://code.claude.com/docs/en/skills).

## Use the skill

### Create the graph

The agent reads the resource, constructs and saves the Turtle graph, then runs
structural validation and reports the results.

Invoke the installed skill, replacing square-bracket placeholders with your values:

```text
/semantic-knowledge-graph-claude-code Construct a knowledge graph of [resource]. Save it to [destination].
```

To create a catalog and separately loadable graphs instead of one graph, add
**“Use modular graphs.”**:

```text
/semantic-knowledge-graph-claude-code Construct a knowledge graph of [resource]. Save it to [destination]. Use modular graphs.
```

#### Anatomy of the creation prompt

| Part             | Example                            | Purpose                                                                                              |
| ---------------- | ---------------------------------- | ---------------------------------------------------------------------------------------------------- |
| Skill invocation | `/semantic-knowledge-graph-claude-code` | Runs the skill; Claude may also select it automatically from a request that matches its description  |
| Resource         | `[resource]`                       | The material to model, such as a directory, book, documentation site, language, or API. Include any scope or representation requirements, such as “Use only this page” or “Link to source files rather than embedding their full contents.” |
| Destination      | `Save it to [destination]`         | Optionally chooses the output path; defaults to `KNOWLEDGE.ttl`                                      |
| Graph organization | `Use modular graphs.` | Optionally creates a catalog and related graphs; one graph is the default |

#### Examples

Documents in a local directory:

> /semantic-knowledge-graph-claude-code Construct a knowledge graph of the documents in materials/, using their contents to identify concepts and relationships. Link to the source files rather than embedding their full contents. Save it to KNOWLEDGE.ttl.

Or, using a short page about the history of the Web:

> /semantic-knowledge-graph-claude-code Construct a knowledge graph of https://www.w3.org/People/Berners-Lee/ShortHistory.html. Use only this page as the source, using its contents to identify concepts and relationships. Link to the page rather than embedding its full contents. Save it to KNOWLEDGE.ttl.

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

The skill keeps the graph itself outside `CLAUDE.md`. When explicitly requested, it can
add a plain instruction there to read the separate graph file; see [Why not
CLAUDE.md](#why-not-claudemd).

#### Loading the graph

For modular output, read the catalog first, then ask the agent to select and read
graphs relevant to the task, including any dependencies described in the catalog.
Reading the catalog does not automatically load the modules. Modules already read
remain in the current context unless the host replaces or compacts it.

Claude Code does not load the graph automatically. Choose one of these:

- **Load it manually.** Ask Claude to read it when you need it:

  > Read KNOWLEDGE.ttl in full.

- **Add an instruction to `CLAUDE.md`.** Claude sees the instruction in every
  session and reads the graph when it judges the graph relevant. Name the
  situations that call for it, and write the filename without a leading `@`:

  ```markdown
  The project's knowledge graph is in KNOWLEDGE.ttl (Turtle). Read it before
  answering questions about the project's concepts.
  ```

Either way, the graph's contents occupy context only in the session where Claude reads
them. After `/clear` or in a new session, Claude needs to read it again.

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
/semantic-knowledge-graph-claude-code Update KNOWLEDGE.ttl.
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
/semantic-knowledge-graph-claude-code Visualize [graph path] as [formats]. Save the views to [output directory].
```

#### Anatomy of the visualization prompt

| Part             | Example                            | Purpose                                                                             |
| ---------------- | ---------------------------------- | ----------------------------------------------------------------------------------- |
| Skill invocation | `/semantic-knowledge-graph-claude-code` | Runs the skill                                                                      |
| Graph path       | `[graph path]`                     | Identifies the existing Turtle graph, such as `KNOWLEDGE.ttl`                       |
| Formats          | `[formats]`                        | Chooses HTML, SVG, Mermaid, Markdown, or a combination                              |
| Output directory | `[output directory]`               | Optionally chooses where to save the generated views; defaults to `visualizations/` |

For example:

> /semantic-knowledge-graph-claude-code Visualize KNOWLEDGE.ttl as HTML and SVG. Save the views to visualizations/.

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
tools](../skills/semantic-knowledge-graph-claude-code/references/visualization-tools.md).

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

### Claude Code

#### Why not CLAUDE.md

In `CLAUDE.md`, a word beginning with `@` imports another file (see the [Claude Code
memory guide](https://code.claude.com/docs/en/memory)). Turtle directives such as
`@prefix` and `@base` can therefore collide with file-import syntax. A `CLAUDE.md`
loaded at launch also consumes context in every session, whether or not the graph is
relevant.

An earlier check with Claude Code 2.1.287 found that a `CLAUDE.md` containing `@prefix`
loaded normally when no file named `prefix` existed. When a file with that name was
present alongside it, Claude Code imported its contents. This is a potential filename
collision, not evidence that Turtle always fails to load. `@base` and language tags were
not tested.

In a check with Claude Code 2.1.332, an `@KNOWLEDGE.ttl` line in `CLAUDE.md` loaded
nothing, while the same import of a `.txt` copy loaded its contents. That version appears
to import only files with recognized text extensions, excluding `.ttl`; the [Claude Code
memory guide](https://code.claude.com/docs/en/memory) does not document such a
restriction, so other versions may differ. Importing the graph under an extension that
loads would expose its directives to the same parsing, because imported files can
themselves import other files. Use one of the options in [Loading the graph](#loading-the-graph) instead.

#### The graph is large

Reading a graph consumes context; the amount depends on its contents and the model’s
tokenizer. File size alone does not provide a reliable token count. Large files may need
to be read in parts, and context may later be compacted. If the graph is too large to
read in full, ask Claude to search or query it for the parts you need, for example with
an RDFLib SPARQL query.
