from __future__ import annotations

import types

from starter import (
    count_evens,
    fizzbuzz,
    fizzbuzz_generator,
    sum_of_digits,
)


# ---------- fizzbuzz ----------

def test_fizzbuzz_n_1():
    assert fizzbuzz(1) == ["1"]


def test_fizzbuzz_n_0_returns_empty_list():
    assert fizzbuzz(0) == []


def test_fizzbuzz_negative_returns_empty_list():
    assert fizzbuzz(-5) == []


def test_fizzbuzz_n_5():
    assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]


def test_fizzbuzz_n_15_includes_fizzbuzz_at_15():
    result = fizzbuzz(15)
    assert result[-1] == "FizzBuzz"
    assert len(result) == 15


def test_fizzbuzz_n_15_full_sequence():
    expected = [
        "1", "2", "Fizz", "4", "Buzz",
        "Fizz", "7", "8", "Fizz", "Buzz",
        "11", "Fizz", "13", "14", "FizzBuzz",
    ]
    assert fizzbuzz(15) == expected


def test_fizzbuzz_n_30_has_two_fizzbuzzes():
    result = fizzbuzz(30)
    assert result.count("FizzBuzz") == 2
    assert result[14] == "FizzBuzz"
    assert result[29] == "FizzBuzz"


def test_fizzbuzz_entries_are_all_strings():
    result = fizzbuzz(20)
    assert all(isinstance(item, str) for item in result)


# ---------- fizzbuzz_generator ----------

def test_fizzbuzz_generator_returns_a_generator():
    gen = fizzbuzz_generator(3)
    assert isinstance(gen, types.GeneratorType)


def test_fizzbuzz_generator_yields_same_values_as_list_version():
    assert list(fizzbuzz_generator(15)) == fizzbuzz(15)


def test_fizzbuzz_generator_n_0_yields_nothing():
    assert list(fizzbuzz_generator(0)) == []


def test_fizzbuzz_generator_can_be_iterated():
    collected = []
    for item in fizzbuzz_generator(5):
        collected.append(item)
    assert collected == ["1", "2", "Fizz", "4", "Buzz"]


# ---------- count_evens ----------

def test_count_evens_mixed():
    assert count_evens([1, 2, 3, 4, 5, 6]) == 3


def test_count_evens_all_odd():
    assert count_evens([1, 3, 5, 7]) == 0


def test_count_evens_all_even():
    assert count_evens([2, 4, 6, 8]) == 4


def test_count_evens_empty():
    assert count_evens([]) == 0


def test_count_evens_includes_zero_as_even():
    assert count_evens([0, 1, 2]) == 2


def test_count_evens_handles_negatives():
    assert count_evens([-2, -1, 0, 1, 2]) == 3


# ---------- sum_of_digits ----------

def test_sum_of_digits_small():
    assert sum_of_digits(123) == 6


def test_sum_of_digits_zero():
    assert sum_of_digits(0) == 0


def test_sum_of_digits_single_digit():
    assert sum_of_digits(7) == 7


def test_sum_of_digits_all_nines():
    assert sum_of_digits(99999) == 45


def test_sum_of_digits_trailing_zeros():
    assert sum_of_digits(1000) == 1
