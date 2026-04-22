from __future__ import annotations

import pytest

from starter import greet


# ---------- plain ----------

def test_plain_alice():
    assert greet("Alice", "plain") == "Hello, Alice."


def test_plain_bob():
    assert greet("Bob", "plain") == "Hello, Bob."


def test_plain_empty_name():
    assert greet("", "plain") == "Hello, ."


# ---------- enthusiastic ----------

def test_enthusiastic_alice():
    assert greet("Alice", "enthusiastic") == "HELLO, Alice!!!"


def test_enthusiastic_bob():
    assert greet("Bob", "enthusiastic") == "HELLO, Bob!!!"


def test_enthusiastic_three_exclamations():
    # Exactly three exclamation marks, not two and not four.
    result = greet("X", "enthusiastic")
    assert result.endswith("!!!")
    assert not result.endswith("!!!!")


def test_enthusiastic_name_not_uppercased():
    # HELLO is upper; the name itself should be preserved as given.
    assert greet("alice", "enthusiastic") == "HELLO, alice!!!"


# ---------- formal ----------

def test_formal_alice():
    expected = "Good day, Alice. It is a pleasure to meet you."
    assert greet("Alice", "formal") == expected


def test_formal_bob():
    expected = "Good day, Bob. It is a pleasure to meet you."
    assert greet("Bob", "formal") == expected


def test_formal_contains_both_sentences():
    result = greet("Zelda", "formal")
    assert "Good day, Zelda." in result
    assert "It is a pleasure to meet you." in result


# ---------- return type ----------

def test_plain_returns_string():
    assert isinstance(greet("Alice", "plain"), str)


def test_enthusiastic_returns_string():
    assert isinstance(greet("Alice", "enthusiastic"), str)


def test_formal_returns_string():
    assert isinstance(greet("Alice", "formal"), str)


# ---------- unknown style ----------

def test_unknown_style_raises_value_error():
    with pytest.raises(ValueError):
        greet("Alice", "shouting")


def test_another_unknown_style_raises_value_error():
    with pytest.raises(ValueError):
        greet("Alice", "")


def test_typo_in_style_raises_value_error():
    with pytest.raises(ValueError):
        greet("Alice", "Plain")  # capital P is not one of the accepted values


# ---------- variety of names ----------

def test_plain_with_spaces_in_name():
    assert greet("Mary Jane", "plain") == "Hello, Mary Jane."


def test_enthusiastic_with_spaces_in_name():
    assert greet("Mary Jane", "enthusiastic") == "HELLO, Mary Jane!!!"


def test_formal_with_spaces_in_name():
    expected = "Good day, Mary Jane. It is a pleasure to meet you."
    assert greet("Mary Jane", "formal") == expected
