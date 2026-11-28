from collections import Counter
from itertools import product
import unittest

from homework_7.heapsort import heapsort
from homework_7.kth_minheap import kth_largest, kth_largest_heapq
from homework_7.makeheap import makeheap, makeheap_n_log_n


class MakeheapTests(unittest.TestCase):
    def check_heap(self, algorithm, nums):
        arr = list(nums)
        self.assertIs(algorithm(arr), arr)
        self.assertEqual(Counter(arr), Counter(nums))
        for child in range(1, len(arr)):
            self.assertLessEqual(arr[(child - 1) // 2], arr[child])

    def test_examples_and_boundaries(self):
        cases = (
            [], [3], [2, 1], [1, 2], [5, 5, 5, 5],
            [3, 2, 1, 5, 6, 4], [4, -1, 4, 2, 9, 4, 9, 7, 1, 8],
            list(range(25)), list(range(24, -1, -1)),
        )
        for algorithm in (makeheap_n_log_n, makeheap):
            for nums in cases:
                with self.subTest(algorithm=algorithm.__name__, nums=nums):
                    self.check_heap(algorithm, nums)

    def test_all_small_arrays(self):
        for size in range(7):
            for nums in product((-1, 0, 1), repeat=size):
                with self.subTest(nums=nums):
                    self.check_heap(makeheap_n_log_n, nums)
                    self.check_heap(makeheap, nums)


class KthLargestTests(unittest.TestCase):
    algorithms = (kth_largest, kth_largest_heapq)

    def test_examples_and_boundaries(self):
        cases = (
            ([3, 2, 1, 5, 6, 4], 2, 5),
            ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4),
            ([4, -1, 4, 2, 9, 4, 9, 7, 1, 8], 4, 7),
            ([-9, -4, -4, -7, 0, -2, -4], 4, -4),
            ([12, 4, 12, 8, 7, 12, 5], 3, 12),
            ([8, 1, 6, 2], 1, 8),
            ([8, 1, 6, 2], 4, 1),
            ([-2], 1, -2),
            ([3, 3, 3], 2, 3),
        )
        for algorithm in self.algorithms:
            for nums, k, expected in cases:
                with self.subTest(algorithm=algorithm.__name__, nums=nums, k=k):
                    arr = nums.copy()
                    self.assertEqual(algorithm(arr, k), expected)
                    self.assertEqual(arr, nums)

    def test_k_out_of_range(self):
        for algorithm in self.algorithms:
            for nums, k in (([], 1), ([2, 3], -1), ([2, 3], 0), ([2, 3], 3)):
                with self.subTest(algorithm=algorithm.__name__, nums=nums, k=k):
                    with self.assertRaises(ValueError):
                        algorithm(nums, k)

    def test_k_wrong_type(self):
        for algorithm in self.algorithms:
            for k in (True, 1.0, "1", None):
                with self.subTest(algorithm=algorithm.__name__, k=k):
                    with self.assertRaises(TypeError):
                        algorithm([2, 3], k)

    def test_all_ranks_on_small_arrays(self):
        for size in range(1, 7):
            for nums in product((-1, 0, 1), repeat=size):
                expected = sorted(nums, reverse=True)
                for k, value in enumerate(expected, start=1):
                    with self.subTest(nums=nums, k=k):
                        for algorithm in self.algorithms:
                            self.assertEqual(algorithm(nums, k), value)


class HeapsortTests(unittest.TestCase):
    def check_sort(self, nums):
        arr = list(nums)
        self.assertIs(heapsort(arr), arr)
        self.assertEqual(arr, sorted(nums))

    def test_examples_and_boundaries(self):
        cases = (
            [], [2], [2, 1], [1, 2], [2, 2, 2],
            [4, -1, 4, 2, 9, 4, 9, 7, 1, 8],
            list(range(33)), list(range(32, -1, -1)),
            [index % 23 - 11 for index in range(1024)],
        )
        for nums in cases:
            with self.subTest(nums=nums):
                self.check_sort(nums)

    def test_all_small_arrays(self):
        for size in range(7):
            for nums in product((-1, 0, 1), repeat=size):
                with self.subTest(nums=nums):
                    self.check_sort(nums)


if __name__ == "__main__":
    unittest.main()
