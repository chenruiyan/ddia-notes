"""Nearest-rank percentiles and independent parallel calls."""
from math import ceil
from statistics import mean


def percentile(samples, q):
    return sorted(samples)[ceil(q * len(samples)) - 1]


def slow_probability(n):
    return 1 - 0.99 ** n


if __name__ == "__main__":
    times = [10] * 990 + [1010] * 10
    print(f"mean = {mean(times)} ms")
    for p in (50, 99, 99.9):
        print(f"p{p} = {percentile(times, p / 100)} ms")
    for n in (1, 10, 50, 100):
        print(f"{n} calls -> {slow_probability(n):.2%} slow")
    assert percentile(times, 0.99) == 10
    assert percentile(times, 0.999) == 1010
    assert round(slow_probability(100), 4) == 0.634
