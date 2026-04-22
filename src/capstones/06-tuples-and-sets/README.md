# Module 6 Capstone: `word_counter`

## Goal

Build a small toolkit of functions that analyze short pieces of text using the two collections you just learned about: **sets** (for unique words and for comparing documents) and **tuples** (for pairing words with positions). By the end you will have four functions in `word_counter.py` that together can answer questions like "which words are in both of these documents?" and "which words are unique to the first one?" — all in a handful of lines thanks to Python's built-in set operations.

## Why it matters

Text is everywhere: chat logs, reviews, tweets, documentation, book chapters. The problems you will solve in this capstone — "find the unique words," "find the words shared between two documents," "find words that only appear in one of them" — are building blocks for search, spam detection, plagiarism checking, and a lot of basic natural language work. They are also the textbook example of when sets are the right tool: the ordering of words inside a document does not matter for these questions, duplicates are noise, and set operators (`&`, `-`) let you compare two documents in a single character.

## What to build

Open `starter.py` and implement the four functions below. You may use only the Python standard library — in particular, the built-in `str` methods are enough to strip punctuation (hint: look at `str.translate` together with `str.maketrans`, or use `str.replace` in a loop). You do **not** need any external NLP libraries.

### `unique_words(text: str) -> set[str]`

Return a **set** of the unique words in `text`, lowercased and with surrounding punctuation stripped. "Words" for the purposes of this exercise are whatever you get by splitting on whitespace after stripping punctuation.

- Case should not matter: `"Hello"` and `"hello"` are the same word.
- Punctuation attached to a word (like `hello,` or `world!`) should not end up in the set — those should become `hello` and `world`.
- An empty string should return an empty set.
- Punctuation to strip: `.`, `,`, `!`, `?`, `;`, `:`, `"`, `'`, `(`, `)`.

Example:

```python
unique_words("Hello, hello world!")  # {"hello", "world"}
```

### `shared_words(text_a: str, text_b: str) -> set[str]`

Return the set of words that appear in **both** `text_a` and `text_b` (case-insensitive, punctuation stripped — use `unique_words` internally). This should be a single line once you have `unique_words` written.

Example:

```python
shared_words("cats and dogs", "dogs and birds")  # {"and", "dogs"}
```

### `only_in_first(text_a: str, text_b: str) -> set[str]`

Return the set of words that appear in `text_a` but **not** in `text_b`.

Example:

```python
only_in_first("cats and dogs", "dogs and birds")  # {"cats"}
```

### `word_positions(text: str) -> list[tuple[str, int]]`

Return a list of `(word, index)` tuples, one per word in the text, in the order the words appear. Again, lowercase each word and strip the punctuation listed above. Index starts at 0 for the first word.

Example:

```python
word_positions("The cat sat")
# [("the", 0), ("cat", 1), ("sat", 2)]
```

Hint: this is a natural fit for `enumerate` combined with tuple building.

## Rules

- Python 3.12+.
- Standard library only.
- All tests in `tests.py` must pass.
- Do not modify `tests.py`.

## How to run

From this capstone directory:

```
python -m pytest tests.py -v
```

## Hints

Try the exercise first. Peek only when stuck.

<details>
<summary>Hint 1 — stripping punctuation from one word</summary>

If `word` is a string like `"hello,"`, you want to end up with `"hello"`. One simple approach is to define a string of characters to strip and loop:

```python
PUNCT = ".,!?;:\"'()"
def clean(word):
    for ch in PUNCT:
        word = word.replace(ch, "")
    return word.lower()
```

A slicker one-liner uses `str.translate` with `str.maketrans("", "", PUNCT)`, but the loop version is totally fine.

</details>

<details>
<summary>Hint 2 — from `clean` to `unique_words`</summary>

Once you have a `clean` helper, `unique_words` is essentially: split the text on whitespace, clean each word, drop any empties, and build a set. A set comprehension `{clean(w) for w in text.split() if clean(w)}` does it all in one line.

</details>

<details>
<summary>Hint 3 — shared and only-in-first with set operators</summary>

You already know the operators: `&` for intersection, `-` for difference. Both `shared_words` and `only_in_first` should be one-line implementations that call `unique_words` on each argument and then apply an operator. If you find yourself writing a loop, there is an easier way.

</details>

<details>
<summary>Hint 4 — `word_positions` with `enumerate`</summary>

`enumerate(seq)` yields `(index, item)` pairs as you loop. Combined with a list comprehension, you can build the result in one line. Be careful about the order of the tuple — the tests expect `(word, index)`, not `(index, word)`.

</details>
