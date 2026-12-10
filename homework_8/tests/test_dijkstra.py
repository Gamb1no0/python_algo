import unittest
from math import inf, nan

from dijkstra import dijkstra


class DijkstraTests(unittest.TestCase):
    def test_shorter_routes_discovered_later(self):
        graph = {
            "A": [("B", 6), ("C", 2)],
            "B": [("D", 2), ("E", 5)],
            "C": [("B", 1), ("D", 5)],
            "D": [("E", 1)],
            "E": [],
            "F": [],
        }
        self.assertEqual(
            dijkstra(graph, "A"),
            {"A": 0, "B": 3, "C": 2, "D": 5, "E": 6, "F": inf},
        )

    def test_single_vertex(self):
        self.assertEqual(dijkstra({"A": []}, "A"), {"A": 0})

    def test_zero_weight_cycles_loops_and_parallel_edges(self):
        graph = {
            "A": [("A", 0), ("B", 7), ("B", 0)],
            "B": [("A", 0), ("C", 2)],
        }
        self.assertEqual(dijkstra(graph, "A"), {"A": 0, "B": 0, "C": 2})

    def test_tied_distances_with_incomparable_vertex_labels(self):
        graph = {"start": [(1, 2), ("end", 2)], 1: [("end", 0)]}
        self.assertEqual(dijkstra(graph, "start"), {"start": 0, 1: 2, "end": 2})

    def test_source_can_be_present_only_as_a_neighbor(self):
        self.assertEqual(dijkstra({"A": [("B", 1)]}, "B"), {"A": inf, "B": 0})

    def test_undirected_graph_with_fractional_weights(self):
        graph = {
            "A": [("B", 1.5), ("C", 8)],
            "B": [("A", 1.5), ("C", 0.25)],
            "C": [("A", 8), ("B", 0.25)],
        }
        self.assertEqual(dijkstra(graph, "C"), {"A": 1.75, "B": 0.25, "C": 0})

    def test_large_integer_weights_keep_their_precision(self):
        weight = 10**400
        graph = {"A": [("B", weight)], "B": [("C", 1)]}
        self.assertEqual(dijkstra(graph, "A"), {"A": 0, "B": weight, "C": weight + 1})

    def test_absent_source_is_rejected(self):
        for graph in ({}, {"A": []}):
            with self.subTest(graph=graph):
                with self.assertRaises(KeyError):
                    dijkstra(graph, "B")

    def test_invalid_weight_even_in_unreachable_part(self):
        for weight in (-1, -0.5, inf, -inf, nan, "2"):
            with self.subTest(weight=weight):
                graph = {"A": [], "B": [("C", weight)]}
                with self.assertRaises(ValueError):
                    dijkstra(graph, "A")
