"""Module 6 capstone: small text-analysis toolkit using sets and tuples.

Implement the four functions below. You may use only the Python standard
library. See README.md for the full spec, examples, and hints.
"""
from __future__ import annotations


# Punctuation characters to strip from each word before comparing.
PUNCTUATION = ".,!?;:\"'()"


def unique_words(text: str) -> set[str]:
    """Return the set of unique words in `text`.

    Words are lowercased, and the characters in `PUNCTUATION` are removed
    from each word. Empty strings should not end up in the result.
    """
    raise NotImplementedError


def shared_words(text_a: str, text_b: str) -> set[str]:
    """Return the set of words that appear in BOTH `text_a` and `text_b`.

    Should be case-insensitive and punctuation-stripped (reuse `unique_words`).
    """
    raise NotImplementedError


def only_in_first(text_a: str, text_b: str) -> set[str]:
    """Return the set of words that appear in `text_a` but NOT in `text_b`.

    Should be case-insensitive and punctuation-stripped (reuse `unique_words`).
    """
    raise NotImplementedError


def word_positions(text: str) -> list[tuple[str, int]]:
    """Return a list of `(word, index)` tuples, one per word in `text`.

    Words are lowercased and have punctuation stripped, in the order they
    appear in the original text. Index starts at 0 for the first word.
    """
    raise NotImplementedError
