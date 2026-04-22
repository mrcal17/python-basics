# Module 11 Capstone: `log_analyzer.py`

## Goal

Build a small collection of functions that read, summarize, and filter plain-text log files. This is real, practical file I/O: read text off disk, count things, extract things, and write a summary back to a new file. By the end of this capstone, you will have internalized the `with open(...)` idiom and the three most common ways to read a file.

## Why it matters

Log files are everywhere — web servers, build systems, machine-learning training runs, your own scripts. When something goes wrong, the first thing you do is open the log and look for the word `ERROR`. Writing a tiny tool to do that for you (count the errors, summarize the log, pull out matching lines) is one of the most useful things you can build as soon as you know how files work. The same patterns apply to any text file you will ever process.

## Required functions

Implement each of the following in `starter.py`:

- `read_log(path)` — open the file at `path` for reading, and return a **list of strings**, one per line, with trailing newlines stripped. Empty files should return an empty list.

- `count_errors(path)` — return the number of lines in the file that contain the substring `"ERROR"` (case-sensitive). A line counts once even if the word `ERROR` appears in it multiple times.

- `write_summary(in_path, out_path)` — read the log at `in_path`, and write a three-line summary to the file at `out_path` with exactly this format:

  ```
  lines: <total line count>
  errors: <number of lines containing "ERROR">
  longest: <content of the longest line, newline-stripped>
  ```

  If the file is empty, `longest` should be the empty string (so the third line is literally `longest: `).

- `filter_lines(path, keyword)` — return a list of every line in the file (newline-stripped) that contains `keyword` as a substring. Preserve the order they appeared in the file.

## Rules

- Python 3.12+.
- Standard library only.
- Use a `with` statement every time you open a file.
- All tests in `tests.py` must pass.
- Do not modify `tests.py`.

## How to run

From this capstone directory:

```
python -m pytest tests.py -v
```

The tests use pytest's `tmp_path` fixture to write real files into a temporary directory — each test is isolated and nothing leaks onto your disk.

## Hints

Try the exercise first. Peek only when stuck.

<details>
<summary>Hint 1 — stripping newlines from read lines</summary>

When you iterate over a file or call `.readlines()`, each line comes with its trailing `\n` attached. Use the string method `.rstrip("\n")` (or `.rstrip()`, which removes all trailing whitespace) to clean it before storing.

</details>

<details>
<summary>Hint 2 — checking for a substring in a line</summary>

Python's `in` operator works on strings too: `"ERROR" in line` is `True` if the string `"ERROR"` appears anywhere inside `line`. You do not need regular expressions or anything fancier here.

</details>

<details>
<summary>Hint 3 — finding the longest line</summary>

`max()` accepts an iterable and an optional `key=` function. `max(lines, key=len)` returns the longest string in the list. If the list is empty, `max()` raises `ValueError` — guard against the empty-file case explicitly.

</details>

<details>
<summary>Hint 4 — sharing code across the functions</summary>

`count_errors`, `write_summary`, and `filter_lines` all need to read the file's lines first. It is fine (and clean) to have them call `read_log(path)` internally rather than duplicate the open-read-strip dance. Small helpers composing into bigger behaviors is the whole point of functions.

</details>
