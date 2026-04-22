import math

import pytest

from starter import (
    area_circle,
    area_rectangle,
    area_triangle,
    perimeter_rectangle,
    distance,
    is_right_triangle,
)


# ---------- area_circle ----------

def test_area_circle_unit():
    assert math.isclose(area_circle(1), math.pi)


def test_area_circle_radius_two():
    assert math.isclose(area_circle(2), 4 * math.pi)


def test_area_circle_zero_radius():
    assert area_circle(0) == 0


def test_area_circle_negative_raises():
    with pytest.raises(ValueError):
        area_circle(-1)


# ---------- area_rectangle ----------

def test_area_rectangle_basic():
    assert area_rectangle(3, 4) == 12


def test_area_rectangle_with_zero():
    assert area_rectangle(0, 10) == 0


def test_area_rectangle_negative_raises():
    with pytest.raises(ValueError):
        area_rectangle(-3, 4)
    with pytest.raises(ValueError):
        area_rectangle(3, -4)


# ---------- area_triangle ----------

def test_area_triangle_basic():
    assert area_triangle(10, 4) == 20


def test_area_triangle_zero():
    assert area_triangle(0, 5) == 0


def test_area_triangle_negative_raises():
    with pytest.raises(ValueError):
        area_triangle(-1, 5)


# ---------- perimeter_rectangle ----------

def test_perimeter_rectangle_basic():
    assert perimeter_rectangle(3, 4) == 14


def test_perimeter_rectangle_square():
    assert perimeter_rectangle(5, 5) == 20


def test_perimeter_rectangle_negative_raises():
    with pytest.raises(ValueError):
        perimeter_rectangle(-3, 4)


# ---------- distance ----------

def test_distance_same_point():
    assert distance(0, 0, 0, 0) == 0


def test_distance_horizontal():
    assert distance(0, 0, 3, 0) == 3


def test_distance_pythagorean_triple():
    assert math.isclose(distance(0, 0, 3, 4), 5.0)


def test_distance_negative_coords():
    assert math.isclose(distance(-1, -1, 2, 3), 5.0)


# ---------- is_right_triangle ----------

def test_is_right_triangle_345():
    assert is_right_triangle(3, 4, 5) is True


def test_is_right_triangle_any_order():
    assert is_right_triangle(5, 3, 4) is True
    assert is_right_triangle(4, 5, 3) is True


def test_is_right_triangle_not_right():
    assert is_right_triangle(3, 4, 6) is False


def test_is_right_triangle_floats_within_tolerance():
    # 1, 1, sqrt(2) is a right triangle
    assert is_right_triangle(1.0, 1.0, math.sqrt(2)) is True


def test_is_right_triangle_zero_side_raises():
    with pytest.raises(ValueError):
        is_right_triangle(0, 4, 5)


def test_is_right_triangle_negative_side_raises():
    with pytest.raises(ValueError):
        is_right_triangle(3, -4, 5)


# ---------- docstring presence ----------

def test_all_functions_have_docstrings():
    for func in (
        area_circle,
        area_rectangle,
        area_triangle,
        perimeter_rectangle,
        distance,
        is_right_triangle,
    ):
        assert func.__doc__ is not None, f"{func.__name__} is missing a docstring"
        assert len(func.__doc__.strip()) > 0, f"{func.__name__} has an empty docstring"
