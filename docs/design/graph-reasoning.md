# Graph reasoning: working hypothesis and considerations

Status: working hypothesis, November 29, 2026. These notes guide discussion and
future evaluation; they are not additional instructions for graph construction.

## Hypothesis

An explicit graph of key concepts and meaningful relationships, with concise
descriptions and access to supporting sources, may support reasoning by a large
language model without placing every source detail in context. The structure
itself may be useful both for reasoning and for finding relevant detail.

Source links do not include the linked contents in context. The graph must carry
enough meaning to interpret its concepts and relationships; further detail
requires retrieval from accessible sources. Sources can be local files,
document passages, or URLs.

The graph’s organization should emerge from the material. Rules, timelines,
examples, and hierarchies may be useful where the resource supports them;
requiring them universally could manufacture structure or obscure meaning.

## Considerations

| Consideration | Applicability across resources | Current treatment |
| --- | --- | --- |
| Explicit relationships | Broad; central to the hypothesis | Keep in the construction prompt |
| Concise descriptions | Broad; make concepts and relationships interpretable | Keep in the construction prompt |
| Supporting sources | Broad, when available | Link to supporting detail; sources need not be online |
| Vocabulary definitions | Useful when a term or relationship has unclear meaning | Consider brief definitions where needed without requiring a fixed ontology |
| Rules and constraints | Relevant to APIs, procedures, policies, and other materials that express them | Include when supported by the resource |
| Coverage | Broad concern; completeness depends on scope and resource size | Preserve requested scope without assuming exhaustive representation |
| Uncertainty and conflicting evidence | Relevant when sources are incomplete or disagree | Preserve meaningful qualifications |
| Connectivity | Requested structural property | Validate connectivity while examining whether links convey useful meaning |

A graph can pass connectivity checks through a common membership node without
expressing useful relationships among its concepts. Structural validation alone
does not establish semantic usefulness, source accuracy, or reasoning quality.

## Questions for future evaluation

- What contribution comes from explicit relationships versus concise prose?
- How much supporting detail belongs in the graph, and when is retrieval useful?
- Which structures emerge usefully across different resource types?

These questions remain open. The current prompt expresses an intended purpose,
not a demonstrated optimization or improvement in reasoning.
