import unittest

from graph import connected_components


class ConnectedComponentsTests(unittest.TestCase):
    def test_empty_graph(self):
        self.assertEqual(connected_components({}), [])

    def test_isolated_vertices(self):
        self.assertEqual(connected_components({1: [], 2: [], 3: []}), [[1], [2], [3]])

    def test_connected_graph_with_cycle(self):
        graph = {1: [2, 3], 2: [1, 3], 3: [1, 2]}
        self.assertEqual(connected_components(graph), [[1, 2, 3]])

    def test_components_of_different_sizes(self):
        graph = {
            "A": ["B", "C"],
            "B": ["D"],
            "C": ["D"],
            "D": [],
            "E": [],
            "F": ["G"],
        }
        self.assertEqual(
            connected_components(graph),
            [["A", "B", "C", "D"], ["E"], ["F", "G"]],
        )

    def test_one_sided_edges_pointing_to_an_earlier_vertex(self):
        graph = {"A": [], "B": ["A"], "C": ["B"]}
        self.assertEqual(connected_components(graph), [["A", "B", "C"]])

    def test_loops_and_duplicate_edges(self):
        graph = {1: [1, 2, 2], 2: [1, 2], 3: [3]}
        self.assertEqual(connected_components(graph), [[1, 2], [3]])

    def test_input_adjacency_lists_are_preserved(self):
        graph = {1: [2], 2: []}
        connected_components(graph)
        self.assertEqual(graph, {1: [2], 2: []})

    def test_long_chain(self):
        size = 3_000
        graph = {vertex: [vertex + 1] for vertex in range(size - 1)}
        self.assertEqual(connected_components(graph), [list(range(size))])
