# Module 14 Capstone: `safe_calculator`

## Goal

Build a small calculator module whose functions **handle errors gracefully**. Some helpers return `None` when the input is unusable, others raise a specific exception with a clear message. Your job is to decide, for each function, which strategy matches its contract — and then implement it so the tests pass.

This is the practical exercise for everything in the module: reading tracebacks, catching specific exception types with `try` / `except`, and raising the right exception type yourself when something is genuinely wrong.

## Why it matters

Most beginner programs fail by crashing at the first unexpected input. Writing even a tiny module with disciplined error handling is what moves you past that. You will use these two patterns — "catch and return a sentinel" and "detect and raise a specific exception" — every day once you start writing code that other code calls.

## What to build

Create four functions in `starter.py`:

### `safe_divide(a, b) -> float | None`

Divide `a` by `b` and return the result as a float.

- If `b == 0`, return `None` (sentinel — missing-result case).
- Do **not** raise; callers of this function use `None` as the "could not divide" signal.
- You may assume `a` and `b` are numeric (no need to validate types).

### `parse_number(s: str) -> int | float`

Parse `s` as a number.

- If `s` is a valid integer literal (e.g. `"42"`, `"-3"`), return an `int`.
- If `s` is a valid float literal (e.g. `"3.14"`, `"-0.5"`), return a `float`.
- If `s` is neither, **raise `ValueError`** with a message that includes the offending input — for example, `"could not parse number: 'hello'"`.
- Note: every valid int literal is also a valid float literal (e.g. `float("42") == 42.0`). Your job is to prefer `int` when possible.

### `safe_index(lst, i) -> Any | None`

Return `lst[i]` if the index is valid, or `None` if it is out of range.

- Use `try` / `except IndexError:` — not a manual length check. (Length checks miss the subtle negative-index cases; catching the exception is the clean way.)
- Negative indices that *are* in range (e.g. `-1` for a non-empty list) should work normally.

### `evaluate(expr_str: str) -> int`

A tiny calculator that evaluates an expression of the form `"<int> + <int>"` or `"<int> - <int>"`. For example:

```
evaluate("3 + 4")   # 7
evaluate("10 - 2")  # 8
evaluate("-5 + 2")  # -3
```

- Whitespace around the operator is flexible — `"3+4"` and `"3 + 4"` should both work.
- **Only `+` and `-` are supported.** Anything else (missing operator, multiple operators, non-integer operands, an unsupported operator like `*`, an empty string) must `raise ValueError` with a descriptive message.
- Do **not** use `eval()` — that is a security hazard and defeats the point of the exercise.
- You will want to use `parse_number` inside this function — but note that `evaluate` is integers-only, so you should reject float operands.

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
<summary>Hint 1 — safe_divide is one line inside a try</summary>

`safe_divide` is the textbook "catch and return sentinel" pattern. The body is essentially:

```
try:
    return a / b
except ZeroDivisionError:
    return None
```

You could also check `if b == 0: return None` as a guard — both work. The `try` version is arguably more idiomatic because it delegates "what counts as division by zero" to Python.

</details>

<details>
<summary>Hint 2 — parse_number: try int first, fall back to float</summary>

Call `int(s)` inside a `try`; if it raises `ValueError`, try `float(s)` inside another `try`; if *that* raises too, raise your own `ValueError` with a clear message. This is an example of a function where the two `try` blocks are *not* a code smell — they are modelling two distinct parsing attempts, and each might legitimately fail.

Mind the whitespace: `int("  42  ")` succeeds because `int()` strips surrounding whitespace. The tests assume you inherit that behaviour (no need to strip yourself).

</details>

<details>
<summary>Hint 3 — safe_index: do NOT use `if i < len(lst)`</summary>

Manual length checks look tempting but are wrong for negative indices — `lst[-1]` is valid when the list is non-empty, and writing the check by hand is fiddly. Just let Python tell you:

```
try:
    return lst[i]
except IndexError:
    return None
```

</details>

<details>
<summary>Hint 4 — evaluate: split and validate each piece</summary>

Strategy: find the operator, split into left and right parts, parse each as `parse_number`, check each is an `int`, then add or subtract.

Finding the operator is the trickiest bit because `-` can also appear as a unary sign on the operands (e.g. `"-5 + 2"`). A robust approach: strip the whole string, remember whether it starts with `-` (a unary sign on the first operand), then scan the rest for the next `+` or `-` — that is your binary operator.

Every validation failure should end with `raise ValueError("informative message: <the input>")`. The tests do not pin the exact message text — they just verify that `ValueError` is raised for each bad input shape.

</details>

<details>
<summary>Hint 5 — what counts as a "specific" except?</summary>

You will see `except IndexError:` and `except ValueError:` in reasonable solutions. You should *not* see `except Exception:` or a bare `except:` anywhere in your code — if either appears, step back and ask which specific exception type you are actually trying to handle. The whole point of this capstone is to match the error style to the situation.

</details>

## Reference

See `../../src/content/modules/14-errors-exceptions/` for the concept refreshers covering tracebacks, common error types, `try` / `except`, multiple clauses, and raising.
