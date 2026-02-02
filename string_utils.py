"""Small string utilities for the assessment.

Provides a single function `reverse_string` that returns a reversed copy
of the input string.
"""
from typing import Optional


def reverse_string(s: Optional[str]) -> str:
    """Return a new string which is the reverse of `s`.

    Args:
        s: The input string. If `None`, it is treated as an empty string.

    Returns:
        The reversed string.
    """
    if s is None:
        s = ""
    return s[::-1]


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        print(reverse_string(sys.argv[1]))
    else:
        print(reverse_string("hello"))
