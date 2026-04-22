"""Module 10 capstone: math helper functions.

Fill in each function. Do not change the function names or signatures.
Every function must have a docstring. Type hints are already in place.
"""

import math


def area_circle(radius: float) -> float:
    """Return the area of a circle with the given radius.

    Raises ValueError if radius is negative.
    """
    raise NotImplementedError


def area_rectangle(width: float, height: float) -> float:
    """Return the area of a rectangle.

    Raises ValueError if width or height is negative.
    """
    raise NotImplementedError


def area_triangle(base: float, height: float) -> float:
    """Return the area of a triangle: (1/2) * base * height.

    Raises ValueError if base or height is negative.
    """
    raise NotImplementedError


def perimeter_rectangle(width: float, height: float) -> float:
    """Return the perimeter of a rectangle: 2 * (width + height).

    Raises ValueError if width or height is negative.
    """
    raise NotImplementedError


def distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """Return the Euclidean distance between two 2D points."""
    raise NotImplementedError


def is_right_triangle(a: float, b: float, c: float, tolerance: float = 1e-9) -> bool:
    """Return True if sides a, b, c form a right triangle within `tolerance`.

    The longest side is treated as the hypotenuse. Raises ValueError if
    any side is zero or negative.
    """
    raise NotImplementedError
