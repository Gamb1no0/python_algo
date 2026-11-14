"""Воспроизводимое сравнение рекурсивных сортировок, без зависимостей."""

import argparse
from pathlib import Path
import platform
from random import Random
from statistics import median

from compare import merge_sort_recursive, quick_sort_recursive


def benchmark(repeat: int = 7, seed: int = 42) -> str:
    if repeat < 1:
        raise ValueError("repeat must be >= 1")
    rng = Random(seed)
    random_data = list(range(20_000))
    rng.shuffle(random_data)
    cases = [
        ("sorted_1000", list(range(1_000))),
        ("sorted_2000", list(range(2_000))),
        ("sorted_4000", list(range(4_000))),
        ("equal_20000", [7] * 20_000),
        ("random_20000", random_data),
    ]
    lines = [
        "Recursive sorting benchmark",
        f"Python: {platform.python_version()} ({platform.python_implementation()})",
        f"Platform: {platform.system()} {platform.machine()}",
        f"Seed: {seed}; warmup: 1 per algorithm/case; repeats: {repeat}",
        "Times are medians in milliseconds, including the input copy.",
        "Input generation, expected-result sorting and validation are outside timing.",
        "Call order alternates to reduce order bias. Q/M = quick / merge.",
        "",
        f"{'case':<18} {'n':>7} {'merge ms':>12} {'quick ms':>12} {'Q/M':>9}",
    ]
    algorithms = (merge_sort_recursive, quick_sort_recursive)

    for name, data in cases:
        original = data.copy()
        expected = sorted(data)  # Только эталон вне замера, не часть решения.
        samples = {algorithm: [] for algorithm in algorithms}
        for algorithm in algorithms:
            if algorithm(data) != expected:
                raise AssertionError(f"Incorrect warmup result: {algorithm.__name__}")

        for run in range(repeat):
            order = algorithms if run % 2 == 0 else algorithms[::-1]
            for algorithm in order:
                result = algorithm(data)
                elapsed = algorithm.last_elapsed
                if result != expected or data != original:
                    raise AssertionError(f"Incorrect result: {algorithm.__name__}")
                samples[algorithm].append(elapsed)

        merge_ms = median(samples[merge_sort_recursive]) * 1_000
        quick_ms = median(samples[quick_sort_recursive]) * 1_000
        lines.append(
            f"{name:<18} {len(data):>7} {merge_ms:>12.3f} "
            f"{quick_ms:>12.3f} {quick_ms / merge_ms:>9.2f}"
        )
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repeat", type=int, default=7)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output", type=Path, help="Save a UTF-8 text report")
    args = parser.parse_args()
    if args.repeat < 1:
        parser.error("--repeat must be >= 1")
    report = benchmark(args.repeat, args.seed)
    print(report, end="")
    if args.output is not None:
        args.output.write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()
