"""Кратчайшие расстояния от одной вершины при неотрицательных весах."""

from collections.abc import Hashable, Mapping, Sequence
from heapq import heappop, heappush
from itertools import count
from math import inf
from typing import TypeVar


Vertex = TypeVar("Vertex", bound=Hashable)
Weight = int | float


def dijkstra(
    graph: Mapping[Vertex, Sequence[tuple[Vertex, Weight]]],
    source: Vertex,
) -> dict[Vertex, Weight]:
    """Вернуть расстояние до каждой вершины, включая inf для недостижимых."""
    distances: dict[Vertex, Weight] = dict.fromkeys(graph, inf)
    for neighbors in graph.values():
        for neighbor, weight in neighbors:
            if not isinstance(weight, (int, float)) or not 0 <= weight < inf:
                raise ValueError(f"Ожидался конечный неотрицательный вес: {weight!r}")
            distances.setdefault(neighbor, inf)

    if source not in distances:
        raise KeyError(f"Начальной вершины {source!r} нет в графе")
    distances[source] = 0

    entry_numbers = count()
    heap: list[tuple[Weight, int, Vertex]] = [(0, next(entry_numbers), source)]
    while heap:
        distance, _, vertex = heappop(heap)
        if distance != distances[vertex]:
            continue

        for neighbor, weight in graph.get(vertex, ()):
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heappush(heap, (candidate, next(entry_numbers), neighbor))

    return distances
