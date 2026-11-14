"""Общие операции слияния и трёхчастного разбиения."""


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


def partition_three_way(
    a: list[int], lo: int, hi: int, pivot: int
) -> tuple[int, int]:
    """Разбить включительный интервал [lo, hi] за O(hi-lo+1).

    Вернуть lt, gt: a[lo:lt] < pivot, a[lt:gt+1] == pivot,
    a[gt+1:hi+1] > pivot. Порядок внутри частей может изменяться.
    """
    lt = current = lo
    gt = hi
    while current <= gt:
        if a[current] < pivot:
            a[lt], a[current] = a[current], a[lt]
            lt += 1
            current += 1
        elif a[current] > pivot:
            a[current], a[gt] = a[gt], a[current]
            gt -= 1
            # Новый a[current] ещё не проверен, current не увеличиваем.
        else:
            current += 1
    return lt, gt
