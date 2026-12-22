"""Finding the single missing number from a list containing n
distinct numbers taken from the range 0 to n (inclusive), built
from scratch using bitwise XOR - no sorting, no extra set or
array, and no risk of integer overflow that a sum-based approach
could have for very large inputs."""

from __future__ import annotations

from functools import reduce

__all__ = ["find_missing_number"]


def find_missing_number(numbers: list[int]) -> int:
    """Returns the one number in the range `0` to `len(numbers)`
    (inclusive) that is *not* present in `numbers`, given that
    `numbers` contains exactly `len(numbers)` distinct values from
    that range.

    XOR has two properties that make this work: `x ^ x == 0` (a
    value XORed with itself cancels out), and XOR is associative
    and commutative (the order of XORing a group of values doesn't
    matter). XORing together every index from `0` to `len(numbers)`
    *and* every value actually in `numbers` means every number
    that *is* present appears exactly twice in the combined XOR
    (once as an index, once as a value) and cancels itself out to
    zero, leaving only the missing number's contribution - since
    it appears as an index but never as a value, standing alone,
    unpaired, in the final result.
    """
    n = len(numbers)
    return reduce(lambda acc, i: acc ^ i, range(n + 1), 0) ^ reduce(
        lambda acc, value: acc ^ value, numbers, 0
    )
