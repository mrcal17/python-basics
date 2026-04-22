"""Module 14 capstone: a small calculator with disciplined error handling.

Fill in the four functions below so the tests in tests.py pass.
See README.md for the specification of each function.
"""

from __future__ import annotations


def safe_divide(a, b):
    """Return a / b as a float, or None if b == 0.

    Do NOT raise on division by zero; return None instead.
    """
    raise NotImplementedError


def parse_number(s):
    """Parse s as a number. Return an int if possible, otherwise a float.

    Raise ValueError with a descriptive message if s is neither.
    """
    raise NotImplementedError


def safe_index(lst, i):
    """Return lst[i], or None if i is out of range.

    Use try/except IndexError; do not do a manual length check.
    """
    raise NotImplementedError


def evaluate(expr_str):
    """Evaluate a simple expression of the form 'a + b' or 'a - b'.

    Both operands must be integers. Return an int.
    Raise ValueError for any malformed expression (wrong operator,
    non-integer operand, missing operand, empty string, etc.).
    Do NOT use eval().
    """
    raise NotImplementedError
