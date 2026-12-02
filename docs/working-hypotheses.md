# Working hypotheses

November 29, 2026 · Updated December 1, 2026

These notes describe the ideas guiding this project. They are revisable research
notes, separate from the installed skill's instructions.

## Structure and emergence

**The structure itself may help a large language model reason about a corpus and
find relevant supporting detail.** A graph can bring concepts, dependencies,
exceptions, and other relationships into context without including every source
detail. Each corpus has its own shape; allowing the model to discover that shape
may reveal connections that a prescribed organization would miss.

The skill gives the model room to develop vocabulary and organization from the
material. Rules, timelines, examples, hierarchies, or other structures can emerge
where they express meaning. Iteration can refine that organization as understanding
develops.

RDF and Turtle do not require a predefined schema. The current prompt asks the
agent to describe introduced classes and properties using RDF Schema after the
vocabulary emerges. These definitions live in the graph and make intended meanings
explicit without requiring a fixed domain ontology.

Connectivity alone is insufficient: a common membership node can connect everything
without expressing useful relationships among concepts.

## Sources and provenance

The graph carries concise meanings and links to supporting files, URLs, or passages.
Following a source link requires retrieval; the linked contents are not automatically
included in context.

A node need not link outside the graph to be meaningful. Vocabulary definitions,
groupings, and structural nodes may be defined entirely by their descriptions and
relationships within the graph.

Provenance records where a claim came from or how it was derived. Attribution can
apply to a concept, use a shared source-document node, or describe an individual
claim when sources differ, dates matter, or an interpretation combines evidence.
More precise attribution costs additional triples and need not be required everywhere.
A citation on a concept does not automatically support every claim about it.

Keep provenance flexible. We are not adding a required provenance vocabulary or
SHACL constraints. Revisit enforcement if practical use reveals a recurring problem
that a specific check can address without constraining legitimate emergent structures.

## Context scale and cross-model use

Explicit relationships may help a model coordinate information across a large
context. Structure also consumes tokens and can introduce distracting connections.
The useful balance between graph detail and source retrieval may depend on the task.

A larger model could organize material into a graph that a smaller model then uses.
An improvement could come from the organization, the larger model's synthesis, or
both. Errors in construction could transfer as well.

## Pruning and merging

Pruning may reduce context cost, but removing concepts, relationships, or descriptions
can erase important exceptions and qualifications. Connection count alone does not
identify what can be removed without losing useful meaning.

Merging graphs may reveal relationships across resources. Combining triples does not
resolve different identifiers for the same concept, shared identifiers with different
meanings, property collisions, or differences in detail. Alignment involves meanings
as well as identifiers and any schema definitions. It should preserve provenance,
unresolved conflicts, and useful distinctions between sources.

## Exploration through difficult applications

The immediate direction is practical use on demanding problems requiring many
interacting constraints and connections across sources. Simple tasks may be solved
well with or without a graph and reveal little about the intended benefit.

Useful observations include verified findings, working implementations, missed
constraints, repeated corrections, source retrieval, and the effort of constructing
and using the graph. More reported findings alone do not establish improvement.

Whether a graph-assisted workflow helps accomplish a task is distinct from whether
graph structure itself causes the benefit. Selection, synthesis, additional analysis,
and information coverage can also contribute. Formal comparisons remain possible,
but are not the project's immediate commitment. The hypothesis remains open.

## Open questions

- Does a graph linked to accessible sources help with difficult tasks compared with
  working from those sources directly?
- Which benefits come from explicit relationships, synthesis, or additional analysis?
- Which structures emerge usefully across different kinds of material?
- How much meaning belongs in context, and when is retrieval more useful?
- Does structured context remain useful as the corpus and graph grow?
- Can a larger model's graph help a smaller model reason about the material?
- How do iteration, pruning, and merging change the graph's usefulness?
