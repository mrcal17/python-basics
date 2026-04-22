# Module 3 Capstone: `name_formatter`

## Goal

Write three small functions that each do one tidy piece of text processing on people's names. The capstone is not about clever tricks — it is about getting comfortable with the string tools you met in this module: slicing, `.split()`, `.join()`, `.strip()`, f-strings, and the handful of case-conversion methods.

## Why it matters

Formatting names, email addresses, and titles is the "hello world" of real-world text processing. Almost every application you will ever write has to take a name that a human typed in (possibly with extra spaces, possibly in all caps, possibly with only a first name) and turn it into something presentable. Building these three functions by hand — with no imports, no external libraries — is the exercise that builds the intuition you will need later for far more complicated text tasks.

## Required functions

Implement each of the following in `starter.py`:

- `initials(full_name: str) -> str` — take a name like `"Ada Lovelace"` and return the capitalized initials separated by dots, followed by a trailing dot. For example, `"Ada Lovelace"` becomes `"A.L."`, and `"grace hopper"` becomes `"G.H."`. A single-word name like `"Madonna"` becomes `"M."`. The input may have extra whitespace around the edges, which must be stripped. An empty input (or a string that is only whitespace) must raise `ValueError`.

- `format_email(first: str, last: str, domain: str) -> str` — build a lowercase email address of the form `"first.last@domain"`. For example, `format_email("Ada", "Lovelace", "example.com")` returns `"ada.lovelace@example.com"`. All three parts must be stripped of surrounding whitespace and lowercased. Any of the three parts being empty (after stripping) must raise `ValueError`.

- `title_case(sentence: str) -> str` — return a copy of the input sentence in which every word starts with an upper-case letter and the rest of the word is lower-case. For example, `"hello WORLD from python"` becomes `"Hello World From Python"`. Words are separated by whitespace; a single space must appear between words in the output. Extra leading or trailing whitespace in the input must be stripped. An empty input (or whitespace-only input) must raise `ValueError`. **Do not use the built-in `str.title()` method** — it has surprising behaviour with apostrophes (e.g. `"don't".title()` becomes `"Don'T"`). Build the result yourself using `.split()`, `.upper()`, `.lower()`, slicing, and `.join()`.

## Rules

- Python 3.12+.
- Standard library only (in fact, no imports needed at all).
- All tests in `tests.py` must pass.
- Do not modify `tests.py`.
- Do not use `str.title()` in `title_case`.

## How to run

From this capstone directory:

```
python -m pytest tests.py -v
```

## Hints

Try the exercise first. Peek only when stuck.

<details>
<summary>Hint 1 — splitting a name into pieces</summary>

Calling `.split()` with no argument on a string breaks it into a list of words, treating any run of whitespace as the separator and automatically ignoring leading and trailing whitespace. This is exactly what you want for both `initials` and `title_case`.

</details>

<details>
<summary>Hint 2 — grabbing the first character of a word, capitalized</summary>

For any non-empty word `w`, `w[0].upper()` is the first character in upper case. You can then assemble the initials with a list comprehension (or an ordinary `for` loop) and then `.join(...)` the results.

</details>

<details>
<summary>Hint 3 — capitalizing a single word without `.title()`</summary>

The standard idiom for "uppercase first letter, lowercase the rest" is `word[0].upper() + word[1:].lower()`. Apply it to every word produced by `.split()`, then `" ".join(...)` the results back into a sentence.

</details>

<details>
<summary>Hint 4 — checking for empty input</summary>

After stripping, an empty string is falsy — `not s.strip()` is `True` when `s` contains nothing but whitespace (or is already empty). That is the shortest way to decide when to raise `ValueError`.

</details>
