# Module 7 Capstone: `Contacts`

## Goal

Build a tiny contacts app. You will write a `Contacts` class that stores people's phone numbers and email addresses, and lets you add, fetch, search, and remove them. The class keeps its data in a Python dictionary — this exercise is all about getting comfortable with dictionaries as a place to store structured information.

## Why it matters

A huge amount of real-world programming boils down to "I have a bunch of records, let me look them up by name." Address books, user accounts, product catalogs, configuration files — they are all variations on the same shape: a dictionary where each key identifies a record, and each value is a small dictionary of fields for that record. The pattern you practice here is one you will use for the rest of your Python life.

You will also get hands-on with the safe-lookup tools from the module — `.get()` and `in` — which are what let you write a contacts app that does not crash the moment someone searches for a name that does not exist.

## What to build

In `contacts.py` (already stubbed out for you), finish the `Contacts` class so that it supports the following:

- `__init__(self)` — create an empty contacts object. Internally, store the data in a dictionary (for example, `self._data = {}`) that maps each name (a string) to a small inner dict with `"phone"` and `"email"` keys.

- `add(self, name, phone, email)` — add (or overwrite) the contact named `name`. After this call, `self.get(name)` should return the dict `{"phone": phone, "email": email}`.

- `get(self, name)` — return the inner dict for `name`, or `None` if `name` is not a known contact. Do NOT raise on a missing name. (Hint: one line with `.get()`.)

- `remove(self, name)` — remove the contact named `name`. If the name is not present, do nothing (do not raise).

- `all_names(self)` — return a **sorted list** of all contact names.

- `find_by_email(self, email)` — return the name of the contact whose email matches `email`, or `None` if no contact has that email. If for some reason two contacts share an email, returning either one is fine.

- `__len__(self)` — return how many contacts are stored, so that `len(contacts)` works.

## Rules

- Python 3.12+.
- Standard library only — no imports needed.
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
<summary>Hint 1 — storing one contact</summary>

You need two layers: the outer dictionary maps `name -> inner_dict`, and each inner dictionary has the keys `"phone"` and `"email"`. So if you have `self._data = {}`, then `add("Ada", "555-0001", "ada@x.com")` should leave `self._data` looking like `{"Ada": {"phone": "555-0001", "email": "ada@x.com"}}`. Section 6 of the module walks through this shape.

</details>

<details>
<summary>Hint 2 — `get()` without crashing</summary>

Section 3 introduced `.get()`. It returns `None` when the key is missing, which is exactly what the spec for this method asks for. So the body can be a single `return` line.

</details>

<details>
<summary>Hint 3 — removing safely</summary>

Plain `del self._data[name]` raises `KeyError` when the name is missing, but the spec says "do nothing if the name is not present." A simple check like `if name in self._data:` before the `del` is fine. (There is also `dict.pop(name, None)` if you want a one-liner — both approaches are acceptable.)

</details>

<details>
<summary>Hint 4 — sorted names</summary>

The built-in `sorted()` function takes any iterable (including a dictionary, which iterates over its keys) and returns a sorted list. `sorted(self._data)` is all you need.

</details>

<details>
<summary>Hint 5 — searching by email</summary>

Loop over `.items()` so you have both the name and the inner dict at once. Check whether the inner dict's `"email"` field matches. Return the name as soon as you find a match; return `None` if the loop finishes without finding anything.

</details>

<details>
<summary>Hint 6 — `__len__`</summary>

The length of a contacts object is simply the number of contacts stored — which is the length of the inner dictionary. One line: `return len(self._data)`.

</details>
