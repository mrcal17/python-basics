# Module 9 Capstone: FizzBuzz and Friends

## Goal

Write a handful of small functions that exercise the loops you just learned: `for`, `while`, `range`, and a first peek at generators. The centerpiece is **FizzBuzz**, a famous little programming exercise that is traditionally used in software-engineering job interviews as a smoke test — if you can write FizzBuzz, you can probably write a loop.

## Why it matters

Every function in this capstone is short. None of them is tricky on its own. But together, they make you practice the core loop shapes you'll use for the rest of your Python career:

- Walking through a range of numbers and making a decision per item.
- Accumulating a result in a list as you loop.
- Counting items that satisfy a condition.
- Using `while` when you don't know the iteration count up front.
- Writing a generator that hands out items one at a time.

Once these feel automatic, you have the loop fluency that makes everything else — data processing, parsing, simulation, iteration over APIs and files — feel approachable.

## What to build

Open `starter.py` and implement the four functions described below. Do not add any imports beyond Python's standard library.

### 1. `fizzbuzz(n)`

Return a list of strings for the numbers `1` through `n` (inclusive), replacing each number according to these rules:

- Multiples of **15** become the string `"FizzBuzz"`.
- Multiples of **3** (but not 15) become `"Fizz"`.
- Multiples of **5** (but not 15) become `"Buzz"`.
- Anything else becomes the number itself, as a string — e.g. `"1"`, `"2"`, `"4"`.

Examples:

```python
fizzbuzz(5)
# ['1', '2', 'Fizz', '4', 'Buzz']

fizzbuzz(15)
# ['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']

fizzbuzz(0)
# []
```

If `n` is `0` (or negative), return an empty list.

### 2. `fizzbuzz_generator(n)`

Same rules as `fizzbuzz`, but instead of returning a full list, **yield** one string at a time. The body of the function is almost identical to `fizzbuzz` — swap `result.append(x)` for `yield x` and drop the final `return result`.

Why bother? Because a generator produces values lazily, one at a time, without building the whole list in memory. For `n = 15` it does not matter; for `n = 1_000_000` it is the difference between instant and painful.

Generators are covered in depth in a later module; this is a teaser. You should still be able to loop over the result:

```python
for item in fizzbuzz_generator(5):
    print(item)
```

### 3. `count_evens(lst)`

Return the number of even integers in the list `lst`. Use a `for` loop and a counter variable. (No `sum(...)` tricks — the point here is the loop.)

Example:

```python
count_evens([1, 2, 3, 4, 5, 6])   # 3
count_evens([1, 3, 5])            # 0
count_evens([])                   # 0
```

### 4. `sum_of_digits(n)`

Return the sum of the decimal digits of a non-negative integer `n`. Use a `while` loop that repeatedly peels off the last digit with `n % 10` and then shrinks `n` with `n = n // 10`.

Examples:

```python
sum_of_digits(123)     # 1 + 2 + 3 = 6
sum_of_digits(0)       # 0
sum_of_digits(99999)   # 45
```

You can assume `n >= 0`.

## Rules

- Python 3.12+.
- Standard library only. (No `numpy`, no external packages.)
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
<summary>Hint 1 — the order of the FizzBuzz checks matters</summary>

If you check "multiple of 3" before "multiple of 15", then 15 will match the first rule and you'll return `"Fizz"` instead of `"FizzBuzz"`. Either check `n % 15 == 0` **first**, or combine the two conditions: `if n % 3 == 0 and n % 5 == 0`. Both work.

</details>

<details>
<summary>Hint 2 — converting a number to a string</summary>

`str(n)` turns an integer into its decimal-digit string form: `str(7) == "7"`. The FizzBuzz result list contains only strings, not a mix of ints and strings.

</details>

<details>
<summary>Hint 3 — the shape of `sum_of_digits`</summary>

The while-loop idiom for "process each digit of a number" is:

```
while n > 0:
    digit = n % 10     # last digit
    ...                # do something with digit
    n = n // 10        # drop the last digit
```

`//` is integer division (it throws away the remainder). Pay attention to the `n == 0` edge case — the loop body never runs, so your accumulator variable should start at `0` and be returned as-is.

</details>

<details>
<summary>Hint 4 — the generator version</summary>

A function becomes a generator the moment you put `yield` in its body. It does not need `return` at the end; it can just run off the end of the function. Inside, the logic is the same as `fizzbuzz(n)` — replace the "append to list" step with `yield`, and delete the list entirely.

</details>
