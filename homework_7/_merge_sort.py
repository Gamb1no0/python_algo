"""Функции слияния из homework_6 для сравнения производительности."""

from collections.abc import Iterable


def merge_ranges(a: list[int], buffer: list[int], lo: int, mid: int, hi: int) -> None:
    """Слить отсортированные a[lo:mid] и a[mid:hi] в том же массиве.

    Интервалы полуоткрытые; buffer выделяется один раз на всю сортировку.
    Срезы в вычислениях не создаются.
    """
    left, right = lo, mid
    for out in range(lo, hi):
        if left < mid and (right >= hi or a[left] <= a[right]):
            buffer[out] = a[left]
            left += 1
        else:
            buffer[out] = a[right]
            right += 1
    for out in range(lo, hi):
        a[out] = buffer[out]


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
