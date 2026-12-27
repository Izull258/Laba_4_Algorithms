import csv
import sys
from statistics import median
from time import perf_counter

from . import insertion_sort, merge_sort
from .datasets import KINDS, dataset


def main():
    """Замеряет время обеих сортировок и выводит результаты в формате CSV"""
    report = csv.writer(sys.stdout)
    report.writerow(["kind", "size", "algorithm", *[f"run_{i}_ms" for i in range(1, 6)], "median_ms"])
    for kind in KINDS:
        for size in (100, 1000, 10000):
            base = dataset(kind, size, seed=2026)
            reference = sorted(base)
            for algorithm in (insertion_sort, merge_sort):
                times = []
                for _ in range(5):
                    sample = base.copy()
                    start = perf_counter()
                    result = algorithm(sample)
                    elapsed = perf_counter() - start
                    if result != reference:
                        raise AssertionError(algorithm.__name__)
                    times.append(elapsed * 1000)
                    del result
                report.writerow([kind, size, algorithm.__name__, *[f"{t:.5f}" for t in (*times, median(times))]])


if __name__ == "__main__":
    main()
