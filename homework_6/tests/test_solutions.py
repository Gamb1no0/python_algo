"""Запуск из корня архива: python -m unittest discover -s tests -v."""

from collections import Counter
from itertools import product
from random import Random
import unittest
from unittest.mock import patch

from _common import partition_three_way
from compare import merge_sort_recursive, quick_sort_recursive
from iterative import merge_sort_iterative, quick_sort_iterative
from kth import kth_largest
from timing import timed


SORTS = (
    merge_sort_recursive,
    quick_sort_recursive,
    merge_sort_iterative,
    quick_sort_iterative,
)


class SortingTests(unittest.TestCase):
    def check_sort(self, algorithm, data):
        original = data.copy()
        actual = algorithm(data)
        self.assertEqual(actual, sorted(data))
        self.assertEqual(data, original)
        self.assertIsNot(actual, data)

    def test_typical_and_boundary_cases(self):
        cases = [
            [], [1], [2, 1], [1, 2], [1, 1],
            [3, 1, 2, 3, 0, -1], [7, 2, 9, 4, 2, 8, 1, 5],
            [0, -5, 3, -5, 9, 0, -1], [8] * 30,
            list(range(31)), list(range(31, -1, -1)),
            [10**100, -10**100, 0, 1, -1],
        ]
        for algorithm in SORTS:
            for data in cases:
                with self.subTest(algorithm=algorithm.__name__, data=data):
                    self.check_sort(algorithm, data)

    def test_exhaustive_small_arrays(self):
        # Все 1 + 3 + ... + 3**6 = 1093 массива над {-1, 0, 1}.
        for size in range(7):
            for values in product((-1, 0, 1), repeat=size):
                for algorithm in SORTS:
                    with self.subTest(algorithm=algorithm.__name__, values=values):
                        self.check_sort(algorithm, list(values))

    def test_random_arrays_and_uneven_lengths(self):
        rng = Random(2026)
        for size in (3, 5, 7, 9, 15, 16, 17, 63, 64, 65, 127, 250, 511):
            for _ in range(4):
                data = [rng.randrange(-100, 101) for _ in range(size)]
                for algorithm in SORTS:
                    with self.subTest(algorithm=algorithm.__name__, size=size):
                        self.check_sort(algorithm, data)

    def test_long_sorted_input_without_recursion_error(self):
        # Сильно несбалансированные разбиения; n выше обычного лимита рекурсии.
        for algorithm in SORTS:
            with self.subTest(algorithm=algorithm.__name__):
                self.check_sort(algorithm, list(range(1_600)))

    def test_large_equal_input(self):
        for algorithm in SORTS:
            with self.subTest(algorithm=algorithm.__name__):
                self.check_sort(algorithm, [4] * 5_000)

    def test_iterable_input(self):
        for algorithm in SORTS:
            self.assertEqual(algorithm(x for x in [4, 1, 3, 1]), [1, 1, 3, 4])

    def test_merge_sort_stability(self):
        class TaggedInt(int):
            def __new__(cls, value, tag):
                obj = int.__new__(cls, value)
                obj.tag = tag
                return obj

        data = [TaggedInt(2, "a"), TaggedInt(1, "b"), TaggedInt(2, "c"),
                TaggedInt(1, "d"), TaggedInt(2, "e")]
        for algorithm in (merge_sort_recursive, merge_sort_iterative):
            result = algorithm(data)
            self.assertEqual([x.tag for x in result], ["b", "d", "a", "c", "e"])


