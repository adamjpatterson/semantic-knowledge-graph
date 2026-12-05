# Working hypotheses

November 29, 2026 · Updated December 5, 2026

These notes describe the ideas guiding this project.

## Structure and emergence

The structure itself may help a large language model reason about a corpus and
find relevant supporting detail. **Each corpus has its own shape**; allowing the
model to discover that shape may reveal connections that a prescribed organization
would miss.

The skill gives the model room to develop vocabulary and organization from the
material. Rules, timelines, examples, hierarchies, or other structures can emerge
where they express meaning. Iteration can refine that organization as understanding
develops.

Some nodes may help organize reasoning rather than represent concrete entities.
We use *routers* as a working term for nodes whose relationships direct attention
toward relevant concepts, questions, or paths through the material. For example,
a concurrency-concerns node could connect locking, cache invalidation, and thread
safety. Routing is a role that may emerge in the graph. We do not prescribe a
router node type, and being abstract alone does not make a node a router.

The current prompt asks the agent to describe introduced classes and properties
using RDF Schema after the vocabulary emerges. These definitions appear alongside
the concepts they describe, or in a shared vocabulary module for modular graphs.
They make intended meanings explicit without requiring a fixed domain ontology.

Whether a graph-assisted workflow helps accomplish a task is distinct from whether
graph structure itself causes the benefit. The hypothesis remains open.

### Open questions

- Which benefits come from explicit relationships, synthesis, or additional analysis?
- Which structures emerge usefully across different kinds of material?
- How does iteration change the graph’s usefulness?
- When do routing nodes help a model discover useful connections, and when do they
  add unnecessary structure?

## Practical application

The immediate direction is practical use on demanding problems requiring many
interacting constraints and connections across sources.

### Open questions

- Does a graph linked to accessible sources help with difficult tasks compared with
  working from those sources directly?

## Sources and provenance

The nodes in the graph carry concise meanings and may link to supporting files,
URLs, or passages. **A node need not link outside the graph to be meaningful.**
Vocabulary definitions, groupings, _routers_, and structural nodes may be defined
entirely by their descriptions and relationships within the graph.

Provenance tells us where information came from. The graph can link a concept to a
source or give a particular statement its own node, with links to its sources.
**It can also show when a conclusion was drawn by combining information from
several sources.**

### Open questions

- How much meaning belongs in context, and when is retrieval more useful?

## Context scale and cross-model use

Explicit relationships may help a model coordinate information across a large
context. Structure also consumes tokens and can introduce distracting connections.
The useful balance between graph detail and source retrieval may depend on the task.

A larger model could organize material into a graph that a smaller model then uses.
An improvement could come from the organization, the larger model's synthesis, or
both. Errors in construction could transfer as well.

### Open questions

- Does structured context remain useful as the corpus and graph grow?
- Can a larger model’s graph help a smaller model reason about the material?

## Modular organization

A catalog can keep the subjects and relationships of several graphs in context while
an agent reads selected graphs for detail. This may reduce the initial context cost,
but useful connections could be missed if the catalog does not reveal when another
graph is relevant. Single and modular graphs offer different ways to explore that
balance; neither organization is assumed to improve reasoning in every task.

### Open questions

- When does selective loading from a graph catalog preserve or obscure useful
  connections compared with reading one graph?

## Pruning

Pruning may reduce context cost, but removing concepts, relationships, or descriptions
can erase important exceptions and qualifications. Connection count alone does not
identify what can be removed without losing useful meaning.

### Open questions

- How does pruning change the graph’s usefulness?

## Merging

Merging graphs may reveal relationships across resources. It may also require
reconciling different identifiers for the same concept, shared identifiers with
different meanings, property collisions, and differences in detail.

### Open questions

- How does merging change the graph’s usefulness?
