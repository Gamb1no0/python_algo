"""Трассировка синхронных функций с сохранением результата и исключений."""

from contextvars import ContextVar
from functools import wraps


# Общая глубина позволяет корректно показывать и взаимную рекурсию.
_depth = ContextVar("tracer_depth", default=0)


def tracer(func=None, *, enabled=True):
    """Печатать вход, результат или исключение с отступом в два пробела.

    Поддерживаются @tracer и @tracer(enabled=False). При отключении
    возвращается исходная функция. Предназначен для синхронных функций.
    """

    def decorate(function):
        if not enabled:
            return function

        @wraps(function)
        def wrapper(*args, **kwargs):
            depth = _depth.get()
            arguments = [repr(arg) for arg in args]
            arguments.extend(f"{key}={value!r}" for key, value in kwargs.items())
            # Снимок аргументов: функция может изменить переданный список.
            call = f"{function.__name__}({', '.join(arguments)})"
            del arguments
            print(f"{'  ' * depth}-> {call}")
            token = _depth.set(depth + 1)
            try:
                result = function(*args, **kwargs)
            except BaseException as error:
                print(f"{'  ' * depth}!! {call} raised {type(error).__name__}: {error}")
                raise
            else:
                print(f"{'  ' * depth}<- {call} = {result!r}")
                return result
            finally:
                # Выполняется и при исключении: следующий вызов начнётся
                # с правильного отступа.
                _depth.reset(token)

        return wrapper

    return decorate if func is None else decorate(func)
