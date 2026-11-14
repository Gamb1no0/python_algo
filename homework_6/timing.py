"""Декоратор для измерения времени без изменения результата функции."""

from functools import wraps
from time import perf_counter


def timed(function):
    """Сохранить длительность последнего вызова в last_elapsed (секунды).

    Результат и исключения исходной функции сохраняются. Длительность
    записывается и при исключении. Одновременные вызовы одной обёртки
    не поддерживаются: last_elapsed хранит только последнее измерение.
    """

    @wraps(function)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        try:
            return function(*args, **kwargs)
        finally:
            wrapper.last_elapsed = perf_counter() - start

    wrapper.last_elapsed = None
    return wrapper
