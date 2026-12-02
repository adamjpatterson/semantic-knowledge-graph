# Graph reasoning: working hypothesis and considerations

November 29, 2026

These notes guide discussion and future evaluation; they are not additional instructions
for graph construction.

## Hypothesis

**The structure itself may help a large language model reason about the resource and
find relevant supporting detail.** An explicit graph can represent key concepts and
meaningful relationships, with concise descriptions and links to supporting sources,
without placing every source detail in context.

Source links do not include the linked contents in context. The graph must carry enough
meaning to interpret its concepts and relationships; further detail requires retrieval
from accessible sources. Sources can be local files, document passages, or URLs.

RDF and Turtle do not require a predefined schema. The graph’s vocabulary and
organization can emerge from the material, with explicit property definitions added
where they help clarify meaning.

Depending on your material, the graph may reveal rules, timelines, examples,
hierarchies, or other useful structures. These can emerge from the resource without
being prescribed in advance.

## Considerations

| Consideration                        | Applicability across resources                                                | Current treatment                                                          |
| ------------------------------------ | ----------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Explicit relationships               | Broad; central to the hypothesis                                              | Keep in the construction prompt                                            |
| Concise descriptions                 | Broad; make concepts and relationships interpretable                          | Keep in the construction prompt                                            |
| Supporting sources                   | Broad, when available                                                         | Link to supporting detail; sources need not be online                      |
| Vocabulary definitions               | Useful when a term or relationship has unclear meaning                        | Consider brief definitions where needed without requiring a fixed ontology |
| Rules and constraints                | Relevant to APIs, procedures, policies, and other materials that express them | Include when supported by the resource                                     |
| Coverage                             | Broad concern; completeness depends on scope and resource size                | Preserve requested scope without assuming exhaustive representation        |
| Uncertainty and conflicting evidence | Relevant when sources are incomplete or disagree                              | Preserve meaningful qualifications                                         |
| Connectivity                         | Requested structural property                                                 | Validate connectivity while examining whether links convey useful meaning  |

## Connectivity and meaning

A graph can pass connectivity checks through a common membership node without expressing
useful relationships among its concepts. Structural validation alone does not establish
semantic usefulness, source accuracy, or reasoning quality.

## Emergent schema

Class and property definitions can develop alongside the relationships they describe.
Those definitions are themselves RDF statements and can live in the same Turtle file
as the rest of the graph. A complete schema need not be established before graph
construction begins. The current construction prompt asks the agent to describe the
introduced classes and properties using RDF Schema after the vocabulary emerges,
making their intended meanings explicit in the same file. Formal constraints remain
optional.

The [source-linking design note](source-linking.md) records our decision to keep
provenance flexible and postpone enforcement while domain vocabulary remains emergent.

## Pruning

Pruning raises the question of which concepts, relationships, or descriptions can be
removed without losing meaning needed for reasoning. A smaller graph may reduce
context cost or make useful relationships easier to identify, but pruning could also
remove important exceptions or qualifications. Connection count alone may not
indicate what is safe to remove.

## Merging

Separately generated graphs may describe overlapping concepts using different
identifiers, vocabularies, or levels of detail. Bringing them together could reveal
relationships across resources, but combining triples alone does not reconcile those
differences. Similar labels do not necessarily identify the same concept, and shared
identifiers do not guarantee compatible meanings. Preserving sources and conflicting
claims may be important when deciding which concepts and relationships to align.

Property collisions can occur when the same property identifier has different intended
meanings in separate graphs. Conversely, different identifiers may describe the same
relationship. Prefix spellings and labels alone do not establish property identity;
the expanded identifiers matter. Vocabulary alignment involves examining intended
meanings as well as identifiers, even when no explicit schemas have been declared.
Where schemas exist, their definitions and constraints may also need reconciliation.
Alignment need not force every source into one vocabulary or erase useful distinctions.

## Structure and context scale

The organization of context may affect how well a large language model uses it as
its size increases. Explicit relationships and defined properties could help a model
locate relevant facts and connect information across a large graph. Structure also
consumes tokens, however, and dense graphs may introduce distracting relationships.
Its usefulness may vary with the reasoning task.

Comparisons between graphs and prose containing equivalent substantive information,
at several context sizes, could help distinguish an effect of structure from an effect
of summarization. Tasks could include finding facts and connecting information across
distant parts of the context. Both representation size and available context capacity
would need to be recorded.

## Questions for future evaluation

- What contribution comes from explicit relationships versus concise prose?
- Can a graph created by a larger model help a smaller model reason about the same
  material, compared with the original sources or a prose synthesis created by the
  larger model with comparable information and context budgets?
- Does highly structured context preserve reasoning performance as context size
  increases, compared with prose containing equivalent information?
- How much supporting detail belongs in the graph, and when is retrieval useful?
- Which structures emerge usefully across different resource types?
- When do explicit class and property definitions help reasoning, and how can they
  emerge without imposing unnecessary structure?
- Does pruning preserve, improve, or diminish the graph’s usefulness for reasoning?
- How can separately generated graphs be merged while preserving meaning, provenance,
  and unresolved differences, and does the combined structure help reasoning across
  resources?

These questions remain open. The current prompt expresses an intended purpose, not a
demonstrated optimization or improvement in reasoning.
