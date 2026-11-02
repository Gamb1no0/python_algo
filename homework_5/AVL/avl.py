"""Самобалансирующееся двоичное дерево поиска целых ключей."""

from collections.abc import Iterable
from dataclasses import dataclass


@dataclass
class Node:
    key: int
    left: "Node | None" = None
    right: "Node | None" = None
    height: int = 1


class AVL:
    """Множество целых ключей в AVL-дереве.

    Повторная вставка ничего не меняет. insert/delete возвращают True,
    если дерево изменилось, search — существует ли ключ.
    """

    def __init__(self, values: Iterable[int] = ()):
        self.root: Node | None = None
        self._size = 0
        for value in values:
            self.insert(value)

    def __len__(self) -> int:
        return self._size

    @staticmethod
    def _height(node: Node | None) -> int:
        return node.height if node is not None else 0

    @classmethod
    def _update_height(cls, node: Node) -> None:
        node.height = 1 + max(cls._height(node.left), cls._height(node.right))

    @classmethod
    def _balance(cls, node: Node) -> int:
        return cls._height(node.left) - cls._height(node.right)

    @classmethod
    def _rotate_right(cls, node: Node) -> Node:
        pivot = node.left
        assert pivot is not None
        middle = pivot.right
        pivot.right = node
        node.left = middle
        cls._update_height(node)
        cls._update_height(pivot)
        return pivot

    @classmethod
    def _rotate_left(cls, node: Node) -> Node:
        pivot = node.right
        assert pivot is not None
        middle = pivot.left
        pivot.left = node
        node.right = middle
        cls._update_height(node)
        cls._update_height(pivot)
        return pivot

    @classmethod
    def _rebalance(cls, node: Node) -> Node:
        cls._update_height(node)
        balance = cls._balance(node)
        if balance > 1:
            assert node.left is not None
            if cls._balance(node.left) < 0:  # LR: сначала левый поворот.
                node.left = cls._rotate_left(node.left)
            return cls._rotate_right(node)  # LL (в том числе balance=0 у сына).
        if balance < -1:
            assert node.right is not None
            if cls._balance(node.right) > 0:  # RL: сначала правый поворот.
                node.right = cls._rotate_right(node.right)
            return cls._rotate_left(node)  # RR (в том числе balance=0 у сына).
        return node

    def insert(self, key: int) -> bool:
        """Вставить key. Вернуть False, если ключ уже существует."""
        self.root, inserted = self._insert(self.root, key)
        if inserted:
            self._size += 1
        return inserted

    @classmethod
    def _insert(cls, node: Node | None, key: int) -> tuple[Node, bool]:
        if node is None:
            return Node(key), True
        if key < node.key:
            node.left, inserted = cls._insert(node.left, key)
        elif key > node.key:
            node.right, inserted = cls._insert(node.right, key)
        else:
            return node, False
        return cls._rebalance(node), inserted

    def search(self, key: int) -> bool:
        """Проверить наличие key, спускаясь только в одно поддерево."""
        node = self.root
        while node is not None:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right
        return False

    def delete(self, key: int) -> bool:
        """Удалить key. Вернуть False, если ключ отсутствовал."""
        self.root, deleted = self._delete(self.root, key)
        if deleted:
            self._size -= 1
        return deleted

    @classmethod
    def _delete(cls, node: Node | None, key: int) -> tuple[Node | None, bool]:
        if node is None:
            return None, False
        if key < node.key:
            node.left, deleted = cls._delete(node.left, key)
        elif key > node.key:
            node.right, deleted = cls._delete(node.right, key)
        else:
            if node.left is None:
                return node.right, True
            if node.right is None:
                return node.left, True
            # Два ребёнка: заменяем ключ минимальным в правом поддереве.
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.key = successor.key
            node.right, _ = cls._delete(node.right, successor.key)
            deleted = True
        # После удаления исправляем каждый узел на пути к корню.
        return cls._rebalance(node), deleted

    def inorder(self) -> list[int]:
        """Получить ключи в возрастающем порядке."""
        result: list[int] = []

        def visit(node: Node | None) -> None:
            if node is not None:
                visit(node.left)
                result.append(node.key)
                visit(node.right)

        visit(self.root)
        return result

    def format_tree(self) -> str:
        """Нарисовать дерево: L/R — сторона, h — высота, bf — баланс."""
        if self.root is None:
            return "(empty)"

        def label(node: Node) -> str:
            return f"{node.key} [h={node.height}, bf={self._balance(node)}]"

        lines = [f"ROOT: {label(self.root)}"]

        def visit(node: Node, prefix: str) -> None:
            children = [(side, child) for side, child in
                        (("L", node.left), ("R", node.right)) if child is not None]
            for index, (side, child) in enumerate(children):
                last = index == len(children) - 1
                connector = "`-- " if last else "|-- "
                lines.append(f"{prefix}{connector}{side}: {label(child)}")
                visit(child, prefix + ("    " if last else "|   "))

        visit(self.root, "")
        return "\n".join(lines)
