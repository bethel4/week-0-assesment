"""Simple tests for `factorial` in `math_utils.py`."""
from math_utils import factorial


def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(2) == 2
    assert factorial(5) == 120
    assert factorial(10) == 3628800

    try:
        factorial(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("factorial(-1) should raise ValueError")

    try:
        factorial(3.5)  # type: ignore
    except TypeError:
        pass
    else:
        raise AssertionError("factorial(3.5) should raise TypeError")

    print("All factorial tests passed")


if __name__ == "__main__":
    test_factorial()
