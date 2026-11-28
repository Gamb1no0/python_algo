"""Поиск k-го наибольшего элемента через минимальную кучу размера k."""

from .makeheap import _sift_down_min, makeheap


def _first_k(nums, k):
    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError("k должно быть целым числом")
    if not 1 <= k <= len(nums):
        raise ValueError("k должно быть от 1 до длины массива")
    return [nums[index] for index in range(k)]


def kth_largest(nums, k):
    """Вернуть k-й наибольший элемент с помощью собственной кучи."""
    heap = makeheap(_first_k(nums, k))
    for index in range(k, len(nums)):
        value = nums[index]
        if heap[0] < value:
            heap[0] = value
            _sift_down_min(heap, 0)
    return heap[0]


def kth_largest_heapq(nums, k):
    """Вернуть k-й наибольший элемент с помощью heapq."""
    from heapq import heapify, heapreplace

    heap = _first_k(nums, k)
    heapify(heap)
    for index in range(k, len(nums)):
        value = nums[index]
        if heap[0] < value:
            heapreplace(heap, value)
    return heap[0]
