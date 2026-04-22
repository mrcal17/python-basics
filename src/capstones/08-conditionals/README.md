# Capstone: Grade Calculator

This capstone puts the module's conditional-flow tools to work: `if` / `elif` / `else`, comparison operators, boolean logic, and the truthiness idioms. You will build a small module that converts numeric test scores into letter grades and descriptions.

## What you are building

A file named `grade_calculator.py` with three functions:

### 1. `letter_grade(score)`

Takes a numeric score and returns the letter grade as a string, using the standard grading bands:

| Score range   | Letter |
|---------------|--------|
| 90 - 100      | `"A"`  |
| 80 - 89       | `"B"`  |
| 70 - 79       | `"C"`  |
| 60 - 69       | `"D"`  |
| below 60      | `"F"`  |

The score must be in the range 0 - 100 inclusive. If the caller passes a score outside that range (negative, or above 100), raise `ValueError`.

- `letter_grade(95)` returns `"A"`
- `letter_grade(90)` returns `"A"`    (exactly 90 is an A)
- `letter_grade(89)` returns `"B"`    (exactly 89 is a B)
- `letter_grade(60)` returns `"D"`
- `letter_grade(59)` returns `"F"`
- `letter_grade(0)` returns `"F"`
- `letter_grade(100)` returns `"A"`
- `letter_grade(-1)` raises `ValueError`
- `letter_grade(101)` raises `ValueError`

### 2. `pass_fail(score, threshold=60)`

Takes a numeric score and returns `True` if the score is at or above the passing threshold, otherwise `False`. The threshold defaults to `60` but can be overridden by the caller.

- `pass_fail(75)` returns `True`
- `pass_fail(60)` returns `True`    (exactly at the threshold passes)
- `pass_fail(59)` returns `False`
- `pass_fail(50, threshold=40)` returns `True`

This function does **not** need to validate that `score` is in 0 - 100. Just compare against the threshold.

### 3. `describe(score)`

Takes a numeric score and returns a one-word description of how the student is doing:

| Score range   | Description    |
|---------------|----------------|
| 90 and above  | `"excellent"`  |
| 75 - 89       | `"good"`       |
| 60 - 74       | `"passing"`    |
| below 60      | `"failing"`    |

- `describe(95)` returns `"excellent"`
- `describe(80)` returns `"good"`
- `describe(65)` returns `"passing"`
- `describe(40)` returns `"failing"`

Like `pass_fail`, `describe` does not need to validate its input.

## Getting started

1. Open `grade_calculator.py`. The function signatures are provided; fill in the bodies.
2. Run the tests with `python -m pytest tests.py -v` from inside the capstone directory. (If you do not have pytest installed, `pip install pytest` will do it.)
3. Iterate until all tests pass.

## Hints

- For `letter_grade`, think carefully about the *order* of your `elif` branches. If you put `score >= 60` at the top, it will match 95 as well — and the "A" branch will never be reached.
- Raising a `ValueError` looks like `raise ValueError("score must be 0-100")`. Do the range check before any of the grading logic.
- `pass_fail` can be written as a single-line function — one comparison and a `return`. (Think about what the result of `score >= threshold` already is.)
- `describe` follows the same pattern as `letter_grade`: a chain of `elif` branches, narrowest-first.
