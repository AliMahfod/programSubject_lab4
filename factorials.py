"""
factorials.py

Module containing Two implementations of the factorial function.
"""

from typing import Final


def fact_recursive(n: int) -> int:
    """
    Compute factorial of a non-negative integer using recursion.

    Args:
        n (int): Non-negative integer.

    Returns:
        int: Factorial of n.

    Raises:
        ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n in (0, 1):
        return 1
    return n * fact_recursive(n - 1)


def fact_iterative(n: int) -> int:
    """
    Compute factorial of a non-negative integer using an iterative approach.

    Args:
        n (int): Non-negative integer.

    Returns:
        int: Factorial of n.

    Raises:
        ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError("n must be non-negative")

    result: int = 1
    for i in range(2, n + 1):
        result *= i
    return result
