"""Чтение списка смежности из JSON и вывод результата в JSON."""

import argparse
import json
import sys
from math import inf

from dag import analyze_digraph
from dijkstra import dijkstra
from graph import connected_components


def main() -> None:
    parser = argparse.ArgumentParser(description="Решения задач о графах")
    commands = parser.add_subparsers(dest="task", required=True)
    commands.add_parser("graph", help="Компоненты связности")
    shortest_paths = commands.add_parser("dijkstra", help="Кратчайшие расстояния")
    shortest_paths.add_argument("source", help="Имя начальной вершины")
    commands.add_parser("dag", help="Цикл или топологический порядок")
    args = parser.parse_args()

    try:
        graph = json.load(sys.stdin)
        result: object
        if args.task == "graph":
            result = connected_components(graph)
        elif args.task == "dijkstra":
            distances = dijkstra(graph, args.source)
            result = {
                vertex: None if distance == inf else distance
                for vertex, distance in distances.items()
            }
        else:
            cycle, order = analyze_digraph(graph)
            result = {"cycle": cycle} if cycle is not None else {"order": order}
    except (KeyError, ValueError) as error:
        parser.exit(2, f"Ошибка: {error}\n")

    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
