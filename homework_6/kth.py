"""K-th: k-й наибольший элемент с учётом повторений, без сортировки и куч."""

from collections.abc import Iterable
from random import Random

from _common import partition_three_way


def kth_largest(nums: Iterable[int], k: int, *, seed: int | None = None) -> int:
    """Итеративный randomized quickselect. Исходные данные не изменяются.

    k отсчитывается от 1: k=1 означает максимум. seed нужен только
    для воспроизводимых примеров и тестов; по умолчанию pivot случаен.
    """
    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError("k must be an integer (not bool)")
    a = list(nums)
    n = len(a)
    if not 1 <= k <= n:
        raise ValueError("k must satisfy 1 <= k <= len(nums)")

    target = n - k  # Индекс искомого элемента в возрастающем порядке.
    lo, hi = 0, n - 1
    rng = Random(seed)

    while lo <= hi:
        pivot = a[rng.randrange(lo, hi + 1)]
        lt, gt = partition_three_way(a, lo, hi, pivot)
        if target < lt:
            hi = lt - 1
        elif target > gt:
            lo = gt + 1
        else:
            return a[target]

    raise AssertionError("Unreachable for valid k and integer data")


if __name__ == "__main__":
    examples = [([3, 2, 1, 5, 6, 4], 2), ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4)]
    for source, k in examples:
        print(f"nums={source}, k={k} -> {kth_largest(source, k, seed=42)}")
