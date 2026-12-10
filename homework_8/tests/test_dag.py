import unittest

from dag import analyze_digraph


class DirectedGraphTests(unittest.TestCase):
    def assert_topological_order(self, graph):
        cycle, order = analyze_digraph(graph)
        self.assertIsNone(cycle)
        self.assertIsNotNone(order)
        vertices = set(graph)
        for neighbors in graph.values():
            vertices.update(neighbors)
        self.assertCountEqual(order, vertices)

        positions = {vertex: index for index, vertex in enumerate(order)}
        for vertex, neighbors in graph.items():
            for neighbor in neighbors:
                self.assertLess(positions[vertex], positions[neighbor])

    def assert_cycle(self, graph):
        cycle, order = analyze_digraph(graph)
        self.assertIsNone(order)
        self.assertIsNotNone(cycle)
        self.assertGreaterEqual(len(cycle), 2)
        self.assertEqual(cycle[0], cycle[-1])
        self.assertEqual(len(set(cycle[:-1])), len(cycle) - 1)
        for vertex, neighbor in zip(cycle, cycle[1:]):
            self.assertIn(neighbor, graph[vertex])

    def test_empty_graph(self):
        self.assertEqual(analyze_digraph({}), (None, []))

    def test_single_vertex(self):
        self.assertEqual(analyze_digraph({"A": []}), (None, ["A"]))

    def test_dag_with_shared_descendants_and_a_sink_missing_as_key(self):
        graph = {
            "A": ["B", "C"],
            "B": ["D"],
            "C": ["D"],
            "D": ["E"],
            "F": ["C"],
        }
        self.assert_topological_order(graph)

    def test_disconnected_dag_with_duplicate_edges(self):
        graph = {1: [2, 2], 3: [4], 4: [], 5: []}
        self.assert_topological_order(graph)

    def test_self_loop(self):
        self.assertEqual(analyze_digraph({"A": ["A"]}), (["A", "A"], None))

    def test_two_vertex_cycle(self):
        self.assert_cycle({1: [2], 2: [1]})

    def test_cycle_excludes_the_path_leading_to_it(self):
        graph = {
            "A": ["B", "C"],
            "B": ["D"],
            "C": ["D"],
            "D": ["E"],
            "E": ["B"],
            "F": ["C"],
        }
        self.assertEqual(analyze_digraph(graph), (["B", "D", "E", "B"], None))

    def test_cycle_in_a_later_component(self):
        self.assert_cycle({1: [2], 2: [], 3: [4], 4: [5], 5: [3]})

    def test_one_cycle_is_enough(self):
        self.assert_cycle({1: [2], 2: [1, 3], 3: [2]})

    def test_long_chain(self):
        size = 3_000
        graph = {vertex: [vertex + 1] for vertex in range(size - 1)}
        self.assertEqual(analyze_digraph(graph), (None, list(range(size))))
