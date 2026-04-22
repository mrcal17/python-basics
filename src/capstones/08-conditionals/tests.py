"""Tests for the grade calculator capstone.

Run from this directory with:
    python -m pytest tests.py -v
"""

import pytest

from grade_calculator import describe, letter_grade, pass_fail


# ---------- letter_grade ----------


def test_letter_grade_high_a():
    assert letter_grade(95) == "A"


def test_letter_grade_exactly_ninety_is_a():
    # Exactly 90 is the low end of the A band.
    assert letter_grade(90) == "A"


def test_letter_grade_exactly_eighty_nine_is_b():
    # Exactly 89 is the high end of the B band.
    assert letter_grade(89) == "B"


def test_letter_grade_mid_c():
    assert letter_grade(75) == "C"


def test_letter_grade_exactly_sixty_is_d():
    assert letter_grade(60) == "D"


def test_letter_grade_exactly_fifty_nine_is_f():
    assert letter_grade(59) == "F"


def test_letter_grade_zero_is_f():
    assert letter_grade(0) == "F"


def test_letter_grade_one_hundred_is_a():
    assert letter_grade(100) == "A"


def test_letter_grade_negative_raises():
    with pytest.raises(ValueError):
        letter_grade(-1)


def test_letter_grade_above_hundred_raises():
    with pytest.raises(ValueError):
        letter_grade(101)


# ---------- pass_fail ----------


def test_pass_fail_above_default_threshold():
    assert pass_fail(75) is True


def test_pass_fail_exactly_at_default_threshold():
    # 60 is the default passing threshold; exactly 60 should pass.
    assert pass_fail(60) is True


def test_pass_fail_below_default_threshold():
    assert pass_fail(59) is False


def test_pass_fail_custom_threshold_passing():
    assert pass_fail(50, threshold=40) is True


def test_pass_fail_custom_threshold_failing():
    assert pass_fail(30, threshold=40) is False


# ---------- describe ----------


def test_describe_excellent():
    assert describe(95) == "excellent"


def test_describe_boundary_excellent():
    # 90 is the low end of 'excellent'.
    assert describe(90) == "excellent"


def test_describe_good():
    assert describe(80) == "good"


def test_describe_boundary_good_low():
    # 75 is the low end of 'good'.
    assert describe(75) == "good"


def test_describe_passing():
    assert describe(65) == "passing"


def test_describe_failing():
    assert describe(40) == "failing"


def test_describe_boundary_failing():
    # 59 is just below the passing band.
    assert describe(59) == "failing"
