import io
import itertools
import math
import unittest
from contextlib import redirect_stdout

from homework_5.permutations import permutations


class PermutationsTests(unittest.TestCase):
    def test_three_elements_from_statement(self):
        self.assertEqual(permutations([1, 2, 3], trace=False), [
            [1, 2, 3], [1, 3, 2], [2, 1, 3],
            [2, 3, 1], [3, 1, 2], [3, 2, 1],
        ])

    def test_two_elements_from_statement(self):
        self.assertEqual(permutations([0, 1], trace=False), [[0, 1], [1, 0]])

    def test_single_element_from_statement(self):
        self.assertEqual(permutations([1], trace=False), [[1]])

    def test_empty_array(self):
        self.assertEqual(permutations([], trace=False), [[]])

    def test_repeated_values(self):
        self.assertEqual(permutations([1, 1, 2], trace=False),
                         [[1, 1, 2], [1, 2, 1], [2, 1, 1]])

    def test_all_values_equal(self):
        self.assertEqual(permutations([5, 5, 5, 5], trace=False), [[5, 5, 5, 5]])

    def test_negative_values_and_zero(self):
        nums = [-2, 0, 4]
        expected = set(itertools.permutations(nums))
        self.assertEqual({tuple(row) for row in permutations(nums, trace=False)}, expected)

    def test_input_order_is_preserved_for_choices(self):
        self.assertEqual(permutations([2, 1, 2], trace=False),
                         [[2, 2, 1], [2, 1, 2], [1, 2, 2]])

    def test_input_is_unchanged(self):
        nums = [3, 1, 2]
        original = nums.copy()
        permutations(nums, trace=False)
        self.assertEqual(nums, original)

    def test_result_lists_are_independent(self):
        nums = [1, 2]
        result = permutations(nums, trace=False)
        result[0][0] = 99
        self.assertEqual(result[1], [2, 1])
        self.assertEqual(nums, [1, 2])

    def test_repeated_invocations_do_not_share_state(self):
        first = permutations([1, 2], trace=False)
        self.assertEqual(permutations([3], trace=False), [[3]])
        self.assertEqual(permutations([1, 2], trace=False), first)

    def test_tracing_is_enabled_by_default(self):
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(permutations([1, 2]), [[1, 2], [2, 1]])
        self.assertEqual(output.getvalue().splitlines(), [
            "-> backtrack([])", "  -> backtrack([1])",
            "    -> backtrack([1, 2])", "    <- backtrack([1, 2]) = 1",
            "  <- backtrack([1]) = 1", "  -> backtrack([2])",
            "    -> backtrack([2, 1])", "    <- backtrack([2, 1]) = 1",
            "  <- backtrack([2]) = 1", "<- backtrack([]) = 2",
        ])

    def test_tracing_can_be_disabled(self):
        output = io.StringIO()
        with redirect_stdout(output):
            permutations([1, 2, 3], trace=False)
        self.assertEqual(output.getvalue(), "")

    def test_distinct_arrays_up_to_seven_elements(self):
        for size in range(8):
            nums = list(range(size))
            with self.subTest(size=size):
                result = permutations(nums, trace=False)
                self.assertEqual(len(result), math.factorial(size))
                self.assertEqual(len({tuple(row) for row in result}), len(result))
                self.assertTrue(all(sorted(row) == nums for row in result))

    def test_exhaustive_small_arrays_against_standard_library(self):
        # Проверяем все 364 массива длины 0..5 над алфавитом {-1, 0, 1}.
        for size in range(6):
            for nums in itertools.product((-1, 0, 1), repeat=size):
                with self.subTest(nums=nums):
                    result = permutations(nums, trace=False)
                    actual = {tuple(row) for row in result}
                    self.assertEqual(actual, set(itertools.permutations(nums)))
                    self.assertEqual(len(result), len(actual))


if __name__ == "__main__":
    unittest.main()
