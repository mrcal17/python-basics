## Module 4 Capstone: `calculator.py`

## Goal

Build a small, honest calculator module. By the end of this exercise, `calculator.py` exposes six functions that do arithmetic correctly and fail loudly when given bad input. No classes, no UI — just well-behaved functions you could import into any other program.

## Why it matters

Every numeric library, every data-analysis pipeline, every game physics engine — they all bottom out in code that does arithmetic on Python numbers. Writing correct functions for `add`, `subtract`, `multiply`, `divide`, `power`, and `average` is a beginner exercise, but the skills you practice are the same ones you will use forever: choosing good function signatures, handling edge cases (division by zero, empty lists), and raising the right exceptions with clear messages. A "trivial" calculator that handles errors cleanly is better code than a "clever" one that crashes or returns silent garbage.

## Required functions

Implement each of the following in `calculator.py`:

- `add(a, b)` — return `a + b`.
- `subtract(a, b)` — return `a - b`.
- `multiply(a, b)` — return `a * b`.
- `divide(a, b)` — return `a / b`, but raise `ZeroDivisionError` with a clear message when `b == 0`.
- `power(base, exp)` — return `base ** exp`.
- `average(numbers)` — given a list of numbers, return their arithmetic mean as a `float`. Raise `ValueError` with a clear message when the list is empty.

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
<summary>Hint 1 — raising an exception with a message</summary>

The syntax is `raise ExceptionType("your message here")`. For example, `raise ZeroDivisionError("cannot divide by zero")`. The message is just a string and should be short and specific.

</details>

<details>
<summary>Hint 2 — checking for an empty list</summary>

The Pythonic idiom is `if not numbers:`. An empty list is "falsy" in Python, so `not []` is `True`. You do not need `if len(numbers) == 0:` (though it also works).

</details>

<details>
<summary>Hint 3 — computing an average</summary>

`sum(numbers) / len(numbers)` — that is the whole formula. `sum` and `len` are built-ins and you do not need to import anything. The `/` operator always returns a float, so you do not need to convert explicitly.

</details>

<details>
<summary>Hint 4 — `power` is just `**`</summary>

Do not import `math.pow` — it exists but always returns a float, and for this exercise plain `**` is simpler and preserves the input type (integer inputs give integer outputs).

</details>
