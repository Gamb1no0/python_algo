import random
import unittest

from homework_5.AVL import AVL


class AVLTests(unittest.TestCase):
    def assert_valid(self, tree, expected):
        """Независимо пересчитать высоты и проверить ВСЕ узлы дерева."""
        seen = set()

        def visit(node, lower=None, upper=None):
            if node is None:
                return 0
            self.assertNotIn(id(node), seen, "Цикл или узел с двумя родителями")
            seen.add(id(node))
            if lower is not None:
                self.assertGreater(node.key, lower)
            if upper is not None:
                self.assertLess(node.key, upper)
            left_height = visit(node.left, lower, node.key)
            right_height = visit(node.right, node.key, upper)
            self.assertLessEqual(abs(left_height - right_height), 1)
            height = 1 + max(left_height, right_height)
            self.assertEqual(node.height, height)
            return height

        visit(tree.root)
        self.assertEqual(tree.inorder(), sorted(expected))
        self.assertEqual(len(tree), len(expected))
        self.assertEqual(len(seen), len(expected))

    def test_empty_tree(self):
        tree = AVL()
        self.assertIsNone(tree.root)
        self.assertFalse(tree.search(1))
        self.assertFalse(tree.delete(1))
        self.assert_valid(tree, set())

    def test_single_node(self):
        tree = AVL()
        self.assertTrue(tree.insert(7))
        self.assertTrue(tree.search(7))
        self.assertEqual(tree.root.height, 1)
        self.assert_valid(tree, {7})

    def test_initialization_from_iterable(self):
        tree = AVL(value for value in [4, 1, 7, 2, 4])
        self.assert_valid(tree, {1, 2, 4, 7})

    def test_duplicate_insertion(self):
        tree = AVL([10, 5, 15])
        before = tree.format_tree()
        self.assertFalse(tree.insert(5))
        self.assertEqual(tree.format_tree(), before)
        self.assert_valid(tree, {5, 10, 15})

    def test_all_four_insertion_rotation_cases(self):
        cases = {"LL": [30, 20, 10], "RR": [10, 20, 30],
                 "LR": [30, 10, 20], "RL": [10, 30, 20]}
        for name, values in cases.items():
            with self.subTest(rotation=name):
                tree = AVL()
                expected = set()
                for value in values:
                    self.assertTrue(tree.insert(value))
                    expected.add(value)
                    self.assert_valid(tree, expected)
                self.assertEqual(tree.root.key, 20)
                self.assertEqual(tree.root.left.key, 10)
                self.assertEqual(tree.root.right.key, 30)

    def test_sorted_insertion(self):
        tree = AVL()
        for value in range(150):
            tree.insert(value)
            self.assert_valid(tree, set(range(value + 1)))

    def test_reverse_sorted_insertion(self):
        tree = AVL()
        expected = set()
        for value in range(149, -1, -1):
            tree.insert(value)
            expected.add(value)
            self.assert_valid(tree, expected)

    def test_search_present_and_absent_keys(self):
        values = {20, 10, 30, 5, 15, 25, 35}
        tree = AVL(values)
        before = tree.format_tree()
        for value in range(41):
            self.assertEqual(tree.search(value), value in values)
        self.assertEqual(tree.format_tree(), before)
        self.assert_valid(tree, values)

    def test_delete_leaf(self):
        tree = AVL([20, 10, 30])
        self.assertTrue(tree.delete(10))
        self.assert_valid(tree, {20, 30})

    def test_delete_node_with_one_child(self):
        tree = AVL([20, 10, 30, 25])
        self.assertTrue(tree.delete(30))
        self.assert_valid(tree, {10, 20, 25})

    def test_delete_node_with_two_children(self):
        values = {20, 10, 30, 5, 15, 25, 35}
        tree = AVL([20, 10, 30, 5, 15, 25, 35])
        self.assertTrue(tree.delete(20))
        self.assertFalse(tree.search(20))
        self.assert_valid(tree, values - {20})

    def test_successor_with_right_child(self):
        values = [40, 20, 60, 10, 30, 50, 70, 55]
        tree = AVL(values)
        self.assertTrue(tree.delete(40))
        self.assertEqual(tree.root.key, 50)
        self.assert_valid(tree, set(values) - {40})

    def test_delete_only_node(self):
        tree = AVL([1])
        self.assertTrue(tree.delete(1))
        self.assertIsNone(tree.root)
        self.assertFalse(tree.delete(1))
        self.assert_valid(tree, set())

    def test_delete_root_with_one_child(self):
        for values in ([2, 1], [1, 2]):
            with self.subTest(values=values):
                tree = AVL(values)
                self.assertTrue(tree.delete(values[0]))
                self.assertEqual(tree.root.key, values[1])
                self.assert_valid(tree, {values[1]})

    def test_delete_absent_key(self):
        tree = AVL([2, 1, 3])
        before = tree.format_tree()
        self.assertFalse(tree.delete(99))
        self.assertEqual(tree.format_tree(), before)
        self.assert_valid(tree, {1, 2, 3})

    def test_all_four_deletion_rotation_cases(self):
        cases = [
            ("LL", [30, 20, 40, 10, 25], 40, 20),
            ("RR", [20, 10, 30, 25, 40], 10, 30),
            ("LR", [30, 10, 40, 20], 40, 20),
            ("RL", [10, 0, 30, 20], 0, 20),
        ]
        for name, values, deleted, root in cases:
            with self.subTest(rotation=name):
                tree = AVL(values)
                self.assertTrue(tree.delete(deleted))
                self.assertEqual(tree.root.key, root)
                self.assert_valid(tree, set(values) - {deleted})

    def test_delete_all_keys_in_shuffled_order(self):
        values = list(range(100))
        tree = AVL(values)
        random.Random(17).shuffle(values)
        expected = set(values)
        for value in values:
            self.assertTrue(tree.delete(value))
            expected.remove(value)
            self.assert_valid(tree, expected)
        self.assertIsNone(tree.root)

    def test_negative_zero_and_large_keys(self):
        values = {-(10 ** 30), -7, 0, 9, 10 ** 30}
        tree = AVL(values)
        for value in values:
            self.assertTrue(tree.search(value))
        self.assert_valid(tree, values)

    def test_inorder_result_is_independent(self):
        tree = AVL([2, 1, 3])
        result = tree.inorder()
        result.clear()
        self.assert_valid(tree, {1, 2, 3})

    def test_format_tree_shows_structure(self):
        self.assertEqual(AVL().format_tree(), "(empty)")
        self.assertEqual(AVL([2, 1, 3]).format_tree(),
                         "ROOT: 2 [h=2, bf=0]\n"
                         "|-- L: 1 [h=1, bf=0]\n"
                         "`-- R: 3 [h=1, bf=0]")
        self.assertIn("R: 2", AVL([1, 2]).format_tree())

    def test_random_operations_against_set(self):
        # 3000 операций с фиксированными seed: тест воспроизводим.
        for seed in (5, 42, 2026):
            rng = random.Random(seed)
            tree = AVL()
            expected = set()
            for step in range(1000):
                key = rng.randrange(-100, 101)
                operation = rng.choice(("insert", "delete", "search"))
                with self.subTest(seed=seed, step=step, operation=operation, key=key):
                    if operation == "insert":
                        self.assertEqual(tree.insert(key), key not in expected)
                        expected.add(key)
                    elif operation == "delete":
                        self.assertEqual(tree.delete(key), key in expected)
                        expected.discard(key)
                    else:
                        self.assertEqual(tree.search(key), key in expected)
                    self.assert_valid(tree, expected)


if __name__ == "__main__":
    unittest.main()
