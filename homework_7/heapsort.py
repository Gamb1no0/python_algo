"""Пирамидальная сортировка по возрастанию."""


def _sift_down_max(arr, root, size):
    """Восстановить максимальную кучу в префиксе длины size."""
    child = 2 * root + 1
    while child < size:
        right = child + 1
        if right < size and arr[child] < arr[right]:
            child = right
        if not arr[root] < arr[child]:
            break
        arr[root], arr[child] = arr[child], arr[root]
        root = child
        child = 2 * root + 1


def heapsort(arr):
    """Отсортировать список на месте и вернуть тот же список."""
    for root in range(len(arr) // 2 - 1, -1, -1):
        _sift_down_max(arr, root, len(arr))

    for end in range(len(arr) - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        _sift_down_max(arr, 0, end)
    return arr
