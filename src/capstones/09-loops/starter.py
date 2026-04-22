from __future__ import annotations


def fizzbuzz(n: int) -> list[str]:
    """Return the FizzBuzz list for numbers 1..n (inclusive).

    - Multiples of 15 become "FizzBuzz".
    - Multiples of 3 (not 15) become "Fizz".
    - Multiples of 5 (not 15) become "Buzz".
    - All other numbers become their string form, e.g. "1", "2", "4".

    If n <= 0, return an empty list.
    """
    raise NotImplementedError


def fizzbuzz_generator(n: int):
    """Yield the FizzBuzz values for numbers 1..n one at a time.

    Same rules as fizzbuzz(n), but yielded lazily instead of returned as a list.
    If n <= 0, yield nothing.
    """
    raise NotImplementedError


def count_evens(lst: list[int]) -> int:
    """Return the number of even integers in lst. Use a for loop."""
    raise NotImplementedError


def sum_of_digits(n: int) -> int:
    """Return the sum of the decimal digits of a non-negative integer n.

    Use a while loop (peel off digits with n % 10, shrink with n // 10).
    sum_of_digits(0) must return 0.
    """
    raise NotImplementedError
