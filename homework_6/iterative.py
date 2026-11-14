"""Iterative: mergesort снизу вверх и quicksort с явным стеком."""

from collections.abc import Iterable

from _common import merge_ranges, partition_three_way


def merge_sort_iterative(nums: Iterable[int]) -> list[int]:
    """Сливать блоки длины 1, 2, 4, 8, ... без рекурсии."""
    a = list(nums)
    n = len(a)
    buffer = [0] * n
    width = 1
    while width < n:
        for lo in range(0, n, 2 * width):
            mid = min(lo + width, n)
            hi = min(lo + 2 * width, n)
            merge_ranges(a, buffer, lo, mid, hi)
        width *= 2
    return a


def quick_sort_iterative(nums: Iterable[int]) -> list[int]:
    """Quicksort без рекурсии; число отложенных интервалов O(log n)."""
    a = list(nums)
    stack = [(0, len(a) - 1)] if len(a) > 1 else []

    while stack:
        lo, hi = stack.pop()
        while lo < hi:
            lt, gt = partition_three_way(a, lo, hi, a[hi])
            # Большую часть откладываем, меньшую обрабатываем сразу.
            if lt - lo < hi - gt:
                if gt + 1 < hi:
                    stack.append((gt + 1, hi))
                hi = lt - 1
            else:
                if lo < lt - 1:
                    stack.append((lo, lt - 1))
                lo = gt + 1
    return a


if __name__ == "__main__":
    source = [7, 2, 9, 4, 2, 8, 1, 5]
    for algorithm in (merge_sort_iterative, quick_sort_iterative):
        print(f"{algorithm.__name__}: {algorithm(source)}")
