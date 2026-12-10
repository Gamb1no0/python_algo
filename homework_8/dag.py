"""Поиск цикла и топологическая сортировка ориентированного графа."""

from collections.abc import Hashable, Mapping, Sequence
from typing import TypeVar


Vertex = TypeVar("Vertex", bound=Hashable)


def analyze_digraph(
    graph: Mapping[Vertex, Sequence[Vertex]],
) -> tuple[list[Vertex] | None, list[Vertex] | None]:
    """Вернуть (цикл, None) или (None, топологический порядок)."""
    active_positions: dict[Vertex, int] = {}
    finished: set[Vertex] = set()
    order: list[Vertex] = []

    for start in graph:
        if start in finished:
            continue

        active_positions[start] = 0
        stack = [(start, iter(graph[start]))]
        while stack:
            vertex, neighbors = stack[-1]
            try:
                neighbor = next(neighbors)
            except StopIteration:
                stack.pop()
                del active_positions[vertex]
                finished.add(vertex)
                order.append(vertex)
                continue

            if neighbor in active_positions:
                start_index = active_positions[neighbor]
                cycle = [active_vertex for active_vertex, _ in stack[start_index:]]
                cycle.append(neighbor)
                return cycle, None

            if neighbor not in finished:
                active_positions[neighbor] = len(stack)
                stack.append((neighbor, iter(graph.get(neighbor, ()))))

    order.reverse()
    return None, order
