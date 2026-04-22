from __future__ import annotations

from datetime import date, datetime

import pytest

from starter import (
    days_until,
    format_date,
    is_weekend,
    next_weekday,
    parse_datetime,
)


# A fixed "today" to pin time-sensitive tests.
TODAY = date(2024, 3, 15)  # Friday, March 15, 2024


# ---------- days_until ----------

def test_days_until_future():
    assert days_until("2024-03-20", today=TODAY) == 5


def test_days_until_today():
    assert days_until("2024-03-15", today=TODAY) == 0


def test_days_until_past_is_negative():
    assert days_until("2024-03-10", today=TODAY) == -5


def test_days_until_crosses_year():
    assert days_until("2025-03-15", today=TODAY) == 365  # 2024 is a leap year


def test_days_until_invalid_format_raises():
    with pytest.raises(ValueError):
        days_until("15/03/2024", today=TODAY)


# ---------- format_date ----------

def test_format_date_short():
    assert format_date(date(2024, 3, 15), "short") == "03/15/2024"


def test_format_date_long():
    assert format_date(date(2024, 3, 15), "long") == "March 15, 2024"


def test_format_date_iso():
    assert format_date(date(2024, 3, 15), "iso") == "2024-03-15"


def test_format_date_accepts_datetime():
    assert format_date(datetime(2024, 3, 15, 9, 30), "iso") == "2024-03-15"


def test_format_date_unknown_style_raises():
    with pytest.raises(ValueError):
        format_date(date(2024, 3, 15), "fancy")


# ---------- is_weekend ----------

def test_is_weekend_saturday():
    assert is_weekend(date(2024, 3, 16)) is True  # Saturday


def test_is_weekend_sunday():
    assert is_weekend(date(2024, 3, 17)) is True  # Sunday


def test_is_weekend_weekday():
    assert is_weekend(date(2024, 3, 15)) is False  # Friday


def test_is_weekend_monday():
    assert is_weekend(date(2024, 3, 18)) is False  # Monday


# ---------- next_weekday ----------

def test_next_weekday_basic():
    # Friday 2024-03-15, next Monday (0) is 2024-03-18
    assert next_weekday(date(2024, 3, 15), 0) == date(2024, 3, 18)


def test_next_weekday_same_day_jumps_a_week():
    # Friday 2024-03-15, next Friday (4) is 2024-03-22
    assert next_weekday(date(2024, 3, 15), 4) == date(2024, 3, 22)


def test_next_weekday_wraps_into_next_week():
    # Friday 2024-03-15, next Wednesday (2) is 2024-03-20
    assert next_weekday(date(2024, 3, 15), 2) == date(2024, 3, 20)


def test_next_weekday_accepts_datetime():
    # Same rule but input is a datetime; result is a date
    result = next_weekday(datetime(2024, 3, 15, 14, 0), 0)
    assert result == date(2024, 3, 18)


# ---------- parse_datetime ----------

def test_parse_datetime_full_timestamp():
    assert parse_datetime("2024-03-15 14:23:09") == datetime(2024, 3, 15, 14, 23, 9)


def test_parse_datetime_without_seconds():
    assert parse_datetime("2024-03-15 14:23") == datetime(2024, 3, 15, 14, 23)


def test_parse_datetime_date_only():
    assert parse_datetime("2024-03-15") == datetime(2024, 3, 15)


def test_parse_datetime_slash_format():
    assert parse_datetime("03/15/2024") == datetime(2024, 3, 15)


def test_parse_datetime_unknown_raises():
    with pytest.raises(ValueError):
        parse_datetime("March 15, 2024")


def test_parse_datetime_error_mentions_string():
    with pytest.raises(ValueError) as exc:
        parse_datetime("not a date")
    assert "not a date" in str(exc.value)
