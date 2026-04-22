# Module 2 Capstone: Temperature Converter

## Goal

Build a small library of functions that convert temperatures between Fahrenheit, Celsius, and Kelvin. The whole thing is four short functions — the point of the exercise is to practice working with numbers, variables, arithmetic, and return values, and to confirm you understand Python's number types well enough to produce clean, correctly-typed results.

## Why it matters

Almost every program you will ever write involves taking numbers in, transforming them, and spitting numbers out. This capstone is that pattern in miniature. Once you can translate an arithmetic formula into a Python function, hand it arguments, and get back a value of the right type, you have the core loop of everyday coding in your hands. The domain (temperatures) is arbitrary; the skills transfer to currency conversion, physics formulas, unit conversion, statistics, anything.

## Background: the formulas

You'll need these four conversions. Treat them as reference; don't overthink them.

- **Fahrenheit to Celsius:** `C = (F - 32) * 5 / 9`
- **Celsius to Fahrenheit:** `F = C * 9 / 5 + 32`
- **Celsius to Kelvin:** `K = C + 273.15`
- **Kelvin to Celsius:** `C = K - 273.15`

Two things to know about absolute scales: Kelvin is the absolute temperature scale used in physics, where 0 K is absolute zero. Celsius and Kelvin share the same step size, so converting between them is just a shift of `273.15`.

## Required functions

Implement each of the following in `starter.py`:

- `fahrenheit_to_celsius(f)` — convert a Fahrenheit temperature to Celsius.
- `celsius_to_fahrenheit(c)` — convert a Celsius temperature to Fahrenheit.
- `celsius_to_kelvin(c)` — convert a Celsius temperature to Kelvin.
- `kelvin_to_celsius(k)` — convert a Kelvin temperature to Celsius.

Each function takes one number and returns one number.

## Rules

- Python 3.12+.
- Standard library only — no external packages.
- Every function must return a `float`. (The tests check this explicitly. If you're worried, you can always coerce with `float(...)` before returning.)
- Type hints are encouraged but not required. A reasonable signature looks like `def fahrenheit_to_celsius(f: float) -> float:`.
- All tests in `tests.py` must pass.
- Do not modify `tests.py`.

## Hints

- The tests use `pytest.approx` for floating-point comparison, so you don't need to worry about tiny rounding errors. You do need to get the formula right.
- Remember that `/` in Python 3 is true division and always returns a `float`. That's useful here — it means your formulas naturally produce floats without extra coercion.
- `celsius_to_kelvin` and `kelvin_to_celsius` are inverses of each other. A good sanity check: `kelvin_to_celsius(celsius_to_kelvin(c))` should return `c` (up to floating-point rounding). Same for the Fahrenheit/Celsius pair.
- The freezing point of water: 32 F = 0 C = 273.15 K. The boiling point: 212 F = 100 C = 373.15 K. These are the reference points the tests check against.

## How to run

From this capstone directory:

```
python -m pytest tests.py -v
```

All tests should pass. When they do, you're done.
