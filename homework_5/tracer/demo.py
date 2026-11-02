"""Запуск из корня репозитория: python -m homework_5.tracer.demo."""

from .tracer import tracer


@tracer
def fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


@tracer
def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    return 1 if n == 0 else n * factorial(n - 1)


def main():
    print("1. Дерево вызовов fibonacci(4):")
    print(f"Результат: {fibonacci(4)}")
    print("\n2. Линейная рекурсия factorial(4):")
    print(f"Результат: {factorial(4)}")
    print("\n3. Исключение и восстановление глубины:")
    try:
        factorial(-1)
    except ValueError:
        print("Исключение перехвачено вызывающим кодом.")
    factorial(1)


if __name__ == "__main__":
    main()
