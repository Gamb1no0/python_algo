"""Compare: рекурсивные mergesort и quicksort с замером времени."""

from collections.abc import Iterable

from _common import merge_ranges, partition_three_way
from timing import timed


@timed
def merge_sort_recursive(nums: Iterable[int]) -> list[int]:
    """Вернуть новый отсортированный список; исходный не изменять."""
    a = list(nums)
    buffer = [0] * len(a)

    def sort(lo: int, hi: int) -> None:
        if hi - lo <= 1:
            return
        mid = (lo + hi) // 2
        sort(lo, mid)
        sort(mid, hi)
        merge_ranges(a, buffer, lo, mid, hi)

    sort(0, len(a))
    return a


@timed
def quick_sort_recursive(nums: Iterable[int]) -> list[int]:
    """Quicksort с последним элементом в роли pivot и стеком O(log n).

    Меньшая часть сортируется рекурсивно, большая — следующим оборотом
    цикла. Это устранение хвостовой рекурсии: рекурсивный вызов остаётся,
    но глубина стека не становится линейной на неудачном входе.
    """
    a = list(nums)

    def sort(lo: int, hi: int) -> None:
        while lo < hi:
            lt, gt = partition_three_way(a, lo, hi, a[hi])
            if lt - lo < hi - gt:
                if lo < lt - 1:
                    sort(lo, lt - 1)
                lo = gt + 1
            else:
                if gt + 1 < hi:
                    sort(gt + 1, hi)
                hi = lt - 1

    sort(0, len(a) - 1)
    return a


if __name__ == "__main__":
    source = [7, 2, 9, 4, 2, 8, 1, 5]
    for algorithm in (merge_sort_recursive, quick_sort_recursive):
        result = algorithm(source)
        print(f"{algorithm.__name__}: {result}")
        print(f"Time: {algorithm.last_elapsed:.9f} s")
