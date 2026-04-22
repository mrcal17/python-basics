"""Tests for Module 14 capstone: safe_calculator.

Run with:
    python -m pytest tests.py -v
"""

from __future__ import annotations

import pytest

from starter import evaluate, parse_number, safe_divide, safe_index


# ---------- safe_divide ----------


def test_safe_divide_normal():
    assert safe_divide(10, 2) == 5.0


def test_safe_divide_returns_float():
    # even when the math comes out even, a division should be a float
    result = safe_divide(8, 4)
    assert isinstance(result, float)
    assert result == 2.0


def test_safe_divide_negative():
    assert safe_divide(-9, 3) == -3.0


def test_safe_divide_by_zero_returns_none():
    # Explicit contract: zero divisor is the sentinel case, not an exception.
    try:
        result = safe_divide(10, 0)
    except ZeroDivisionError:
        pytest.fail("safe_divide should not raise on b == 0; it should return None")
    assert result is None


# ---------- parse_number ----------


def test_parse_number_integer_literal_returns_int():
    result = parse_number("42")
    assert result == 42
    assert isinstance(result, int)


def test_parse_number_negative_integer():
    result = parse_number("-7")
    assert result == -7
    assert isinstance(result, int)


def test_parse_number_float_literal_returns_float():
    result = parse_number("3.14")
    assert result == 3.14
    assert isinstance(result, float)


def test_parse_number_negative_float():
    result = parse_number("-0.5")
    assert result == -0.5
    assert isinstance(result, float)


def test_parse_number_invalid_raises_value_error():
    with pytest.raises(ValueError):
        parse_number("hello")


def test_parse_number_error_message_mentions_input():
    # A useful error message should reference the offending string.
    with pytest.raises(ValueError) as exc_info:
        parse_number("nope")
    assert "nope" in str(exc_info.value)


# ---------- safe_index ----------


def test_safe_index_valid():
    assert safe_index([10, 20, 30], 1) == 20


def test_safe_index_negative_in_range():
    # negative indices that are in range must work normally
    assert safe_index([10, 20, 30], -1) == 30


def test_safe_index_out_of_range_returns_none():
    assert safe_index([10, 20, 30], 5) is None


def test_safe_index_very_negative_returns_none():
    assert safe_index([10, 20, 30], -100) is None


def test_safe_index_empty_list_returns_none():
    assert safe_index([], 0) is None


# ---------- evaluate ----------


def test_evaluate_addition():
    assert evaluate("3 + 4") == 7


def test_evaluate_subtraction():
    assert evaluate("10 - 2") == 8


def test_evaluate_no_spaces():
    assert evaluate("3+4") == 7


def test_evaluate_negative_first_operand():
    assert evaluate("-5 + 2") == -3


def test_evaluate_empty_string_raises_value_error():
    with pytest.raises(ValueError):
        evaluate("")


def test_evaluate_unsupported_operator_raises_value_error():
    with pytest.raises(ValueError):
        evaluate("3 * 4")


def test_evaluate_float_operand_raises_value_error():
    # evaluate is integer-only; a float operand should be rejected
    with pytest.raises(ValueError):
        evaluate("3.5 + 1")


def test_evaluate_missing_right_operand_raises_value_error():
    with pytest.raises(ValueError):
        evaluate("3 +")


def test_evaluate_result_is_int():
    # Addition of two ints should produce an int, not a float.
    result = evaluate("3 + 4")
    assert isinstance(result, int)
