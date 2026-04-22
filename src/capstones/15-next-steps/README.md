# Module 15 Capstone: To-Do CLI

## Goal

Build a single class, `TodoList`, that manages a list of to-do items. It should let you add tasks, mark them complete, remove them, filter them by status, clear finished ones, and save/load the whole list to a JSON file on disk. The tests exercise roughly 30 behaviours end-to-end.

This is the final capstone of the course. It deliberately exercises most of what the course has taught:

- **Classes** (`__init__`, instance methods, `__len__`, `__repr__`, `@classmethod`).
- **Collections** (a list of dicts — list for order, dicts for labelled fields).
- **Conditionals and loops** (for the filters and the removal).
- **Functions** with multiple arguments and return values.
- **Files and JSON** (save/load round-trip).
- **Error handling** (raising `KeyError` with a clear message when an id is missing).

If you can build this, you have earned your basics certificate.

## What to build

Implement the `TodoList` class in `starter.py`. Each todo item is stored as a dict:

```python
{"id": 1, "task": "buy milk", "done": False}
```

The class keeps a `list` of these dicts as `self.items`. IDs start at 1 and always increase — even if you `remove` a task, its id is never reused. This makes the id stable enough to use as a handle for `complete` and `remove` calls from elsewhere.

### Required methods

- `__init__(self)` — create an empty list and start the id counter at 1.
- `add(self, task: str) -> int` — append a new item with the next id and `done=False`. Return the id so the caller can use it later.
- `complete(self, id: int) -> None` — mark the item with this id as `done=True`. If no item has this id, raise `KeyError` with a clear message (e.g. `KeyError(f"no todo with id {id}")`).
- `remove(self, id: int) -> None` — drop the item with this id. Same `KeyError` rule if it is missing.
- `pending(self) -> list[dict]` — return a *new* list of items where `done` is False. Do not return the internal list directly.
- `completed(self) -> list[dict]` — the same, for items where `done` is True.
- `clear_done(self) -> int` — remove all completed items. Return the number removed.
- `save(self, path: str) -> None` — write `self.items` to `path` as JSON. The on-disk format is a JSON array of the same dicts.
- `load(path: str) -> TodoList` — a `@classmethod` that reads a JSON file and returns a new `TodoList` populated from it. If the file does not exist, return an empty `TodoList`. If it does exist and has items, set the next id to `max(existing_ids) + 1` so newly added tasks do not collide.
- `__len__(self) -> int` — total count of items (pending + completed).
- `__repr__(self) -> str` — return a string like `"TodoList(3 items: 2 pending, 1 done)"`.

### Error messages

When `complete` or `remove` is called with an unknown id, raise `KeyError` — not a bare `Exception`, not a `ValueError`. The tests check the exception type but do not check the exact message; pick a helpful one anyway.

## Rules

- Python 3.12+.
- Standard library only. You will need `json` for save/load; that is it.
- All tests in `tests.py` must pass.
- Do not modify `tests.py`.

## How to run

From this capstone directory:

```
python -m pytest tests.py -v
```

All tests should pass. Expect to see around 30 passes.

## Hints

Try the exercise first. Peek only when stuck.

<details>
<summary>Hint 1 — storing the next id</summary>

Keep a separate attribute, e.g. `self._next_id`, that starts at 1 and increments after each `add`. Do not compute it from `len(self.items)` every time — that goes wrong as soon as you `remove` a task, because ids must not be reused.

</details>

<details>
<summary>Hint 2 — finding an item by id</summary>

`complete` and `remove` both need to find the item with a given id. The straightforward version is a `for` loop over `self.items` that compares `item["id"] == id`. If you find it, act on it and return. If the loop ends without finding it, `raise KeyError(...)`.

A slightly more compact variant uses `next(...)` with a generator expression and a default of `None`, but either style is fine.

</details>

<details>
<summary>Hint 3 — filtering</summary>

`pending` and `completed` are one-liners with list comprehensions:

```python
return [item for item in self.items if not item["done"]]
```

The comprehension produces a new list each call, which is exactly what the "fresh list" test wants.

</details>

<details>
<summary>Hint 4 — save and load</summary>

For `save`:

```python
with open(path, "w") as f:
    json.dump(self.items, f)
```

For `load`, try reading the file; if it raises `FileNotFoundError`, return an empty `TodoList`:

```python
try:
    with open(path) as f:
        data = json.load(f)
except FileNotFoundError:
    return cls()
```

Then build a fresh instance, set its `items` to `data`, and set `_next_id` to `max(item["id"] for item in data) + 1` (falling back to 1 if the list is empty).

</details>

<details>
<summary>Hint 5 — __repr__</summary>

Count the two groups, then use an f-string. The tests expect exactly this shape:

```
TodoList(3 items: 2 pending, 1 done)
```

Spaces, parentheses, and wording all match — copy it character for character.

</details>

## Reference

See the module for concept refreshers: `../../content/modules/15-next-steps/`.
