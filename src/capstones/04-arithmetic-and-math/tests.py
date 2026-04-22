import pytest

from starter import add, subtract, multiply, divide, power, average


# ---------- add ----------

def test_add_positive_integers():
    assert add(2, 3) == 5


def test_add_negative_integers():
    assert add(-4, -6) == -10


def test_add_floats():
    assert add(1.5, 2.25) == 3.75


# ---------- subtract ----------

def test_subtract_positive_integers():
    assert subtract(10, 4) == 6


def test_subtract_to_negative():
    assert subtract(3, 7) == -4


# ---------- multiply ----------

def test_multiply_positive_integers():
    assert multiply(6, 7) == 42


def test_multiply_by_zero():
    assert multiply(99, 0) == 0


def test_multiply_floats():
    assert multiply(2.5, 4) == 10.0


# ---------- divide ----------

def test_divide_evenly():
    assert divide(10, 2) == 5.0


def test_divide_produces_float():
    assert divide(7, 2) == 3.5


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)


def test_divide_by_zero_has_message():
    with pytest.raises(ZeroDivisionError) as excinfo:
        divide(10, 0)
    # A clear message should be non-empty.
    assert str(excinfo.value) != ""


# ---------- power ----------

def test_power_positive_exponent():
    assert power(2, 3) == 8


def test_power_zero_exponent():
    assert power(99, 0) == 1


def test_power_fractional_exponent_is_sqrt():
    assert power(9, 0.5) == 3.0


# ---------- average ----------

def test_average_basic_list():
    assert average([10, 20, 30]) == 20.0


def test_average_single_item():
    assert average([7]) == 7.0


def test_average_returns_float():
    result = average([1, 2, 3])
    assert isinstance(result, float)


def test_average_empty_list_raises():
    with pytest.raises(ValueError):
        average([])


def test_average_empty_list_has_message():
    with pytest.raises(ValueError) as excinfo:
        average([])
    assert str(excinfo.value) != ""
