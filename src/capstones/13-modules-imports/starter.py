"""
date_utils — small helpers built on top of the standard `datetime` module.

Complete the functions below so the tests in tests.py pass.
You may only use the standard library.
"""

from datetime import date, datetime, timedelta


def days_until(date_str, today=None):
    """
    Parse `date_str` in the format "YYYY-MM-DD" and return the number of
    whole days from `today` until that date.

    If `today` is None, use `date.today()`.

    Returns a positive int if the target is in the future, 0 if it's today,
    and a negative int if it's in the past.
    """
    raise NotImplementedError


def format_date(dt, style):
    """
    Format a `date` or `datetime` according to `style`:
      - "short" -> "MM/DD/YYYY"
      - "long"  -> "Month D, YYYY"
      - "iso"   -> "YYYY-MM-DD"

    Raise ValueError for any other style.
    """
    raise NotImplementedError


def is_weekend(dt):
    """Return True if `dt` falls on Saturday or Sunday, else False."""
    raise NotImplementedError


def next_weekday(dt, weekday):
    """
    Return the `date` of the next occurrence of `weekday` strictly after `dt`.
    `weekday` is an int 0..6 (Monday=0, Sunday=6).

    If `dt` is already the target weekday, return the one a week later.
    """
    raise NotImplementedError


def parse_datetime(s):
    """
    Try to parse `s` as a datetime using several supported formats,
    returning the first successful parse. Raise ValueError if none match.

    Supported formats (tried in order):
      "%Y-%m-%d %H:%M:%S"
      "%Y-%m-%d %H:%M"
      "%Y-%m-%d"
      "%m/%d/%Y"
    """
    raise NotImplementedError


if __name__ == "__main__":
    # Demo — runs only when this file is executed directly.
    print("days_until('2030-01-01'):", days_until("2030-01-01"))
    print("format_date(date(2024, 3, 15), 'long'):", format_date(date(2024, 3, 15), "long"))
    print("is_weekend(date(2024, 3, 16)):", is_weekend(date(2024, 3, 16)))
