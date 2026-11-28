"""Два способа построить минимальную двоичную кучу на месте."""


def makeheap_n_log_n(arr):
    """Расширить кучу по одному элементу и вернуть исходный список."""
    for index in range(1, len(arr)):
        child = index
        while child > 0:
            parent = (child - 1) // 2
            if not arr[child] < arr[parent]:
                break
            arr[child], arr[parent] = arr[parent], arr[child]
            child = parent
    return arr


def _sift_down_min(arr, root):
    """Просеять элемент вниз, если оба дочерних поддерева уже кучи."""
    size = len(arr)
    child = 2 * root + 1
    while child < size:
        right = child + 1
        if right < size and arr[right] < arr[child]:
            child = right
        if not arr[child] < arr[root]:
            break
        arr[root], arr[child] = arr[child], arr[root]
        root = child
        child = 2 * root + 1


def makeheap(arr):
    """Построить кучу снизу вверх и вернуть исходный список."""
    for root in range(len(arr) // 2 - 1, -1, -1):
        _sift_down_min(arr, root)
    return arr
