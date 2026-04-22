# Module 13 Capstone: `date_utils`

## Goal

Build a small library of date and time helpers on top of Python's standard `datetime` module. By the end, your file `date_utils.py` will expose a handful of functions that parse strings, compute relative dates, format dates in different styles, and answer common questions like "is this a weekend?" and "when is the next Monday?"

This is exactly the kind of module you'd write early in any real project: a thin, well-tested layer over a standard-library module, with a handful of focused helpers.

## Why it matters

`datetime` is powerful, but its API is verbose. In production code, you rarely scatter `datetime.strptime(s, "%Y-%m-%d")` calls everywhere — you write one `parse_date(s)` helper and call it. Every working codebase has its own small pile of date helpers, and they always look roughly like this. Practicing the pattern here means you'll build your own without friction in future projects.

Along the way you'll exercise the concepts from this module: importing from the standard library, writing a file that can be imported from another file, and (in the main script) guarding demo code behind `if __name__ == "__main__":`.

## Required functions

Implement each of the following in `starter.py` (the file name will be `date_utils.py` in real life, but inside this capstone it stays as `starter.py` so the tests can find it):

- `days_until(date_str, today=None)` — parse `date_str` in the format `"YYYY-MM-DD"` and return the number of whole days from `today` until that date. If `today` is not given, use `date.today()`. Returns a positive integer if the date is in the future, `0` if it's today, and a negative integer if it's in the past. `today` may be passed as a `date` for testability.

- `format_date(dt, style)` — given a `date` or `datetime` `dt` and a style string, return a formatted string. Supported styles:
  - `"short"` — `"03/15/2024"` (MM/DD/YYYY)
  - `"long"` — `"March 15, 2024"`
  - `"iso"` — `"2024-03-15"`
  Any other style should raise `ValueError`.

- `is_weekend(dt)` — given a `date` or `datetime`, return `True` if it's a Saturday or Sunday, `False` otherwise.

- `next_weekday(dt, weekday)` — given a `date` or `datetime` and a target weekday as an integer in the range 0..6 (Monday=0, Sunday=6, matching `dt.weekday()`), return the `date` of the *next* occurrence of that weekday strictly after `dt`. If `dt` is already a Monday and you ask for the next Monday, you get the Monday one week later (never the same day).

- `parse_datetime(s)` — given a string, try to parse it as a `datetime` using each of these formats in order, returning the first successful parse:
  1. `"%Y-%m-%d %H:%M:%S"` — e.g. `"2024-03-15 14:23:09"`
  2. `"%Y-%m-%d %H:%M"` — e.g. `"2024-03-15 14:23"`
  3. `"%Y-%m-%d"` — e.g. `"2024-03-15"`
  4. `"%m/%d/%Y"` — e.g. `"03/15/2024"`

  If none of them match, raise `ValueError` with a message that includes the offending string.

## Rules

- Python 3.12+.
- Standard library only — no pip-installed packages.
- All tests in `tests.py` must pass.
- Do not modify `tests.py`.
- The `today` argument in `days_until` exists specifically so tests can pin "today" to a fixed date. Respect it.

## How to run

From this capstone directory:

```
python -m pytest tests.py -v
```

## Hints

Try the exercise first. Peek only when stuck.

<details>
<summary>Hint 1 — parsing YYYY-MM-DD</summary>

Use `datetime.strptime(date_str, "%Y-%m-%d")` to turn the string into a `datetime`. Then call `.date()` on the result if you want a `date` instead of a `datetime` — they're different types, and mixing them when subtracting can cause confusion.

</details>

<details>
<summary>Hint 2 — subtracting dates</summary>

`date` minus `date` gives a `timedelta`. The `.days` attribute of a `timedelta` is an integer: positive if the left operand was later, negative if the right operand was later. That's exactly what `days_until` wants.

</details>

<details>
<summary>Hint 3 — the weekday number</summary>

`dt.weekday()` returns 0 for Monday through 6 for Sunday. Saturday is 5, Sunday is 6. So `is_weekend(dt)` is essentially a check that `dt.weekday()` is either 5 or 6.

</details>

<details>
<summary>Hint 4 — "next" weekday arithmetic</summary>

If `dt.weekday()` is Monday (0) and you want the next Monday, the answer is 7 days later. In general, the number of days to add is:

```
days_ahead = (weekday - dt.weekday()) % 7
if days_ahead == 0:
    days_ahead = 7
```

Then add `timedelta(days=days_ahead)`. Careful: `next_weekday` should always return a date *strictly after* `dt`, so if you'd land on the same day, bump forward a week.

</details>

<details>
<summary>Hint 5 — trying multiple formats</summary>

`datetime.strptime` raises `ValueError` when the format doesn't match. Use a `try` / `except ValueError` inside a loop over the list of formats. On success, return immediately. After the loop, if none matched, raise your own `ValueError`.

</details>
