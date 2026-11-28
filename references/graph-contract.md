# Graph contract

## Representation

Use one RDF graph serialized in Turtle. Declare prefixes and local vocabulary
classes/properties in the same file. Reuse RDF/RDFS/OWL/XSD terms where appropriate;
no `owl:imports` should be required. Give the graph instance a different IRI from
its class (for example `kg:graph` versus `kg:KnowledgeGraph`). Do not claim an OWL
profile or entailments that have not been checked.

Use stable namespace-qualified identities for distinct kinds: an API operation,
a constant family, a constant member, a keyword, and a datatype may share a label
without being the same entity. A parameter belongs to one callable and has an
explicit one-based position; signatures are evidence, not proof of compilation.
Avoid blank nodes for identities that need to survive graph updates. Blank nodes
are fine for anonymous structures and are supported by the exporters.

Every local term used as subject, predicate, object, or datatype should have an
embedded definition. Resource connectivity is the undirected projection of
subject-object links **excluding literals**; sharing a string value must not
make unrelated resource components appear connected. Standard predicates are
edge labels, not extra nodes unless explicitly used as resources. A tiny graph
with one resource and literal facts is connected. Metadata links may connect the
schema, but should not substitute for relationships among domain entities.

## Evidence

A source node should identify the exact URL, document section, or supplied file
supporting a fact, along with an actual retrieval date or source date where
available. Date values must describe what happened, not a guessed “current” date.
A source URL is not a requirement to dereference it during reasoning.

Entity-level `source` links suffice where all facts have compatible evidence.
Use explicit claim nodes or standard RDF statement reification when assertions
on the same entity need different sources, confidence, contexts, or statuses.
Mark analyst-authored inferences and design choices. Paraphrase explanatory prose;
retain factual names, identifiers, types, signatures, and values without copying
entire manuals. Preserve documentation inconsistencies as issue nodes.

Unknown return types, argument defaults, or availability remain unknown. A dash
in a table is not automatically “required.” An enum family relation is not proof
that every member is permitted. Distinguish a documented default expression
from a context-dependent value; do not classify by substring matches (for example,
`SMALL` and `CALL` are not context-dependent merely because they contain “all”).

## Reasoning

Link rules to entities and contexts. Put conditions and consequences in separate
fields, and label natural-language rules as nonexecutable. An equivalence applies
only within its stated scope. Do not conflate `relatedTo`, `dependsOn`, subclassing,
identity, and equivalence. Record context and units for numeric comparisons.

Record known hazards, their consequences, and applicable mitigations. If examples
are generated, state whether they were authored, statically reviewed, compiled,
or run. Do not fabricate execution evidence.

## Structural checks versus semantic review

`validate_graph.py` reports triple/node/component counts, undefined local terms,
and import references. A disconnected graph or undefined local term fails when
that check applies. Imports generate a warning. The validator does not fetch
sources or imports, execute SPARQL from the graph, enforce a domain ontology,
count coverage against live documentation, or certify correctness.

Before delivery, also review API roles, ordered parameters, context restrictions,
contradictions, units, provenance, and whether meaningful domain paths exist.
Record actual coverage (including omissions) instead of using the number of
source links as a proxy for completeness.
