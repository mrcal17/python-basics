## Module 10 Capstone: `math_helpers.py`

## Goal

Build a small geometry / math helper module. By the end of this exercise, `math_helpers.py` exposes six functions with type hints and docstrings, each doing one well-defined job and validating its inputs. No classes, no user interface — just a tidy collection of well-behaved functions you could import from anywhere.

## Why it matters

Every useful Python codebase eventually grows a folder of "helpers" — small, focused functions that compute one thing, document what they do, and complain when given bad input. Writing six of them is a beginner exercise, but the habits you practise are the ones that separate hobby code from code other people can actually use: clear function signatures, type hints, docstrings, and raising the right exception with a useful message.

## Required functions

Implement each of the following in `math_helpers.py`. Every function must have type hints on its parameters and return value, and a docstring explaining what it does.

- `area_circle(radius: float) -> float` — return the area of a circle with the given radius. Use `math.pi`. Raise `ValueError` if `radius` is negative.
- `area_rectangle(width: float, height: float) -> float` — return `width * height`. Raise `ValueError` if either is negative.
- `area_triangle(base: float, height: float) -> float` — return `(1/2) * base * height`. Raise `ValueError` if either is negative.
- `perimeter_rectangle(width: float, height: float) -> float` — return `2 * (width + height)`. Raise `ValueError` if either is negative.
- `distance(x1: float, y1: float, x2: float, y2: float) -> float` — return the Euclidean distance between `(x1, y1)` and `(x2, y2)`. No validation needed; coordinates can be negative.
- `is_right_triangle(a: float, b: float, c: float, tolerance: float = 1e-9) -> bool` — return `True` if the three side lengths satisfy the Pythagorean theorem within the given tolerance, treating the longest side as the hypotenuse. Raise `ValueError` if any side is negative or zero.

## Rules

- Python 3.12+.
- Standard library only (you may `import math`).
- Every function must have type hints and a docstring.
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
<summary>Hint 1 — the `math` module</summary>

You will need `math.pi` for `area_circle`, and `math.sqrt` or the `**0.5` exponent for `distance`. `import math` at the top of the file is all you need.

</details>

<details>
<summary>Hint 2 — raising ValueError with a message</summary>

`raise ValueError("radius cannot be negative")`. Short, specific messages help whoever has to debug later. One `raise` per bad condition is fine.

</details>

<details>
<summary>Hint 3 — Euclidean distance</summary>

The formula for the distance between `(x1, y1)` and `(x2, y2)` is the square root of `(x2 - x1)**2 + (y2 - y1)**2`. The variable names in that formula won't match your parameter names; map them yourself. `math.hypot(dx, dy)` also works and is numerically nicer, but plain arithmetic is fine for this exercise.

</details>

<details>
<summary>Hint 4 — right triangle check</summary>

Sort the three sides so the largest is last, then compare the sum of the squares of the two shorter sides with the square of the longest. Use `abs(left - right) <= tolerance` to compare floats (floating-point equality is unreliable).

</details>

<details>
<summary>Hint 5 — docstring shape</summary>

A one-line summary is enough for most of these: `"""Return the area of a circle with the given radius."""`. For functions that raise, mention it: `"""Return the area of a rectangle. Raises ValueError on negative inputs."""`.

</details>
