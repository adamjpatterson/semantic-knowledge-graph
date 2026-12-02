# Source linking with emergent structure

December 1, 2026

These notes record our current decision on provenance: keep attribution flexible and
postpone enforcement. They are not additional construction instructions. See the
[graph reasoning working hypothesis](graph-reasoning.md).

## Meaning and provenance

A node need not link outside the graph to be meaningful. Its descriptions and
relationships within the graph may define its role completely. Vocabulary definitions,
groupings, and structural nodes can serve purposes internal to the graph.

Provenance concerns where a claim came from or how it was derived. A source attached
to a concept may provide adequate attribution when its description comes from one
resource. More precise attribution can be useful when individual claims have different
sources, sources disagree, dates matter, or the agent synthesizes an interpretation.
An arbitrary path through related concepts or a common membership node does not
establish that support.

## Flexible attribution

| Situation | Possible representation |
| --- | --- |
| A concept described by one resource | Link the concept to that resource |
| Several concepts supported by one document | Link through a shared source document node |
| A specific claim requiring separate attribution | Represent the claim and its supporting source explicitly |
| An interpretation synthesized from several resources | Identify its supporting sources and distinguish interpretation where useful |
| A vocabulary definition or organizational node | Define its meaning or role within the graph without requiring an external link |

These are options, not required categories or a prescribed provenance vocabulary.
Claim-level attribution adds triples and context cost; its precision need not be
required everywhere. A citation on a concept does not automatically establish support
for every statement about it.

RDF's statement-description vocabulary is one possible mechanism for precise
attribution. Describing a triple using `rdf:Statement`, `rdf:subject`, `rdf:predicate`,
and `rdf:object` does not itself assert that triple. The original statement must also
be asserted if that is intended. See [RDF reification](https://www.w3.org/TR/rdf11-mt/#reification).

## Current decision

Keep the construction prompt unchanged. Its existing guidance permits source links
and emergent structures, including claim-level attribution where useful.

Do not add a required provenance vocabulary, SHACL shapes, or dependencies at this
stage. We have not identified a sufficiently useful universal validation rule.

[RDF Schema](https://www.w3.org/TR/rdf-schema/) describes vocabulary;
[SHACL](https://www.w3.org/TR/shacl/) can check chosen structural conditions.
Requiring source links universally would constrain legitimate nodes without proving
that sources support the claims. Allowing an optional source property and checking
its form could be a narrower rule, but still requires agreement on which properties
and representations to recognize.

Neither check would prevent full-content embedding or establish factual correctness.
The instruction to model meaning and link to supporting detail serves a separate
purpose. Our validator currently does not run SHACL checks.

## Revisit through testing

Examine whether generated graphs preserve useful attribution, particularly when
sources conflict or support different claims about the same entity. Use synthetic
materials for shared experiments. Revisit enforcement if a recurring problem suggests
a specific, testable check that improves the result without prescribing domain
structure or requiring external links on every node.
