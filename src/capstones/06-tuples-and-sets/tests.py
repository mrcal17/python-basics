from __future__ import annotations

from starter import (
    unique_words,
    shared_words,
    only_in_first,
    word_positions,
)


# ---------- unique_words ----------

def test_unique_words_basic():
    assert unique_words("cat dog bird") == {"cat", "dog", "bird"}


def test_unique_words_drops_duplicates():
    assert unique_words("cat cat cat dog") == {"cat", "dog"}


def test_unique_words_is_case_insensitive():
    assert unique_words("Hello hello HELLO") == {"hello"}


def test_unique_words_strips_punctuation():
    assert unique_words("hello, world!") == {"hello", "world"}


def test_unique_words_handles_mixed_punctuation():
    assert unique_words('He said: "Wait!" (really?)') == {"he", "said", "wait", "really"}


def test_unique_words_empty_string():
    assert unique_words("") == set()


def test_unique_words_returns_a_set():
    assert isinstance(unique_words("a b c"), set)


# ---------- shared_words ----------

def test_shared_words_basic():
    assert shared_words("cats and dogs", "dogs and birds") == {"and", "dogs"}


def test_shared_words_case_insensitive():
    assert shared_words("Hello World", "hello there") == {"hello"}


def test_shared_words_no_overlap():
    assert shared_words("a b c", "d e f") == set()


def test_shared_words_ignores_punctuation():
    assert shared_words("cat, dog!", "dog; bird.") == {"dog"}


def test_shared_words_returns_a_set():
    assert isinstance(shared_words("a b", "b c"), set)


# ---------- only_in_first ----------

def test_only_in_first_basic():
    assert only_in_first("cats and dogs", "dogs and birds") == {"cats"}


def test_only_in_first_everything_shared():
    assert only_in_first("a b c", "c b a") == set()


def test_only_in_first_nothing_shared():
    assert only_in_first("x y z", "a b c") == {"x", "y", "z"}


def test_only_in_first_is_not_symmetric():
    # only_in_first(A, B) is different from only_in_first(B, A)
    a = "cats and dogs"
    b = "dogs and birds"
    assert only_in_first(a, b) != only_in_first(b, a)


# ---------- word_positions ----------

def test_word_positions_basic():
    assert word_positions("The cat sat") == [("the", 0), ("cat", 1), ("sat", 2)]


def test_word_positions_keeps_duplicates():
    # unlike unique_words, positions should list every occurrence
    assert word_positions("yes no yes") == [("yes", 0), ("no", 1), ("yes", 2)]


def test_word_positions_strips_punctuation():
    assert word_positions("Hello, world!") == [("hello", 0), ("world", 1)]


def test_word_positions_returns_list_of_tuples():
    result = word_positions("one two")
    assert isinstance(result, list)
    assert all(isinstance(item, tuple) and len(item) == 2 for item in result)


def test_word_positions_empty_string():
    assert word_positions("") == []
