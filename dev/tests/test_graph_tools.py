"""Regression checks for SKG validation and lexical Turtle loading."""
from pathlib import Path
import tempfile
import unittest
from rdflib import Graph, Literal, Namespace, URIRef, XSD

from skill_checks import ROOT
import sys
sys.path.insert(0, str(ROOT / 'skills/semantic-knowledge-graph-codex/scripts'))
from graph_io import load_graph, load_graphs
from validate_graph import validate

FIXTURE = ROOT / 'dev/tests/fixtures/queue.ttl'
NS = 'urn:example:queue:'

class GraphToolsTests(unittest.TestCase):
    def test_connected_and_defined_fixture(self):
        graph = load_graph(FIXTURE)
        report = validate(graph, [NS])
        self.assertTrue(report['valid'], report)
        self.assertEqual(report['resource_components'], 1)
        self.assertEqual(report['triples'], len(graph))

    def test_shared_literal_does_not_connect_resources(self):
        graph = Graph().parse(data='@prefix e: <urn:e:> . e:a e:p "same" . e:b e:p "same" .', format='turtle')
        self.assertEqual(validate(graph)['resource_components'], 2)

    def test_missing_local_definitions_include_predicate_and_datatype(self):
        graph = load_graph(FIXTURE)
        q = Namespace(NS)
        graph.add((q.Queue, q.undefinedProperty, Literal('value', datatype=q.undefinedType)))
        report = validate(graph, [NS])
        self.assertEqual(set(report['undefined_local_terms']), {str(q.undefinedProperty), str(q.undefinedType)})

    def test_empty_graph_fails_validation(self):
        self.assertFalse(validate(Graph())['valid'])

    def test_distinct_literal_spellings_and_blank_nodes(self):
        with tempfile.TemporaryDirectory() as temp:
            paths = [Path(temp) / name for name in ('a.ttl', 'b.ttl')]
            for path in paths:
                path.write_text('<urn:root> <urn:child> _:same . _:same <urn:value> 01, +1 .')
            graph = load_graphs(paths)
            children = set(graph.objects(URIRef('urn:root'), URIRef('urn:child')))
            self.assertEqual(len(children), 2)
            expected = {Literal(x, datatype=XSD.integer, normalize=False) for x in ('01', '+1')}
            for child in children:
                self.assertEqual(set(graph.objects(child, URIRef('urn:value'))), expected)
            self.assertEqual(len(graph), 6)

    def test_imports_reported_without_dereferencing(self):
        graph = Graph().parse(data='@prefix owl: <http://www.w3.org/2002/07/owl#> . <urn:root> owl:imports <https://does-not-exist.invalid/import.ttl> .', format='turtle')
        report = validate(graph)
        self.assertTrue(report['valid'])
        self.assertEqual(len(report['imports']), 1)

if __name__ == '__main__':
    unittest.main()
