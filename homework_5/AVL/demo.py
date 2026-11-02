"""Запуск: python -m homework_5.AVL.demo."""

from .avl import AVL


def main():
    print("h — высота; bf = высота слева - высота справа; L/R — стороны.")
    cases = [
        ("LL: правый поворот в 30", [30, 20, 10]),
        ("RR: левый поворот в 10", [10, 20, 30]),
        ("LR: левый поворот в 10, затем правый в 30", [30, 10, 20]),
        ("RL: правый поворот в 30, затем левый в 10", [10, 30, 20]),
    ]
    for name, values in cases:
        print(f"\n=== {name} ===")
        tree = AVL()
        print(tree.format_tree())
        for value in values:
            print(f"\ninsert({value}) -> {tree.insert(value)}")
            print(tree.format_tree())

    print("\n=== Удаление с балансировкой ===")
    tree = AVL([30, 20, 40, 10, 25])
    print("Исходное дерево:")
    print(tree.format_tree())
    print(f"\ndelete(40) -> {tree.delete(40)}")
    print("В 30 баланс стал +2, у левого сына баланс 0: правый поворот.")
    print(tree.format_tree())
    print(f"\ndelete(20) -> {tree.delete(20)}")
    print("У корня два ребёнка: заменяем 20 преемником 25 и удаляем старый 25.")
    print(tree.format_tree())
    print("\nПоиск 30: 25 -> вправо -> 30 -> найден.")
    print(f"search(30) -> {tree.search(30)}")
    print("Поиск 26: 25 -> вправо -> 30 -> влево -> пусто.")
    print(f"search(26) -> {tree.search(26)}")
    print(f"inorder() -> {tree.inorder()}")


if __name__ == "__main__":
    main()