class QuickselectTests(unittest.TestCase):
    def test_examples_from_problem(self):
        self.assertEqual(kth_largest([3, 2, 1, 5, 6, 4], 2, seed=42), 5)
        self.assertEqual(kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, seed=42), 4)

    def test_boundaries_duplicates_and_negatives(self):
        cases = [
            ([42], 1, 42), ([2, 1], 1, 2), ([2, 1], 2, 1),
            ([5] * 50, 25, 5), ([5, 5, 4], 2, 5),
            ([-8, -2, -5, -2], 3, -5),
            ([0, -1, 4, 4, 10], 1, 10), ([0, -1, 4, 4, 10], 5, -1),
            ([10**100, -10**100, 0], 2, 0),
        ]
        for data, k, expected in cases:
            with self.subTest(data=data, k=k):
                self.assertEqual(kth_largest(data, k, seed=42), expected)

    def test_exhaustive_small_arrays_all_k(self):
        for size in range(1, 6):
            for values in product((-1, 0, 1), repeat=size):
                expected = sorted(values, reverse=True)  # Только тестовый эталон.
                for k in range(1, size + 1):
                    with self.subTest(values=values, k=k):
                        self.assertEqual(kth_largest(values, k, seed=42), expected[k - 1])

    def test_random_arrays_all_k_and_different_pivots(self):
        rng = Random(2026)
        for size in (1, 2, 5, 17, 64, 127):
            data = [rng.randrange(-30, 31) for _ in range(size)]
            expected = sorted(data, reverse=True)
            for seed in (0, 1, 7, 42):
                for k in range(1, size + 1):
                    with self.subTest(size=size, seed=seed, k=k):
                        self.assertEqual(kth_largest(data, k, seed=seed), expected[k - 1])

    def test_sorted_and_reversed_arrays(self):
        for data in (list(range(5_000)), list(range(4_999, -1, -1))):
            for k in (1, 2_500, 5_000):
                self.assertEqual(kth_largest(data, k, seed=42), 5_000 - k)

    def test_input_unchanged(self):
        data = [3, 2, 3, 1, 2, 4, 5, 5, 6]
        before = data.copy()
        self.assertEqual(kth_largest(data, 4, seed=42), 4)
        self.assertEqual(data, before)

    def test_iterable_input(self):
        self.assertEqual(kth_largest((x for x in [3, 1, 2]), 2, seed=42), 2)

    def test_default_random_pivot(self):
        for _ in range(5):
            self.assertEqual(kth_largest([3, 1, 4, 2], 2), 3)

    def test_invalid_k(self):
        for data, k in (([], 1), ([], 0), ([1], 0), ([1], -1), ([1, 2], 3)):
            with self.subTest(data=data, k=k), self.assertRaises(ValueError):
                kth_largest(data, k)
        for k in (1.0, "1", None, True, False):
            with self.subTest(k=k), self.assertRaises(TypeError):
                kth_largest([1, 2], k)


class PartitionTests(unittest.TestCase):
    def test_partition_invariants_and_outside_range(self):
        rng = Random(2026)
        for size in range(1, 45):
            values = [rng.randrange(-5, 6) for _ in range(size)]
            a = [999] + values + [-999]
            pivot = values[rng.randrange(size)]
            lt, gt = partition_three_way(a, 1, size, pivot)
            self.assertTrue(1 <= lt <= gt <= size)
            self.assertTrue(all(x < pivot for x in a[1:lt]))
            self.assertTrue(all(x == pivot for x in a[lt:gt + 1]))
            self.assertTrue(all(x > pivot for x in a[gt + 1:size + 1]))
            self.assertEqual(Counter(a[1:size + 1]), Counter(values))
            self.assertEqual((a[0], a[-1]), (999, -999))


class TimingTests(unittest.TestCase):
    def test_value_arguments_and_metadata_preserved(self):
        @timed
        def add(a, b=0):
            """Add numbers."""
            return a + b

        self.assertIsNone(add.last_elapsed)
        with patch("timing.perf_counter", side_effect=[10.0, 10.125]):
            self.assertEqual(add(3, b=4), 7)
        self.assertEqual(add.last_elapsed, 0.125)
        self.assertEqual(add.__name__, "add")
        self.assertEqual(add.__doc__, "Add numbers.")
        self.assertEqual(add.__wrapped__(1, 2), 3)

    def test_exception_preserved_and_timed(self):
        @timed
        def fail():
            raise ValueError("example")

        with patch("timing.perf_counter", side_effect=[2.0, 2.5]):
            with self.assertRaisesRegex(ValueError, "example"):
                fail()
        self.assertEqual(fail.last_elapsed, 0.5)

    def test_each_call_replaces_previous_measurement(self):
        @timed
        def identity(value):
            return value

        with patch("timing.perf_counter", side_effect=[1.0, 1.25, 3.0, 3.5]):
            self.assertEqual(identity("first"), "first")
            self.assertEqual(identity.last_elapsed, 0.25)
            self.assertEqual(identity(None), None)
            self.assertEqual(identity.last_elapsed, 0.5)


if __name__ == "__main__":
    unittest.main()
