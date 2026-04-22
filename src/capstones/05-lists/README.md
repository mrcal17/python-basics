## Module 5 Capstone: `ShoppingList`

### Goal

Build a small `ShoppingList` class that wraps a list of items and exposes a friendly set of methods for adding, removing, and inspecting them. This is your first chance to combine what you learned about lists with a little bit of class-writing — the result is a real, usable mini-tool that behaves the way Python users would expect.

### Why it matters

Most useful Python objects are, underneath, a list (or a dict, or a set) with nicer method names and some guarantees wrapped around it. Writing `ShoppingList` teaches you that pattern in the smallest possible form. You will also practice three things every good list-backed class has to get right:

1. **Mutation works** — the list actually changes when callers tell it to.
2. **Errors are raised when they should be** — asking to remove something that isn't there should not silently succeed.
3. **Copies are handed out, not the live internal list** — otherwise callers can reach in and corrupt your data behind your back.

### What to implement

Your class is called `ShoppingList` and lives in `shopping_list.py`. It must support:

- `__init__(self)` — start with an empty internal list.
- `add(self, item)` — add `item` to the end of the list. Returns nothing.
- `remove(self, item)` — remove the first occurrence of `item`. If the item is not in the list, raise `ValueError` with a helpful message. Returns nothing.
- `has(self, item)` — return `True` if `item` is in the list, `False` otherwise.
- `clear(self)` — remove all items. Returns nothing.
- `sorted_items(self)` — return a **new** sorted list of the items. Must not modify the internal list.
- `as_list(self)` — return a **copy** of the internal list. Callers must not be able to mutate the `ShoppingList` by mutating the returned list.
- `__len__(self)` — return how many items are in the list, so `len(sl)` works.
- `__repr__(self)` — return a short, readable string like `ShoppingList(['milk', 'bread'])`.

### Rules

- Python 3.12+.
- Standard library only.
- All tests in `tests.py` must pass.
- Do not modify `tests.py`.

### How to run

From this capstone directory:

```
python -m pytest tests.py -v
```

### Hints

Try to solve the exercise before looking at the hints.

<details>
<summary>Hint 1 — storing the items</summary>

Use a single private-ish attribute, by convention named `self._items`, that holds a list. All of your methods either read from or modify this one list.

</details>

<details>
<summary>Hint 2 — `remove` should fail loudly</summary>

The built-in `list.remove(x)` already raises `ValueError` when `x` is missing. You can let that bubble up, or catch it and re-raise with a clearer message. Either way, the tests check that `ValueError` is raised when you try to remove a missing item.

</details>

<details>
<summary>Hint 3 — sorted vs sort</summary>

`sorted_items` must return a new list, **not** modify the internal one. That's exactly what the built-in `sorted(...)` does. Returning `self._items.sort()` is wrong for two reasons: it sorts in place AND it returns `None`.

</details>

<details>
<summary>Hint 4 — `as_list` and the copy rule</summary>

Returning `self._items` directly is a bug: the caller can then append, remove, or otherwise mutate the internal list behind your class's back. Use `self._items.copy()` or `self._items[:]` to hand out an independent copy.

</details>

<details>
<summary>Hint 5 — `__repr__`</summary>

`f"ShoppingList({self._items!r})"` is enough. The `!r` uses the `repr` of the list, which will render the items with quotes where appropriate.

</details>
