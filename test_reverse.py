"""Simple smoke test for `reverse_string`."""
from string_utils import reverse_string


def test_basic():
    assert reverse_string("abc") == "cba"
    assert reverse_string("") == ""
    assert reverse_string("a") == "a"
    assert reverse_string("racecar") == "racecar"
    assert reverse_string(None) == ""
    print("All tests passed")


if __name__ == "__main__":
    test_basic()
