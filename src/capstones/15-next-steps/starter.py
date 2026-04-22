"""Module 15 Capstone: a to-do list manager.

Implement the `TodoList` class below. Your implementation will be tested by
`tests.py`, which uses pytest and `tmp_path` for file-based tests.

Storage format (on disk): JSON. A saved file looks like this:

    [
        {"id": 1, "task": "buy milk", "done": false},
        {"id": 2, "task": "write capstone", "done": true}
    ]

Each todo item is a dict with three keys: "id" (int), "task" (str),
and "done" (bool).

In memory, `self.items` should be a list of these dicts. IDs should start at 1
and increment by 1 each time `add` is called; IDs are NEVER reused, even after
`remove`.

Remove all the `raise NotImplementedError` lines and write real code.
"""

from __future__ import annotations

import json
from typing import Any


class TodoList:
    """A simple to-do manager.

    Attributes:
        items: list of todo dicts, each with keys "id", "task", "done".
    """

    def __init__(self) -> None:
        # Initialize an empty list of todos.
        # Also initialize a counter used to assign new IDs (starts at 1).
        raise NotImplementedError

    def add(self, task: str) -> int:
        """Add a new task. Returns the new task's id."""
        raise NotImplementedError

    def complete(self, id: int) -> None:
        """Mark the task with this id as done.

        Raises KeyError with a clear message if no task has this id.
        """
        raise NotImplementedError

    def remove(self, id: int) -> None:
        """Remove the task with this id from the list.

        Raises KeyError with a clear message if no task has this id.
        """
        raise NotImplementedError

    def pending(self) -> list[dict[str, Any]]:
        """Return the list of todos whose done flag is False.

        The returned list should be a new list (not a reference to the
        internal one), so callers modifying it do not corrupt internal state.
        """
        raise NotImplementedError

    def completed(self) -> list[dict[str, Any]]:
        """Return the list of todos whose done flag is True.

        The returned list should be a new list (not a reference to the
        internal one), so callers modifying it do not corrupt internal state.
        """
        raise NotImplementedError

    def clear_done(self) -> int:
        """Remove all completed todos. Returns the number removed."""
        raise NotImplementedError

    def save(self, path: str) -> None:
        """Write the current items to `path` as JSON."""
        raise NotImplementedError

    @classmethod
    def load(cls, path: str) -> "TodoList":
        """Load a TodoList from a JSON file.

        If the file does not exist, return a new empty TodoList.
        If the file exists, its contents replace the in-memory state,
        and the next new id is set to max(existing_ids) + 1 (or 1 if empty).
        """
        raise NotImplementedError

    def __len__(self) -> int:
        """Number of todos (pending + completed)."""
        raise NotImplementedError

    def __repr__(self) -> str:
        """Return a string like 'TodoList(3 items: 2 pending, 1 done)'."""
        raise NotImplementedError
