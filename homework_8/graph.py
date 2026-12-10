"""Компоненты связности неориентированного графа."""

from collections import deque
from collections.abc import Hashable, Mapping, Sequence
from typing import TypeVar


Vertex = TypeVar("Vertex", bound=Hashable)


def connected_components(graph: Mapping[Vertex, Sequence[Vertex]]) -> list[list[Vertex]]:
    """Вернуть все компоненты, обходя каждую в ширину."""
    adjacency: dict[Vertex, list[Vertex]] = {vertex: [] for vertex in graph}
    for vertex, neighbors in graph.items():
        for neighbor in neighbors:
            adjacency[vertex].append(neighbor)
            adjacency.setdefault(neighbor, []).append(vertex)

    visited: set[Vertex] = set()
    components: list[list[Vertex]] = []
    for start in adjacency:
        if start in visited:
            continue

        component: list[Vertex] = []
        queue = deque([start])
        visited.add(start)
        while queue:
            vertex = queue.popleft()
            component.append(vertex)
            for neighbor in adjacency[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        components.append(component)

    return components
