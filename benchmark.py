"""
benchmark.py

Its used to Test recursive and iterative factorial implementations using timeit
and visualize the results with matplotlib.
"""

import timeit
from typing import Callable, List

import matplotlib.pyplot as plt

from factorials import fact_recursive, fact_iterative


def benchmark_single_call(
    func: Callable[[int], int],
    n: int,
    number: int = 1,
    repeat: int = 5,
) -> float:
    """
    Benchmark a single function call using timeit.

    Args:
        func (Callable[[int], int]): Function to benchmark.
        n (int): Input value.
        number (int): Number of executions per repeat.
        repeat (int): Number of repeats.

    Returns:
        float: Average execution time in seconds.
    """
    timer = timeit.Timer(lambda: func(n))
    results: List[float] = timer.repeat(repeat=repeat, number=number)
    return sum(results) / len(results)


def main() -> None:
    """
    Run benchmarks and plot results.
    """
    # Fixed dataset (same for all runs)
    test_data: List[int] = list(range(10, 300, 10))

    recursive_times: List[float] = []
    iterative_times: List[float] = []

    for n in test_data:
        print(n)
        recursive_times.append(
            benchmark_single_call(
                fact_recursive,
                n,
                number=10_000,
                repeat=5,
            )
        )

        iterative_times.append(
            benchmark_single_call(
                fact_iterative,
                n,
                number=10_000,
                repeat=5,
            )
        )

    # Visualization
    plt.figure(figsize=(10, 6))
    plt.plot(test_data, recursive_times, label="Recursive factorial")
    plt.plot(test_data, iterative_times, label="Iterative factorial")
    plt.xlabel("Input value n")
    plt.ylabel("Average execution time (seconds)")
    plt.title("Performance comparison: recursive vs iterative factorial")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('factorial_benchmark.png')


if __name__ == "__main__":
    main()
