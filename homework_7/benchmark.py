"""Замеры времени построения кучи и сортировки."""

import platform
from random import Random
from statistics import median
from time import perf_counter_ns

from ._merge_sort import merge_sort_iterative
from .heapsort import heapsort
from .makeheap import makeheap, makeheap_n_log_n


SIZES = (1_000, 10_000, 100_000)
REPEATS = 7
SEED = 42


def measure(algorithms, values):
    times = {algorithm: [] for algorithm in algorithms}
    for algorithm in algorithms:
        algorithm(values.copy())

    for repeat in range(REPEATS):
        first = repeat % len(algorithms)
        for algorithm in algorithms[first:] + algorithms[:first]:
            data = values.copy()
            start = perf_counter_ns()
            result = algorithm(data)
            elapsed = perf_counter_ns() - start
            times[algorithm].append(elapsed)
            del result

    return [median(times[algorithm]) / 1_000_000 for algorithm in algorithms]


def print_table(algorithms, datasets):
    headers = ["Вход", "N", *(f"`{fn.__name__}`, мс" for fn in algorithms)]
    alignment = [":---", "---:", *("---:" for _ in algorithms)]
    print("| " + " | ".join(headers) + " |")
    print("| " + " | ".join(alignment) + " |")
    for name, values in datasets:
        times = measure(algorithms, values)
        row = [name, str(len(values)), *(f"{elapsed:.3f}" for elapsed in times)]
        print("| " + " | ".join(row) + " |")


def main():
    rng = Random(SEED)
    datasets = []
    for size in SIZES:
        random_values = [rng.randrange(-size, size) for _ in range(size)]
        datasets.extend((
            ("Случайный", random_values),
            ("Возрастающий", list(range(size))),
            ("Убывающий", list(range(size - 1, -1, -1))),
        ))

    print(f"{platform.python_implementation()} {platform.python_version()}, "
          f"{platform.system()} {platform.release()} {platform.machine()}")
    print(f"Повторов: {REPEATS}, seed: {SEED}\n")
    print("Построение кучи\n")
    print_table((makeheap_n_log_n, makeheap), datasets)
    print("\nСортировка\n")
    print_table((heapsort, sorted, merge_sort_iterative), datasets)


if __name__ == "__main__":
    main()
