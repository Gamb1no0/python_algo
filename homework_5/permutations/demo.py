"""Запуск: python -m homework_5.permutations.demo."""

from .permutations import permutations


def main():
    print("1. Перестановки [1, 2, 3]:")
    print("Вход показывает префикс; возврат — число найденных продолжений.")
    print(f"Результат: {permutations([1, 2, 3])}")
    print("\n2. Повторяющиеся значения [1, 1, 2]:")
    print(f"Результат: {permutations([1, 1, 2])}")
    print("\n3. Пустой массив:")
    print(f"Результат: {permutations([])}")


if __name__ == "__main__":
    main()
