# Module 1 Capstone: `greeter`

## Goal

Write a small program that builds a personalized greeting for a given name, in one of three styles: plain, enthusiastic, or formal. You will implement a single function, `greet(name, style)`, that returns the right greeting as a string. The tests check each style.

This capstone is deliberately tiny. The point is to get comfortable with the three things this module introduced — writing Python in a `.py` file, using the `print` function (or in this case, `return`-ing strings that a caller could print), and running your code — without juggling anything else.

## Why it matters

Every nontrivial Python program is built out of small functions that take some input and return some output. This exercise is the smallest such function we can reasonably write: one input name, one input style, one output string. Getting this right — including the subtle bits like matching text exactly — builds the reflexes you will use for the rest of the course.

## What to build

Open `greeter.py` and fill in the body of `greet(name, style)`. The function receives two arguments:

- `name` — a string, the name of the person to greet.
- `style` — a string, one of `"plain"`, `"enthusiastic"`, or `"formal"`.

It must return the following strings (exactly, character for character):

- **plain:** `"Hello, <name>."` — for example, `greet("Alice", "plain")` returns `"Hello, Alice."`
- **enthusiastic:** `"HELLO, <name>!!!"` — the word HELLO is uppercase, followed by three exclamation marks. `greet("Alice", "enthusiastic")` returns `"HELLO, Alice!!!"`
- **formal:** `"Good day, <name>. It is a pleasure to meet you."` — for example, `greet("Alice", "formal")` returns `"Good day, Alice. It is a pleasure to meet you."`

If `style` is not one of the three recognized values, raise a `ValueError` with a helpful message.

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
<summary>Hint 1 — building the result string</summary>

You can build a string by concatenating smaller strings with `+`, like `"Hello, " + name + "."`. That works, and for this exercise it is perfectly fine. A cleaner option is an **f-string** (we will cover these properly in a later module): prefix a string with `f` and put variables inside `{}`, e.g. `f"Hello, {name}."` — the value of `name` is substituted in. Either approach is acceptable for this capstone.

</details>

<details>
<summary>Hint 2 — choosing between styles</summary>

You need to pick different code paths based on the value of `style`. The simplest way is an `if` / `elif` / `else` chain: `if style == "plain": ... elif style == "enthusiastic": ... elif style == "formal": ... else: raise ValueError(...)`. If you haven't seen `if` yet, that's fine — the pattern should read almost like English.

</details>

<details>
<summary>Hint 3 — uppercasing text</summary>

Strings in Python have a built-in `.upper()` method that returns an all-uppercase version. You won't actually need it for this exercise (because `"HELLO"` is already uppercase in the literal), but it's the tool you'd reach for if you wanted to uppercase something like `name` instead.

</details>

<details>
<summary>Hint 4 — raising a ValueError</summary>

To raise an error in Python, write `raise ValueError("your message")`. The message should explain what went wrong — for example, `raise ValueError(f"Unknown style: {style!r}")`. The tests do not care about the exact message, only that a `ValueError` is raised.

</details>
