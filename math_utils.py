"""Math utilities for the assessment.

Provides a single function `factorial` for non-negative integers.
"""
from typing import Optional


def factorial(n: int) -> int:
    """Return n! for non-negative integer n.

    Args:
        n: Non-negative integer whose factorial to compute.

    Returns:
        The factorial of `n`.

    Raises:
        TypeError: if `n` is not an integer.
        ValueError: if `n` is negative.
    """
    if not isinstance(n, int):
        raise TypeError("factorial() only accepts integers")
    if n < 0:
        raise ValueError("factorial() not defined for negative values")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


if __name__ == "__main__":
    import sys

    try:
        if len(sys.argv) > 1:
            n = int(sys.argv[1])
        else:
            n = 5
        print(factorial(n))
    except Exception as e:
        print(f"Error: {e}")
