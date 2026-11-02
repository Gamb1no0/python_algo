"""Перестановки методом поиска с возвратом."""

from collections import Counter
from collections.abc import Sequence

from homework_5.tracer import tracer


def permutations(nums: Sequence[int], *, trace: bool = True) -> list[list[int]]:
    """Вернуть все различные перестановки, не изменяя nums.

    По умолчанию стек вызовов печатается декоратором из первой задачи.
    trace=False отключает печать, например для больших тестов.
    Пустой массив имеет одну перестановку: [[]].
    """
    remaining = Counter(nums)
    size = len(nums)
    result: list[list[int]] = []

    @tracer(enabled=trace)
    def backtrack(path: list[int]) -> int:
        """Добавить продолжения path и вернуть их количество."""
        if len(path) == size:
            result.append(path.copy())
            return 1

        count = 0
        # Counter сохраняет порядок первого появления чисел во входе.
        # Меняем только значения счётчиков, состав ключей не меняется.
        for value in remaining:
            if remaining[value] == 0:
                continue
            remaining[value] -= 1
            path.append(value)
            count += backtrack(path)
            path.pop()
            remaining[value] += 1
        return count

    backtrack([])
    return result
