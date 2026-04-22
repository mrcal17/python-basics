from __future__ import annotations

import pytest

from starter import initials, format_email, title_case


# ---------- initials ----------

def test_initials_two_words():
    assert initials("Ada Lovelace") == "A.L."


def test_initials_lowercases_get_capitalized():
    assert initials("grace hopper") == "G.H."


def test_initials_single_word():
    assert initials("Madonna") == "M."


def test_initials_three_words():
    assert initials("John Fitzgerald Kennedy") == "J.F.K."


def test_initials_strips_surrounding_whitespace():
    assert initials("   Ada Lovelace   ") == "A.L."


def test_initials_collapses_extra_internal_whitespace():
    # .split() with no argument handles runs of whitespace
    assert initials("Ada    Lovelace") == "A.L."


def test_initials_empty_raises():
    with pytest.raises(ValueError):
        initials("")


def test_initials_whitespace_only_raises():
    with pytest.raises(ValueError):
        initials("     ")


# ---------- format_email ----------

def test_format_email_basic():
    assert format_email("Ada", "Lovelace", "example.com") == "ada.lovelace@example.com"


def test_format_email_lowercases_all_parts():
    assert format_email("ADA", "LOVELACE", "EXAMPLE.COM") == "ada.lovelace@example.com"


def test_format_email_strips_whitespace():
    assert format_email("  Ada ", " Lovelace  ", " example.com ") == "ada.lovelace@example.com"


def test_format_email_empty_first_raises():
    with pytest.raises(ValueError):
        format_email("", "Lovelace", "example.com")


def test_format_email_whitespace_only_last_raises():
    with pytest.raises(ValueError):
        format_email("Ada", "   ", "example.com")


def test_format_email_empty_domain_raises():
    with pytest.raises(ValueError):
        format_email("Ada", "Lovelace", "")


# ---------- title_case ----------

def test_title_case_basic():
    assert title_case("hello world") == "Hello World"


def test_title_case_mixed_input_casing():
    assert title_case("hello WORLD from python") == "Hello World From Python"


def test_title_case_single_word():
    assert title_case("python") == "Python"


def test_title_case_strips_surrounding_whitespace():
    assert title_case("  hello world  ") == "Hello World"


def test_title_case_empty_raises():
    with pytest.raises(ValueError):
        title_case("")


def test_title_case_whitespace_only_raises():
    with pytest.raises(ValueError):
        title_case("   \t  ")


def test_title_case_does_not_mangle_apostrophes():
    # str.title() would give "Don'T Stop" — we want "Don't Stop"
    assert title_case("don't stop") == "Don't Stop"
