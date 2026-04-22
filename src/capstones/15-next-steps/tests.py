"""Tests for the Module 15 capstone.

Run with:
    python -m pytest tests.py -v

Uses pytest's built-in `tmp_path` fixture for the file-based tests. You do
not need to install anything extra for this — `tmp_path` is part of pytest.
"""

from __future__ import annotations

import json

import pytest

from starter import TodoList


# ---------- construction and len ----------

def test_new_list_is_empty():
    t = TodoList()
    assert len(t) == 0


def test_new_list_pending_is_empty():
    t = TodoList()
    assert t.pending() == []


def test_new_list_completed_is_empty():
    t = TodoList()
    assert t.completed() == []


# ---------- add ----------

def test_add_returns_id_1_for_first_task():
    t = TodoList()
    new_id = t.add("buy milk")
    assert new_id == 1


def test_add_assigns_incrementing_ids():
    t = TodoList()
    assert t.add("a") == 1
    assert t.add("b") == 2
    assert t.add("c") == 3


def test_add_increases_length():
    t = TodoList()
    t.add("buy milk")
    t.add("walk dog")
    assert len(t) == 2


def test_added_tasks_start_pending():
    t = TodoList()
    t.add("buy milk")
    pending = t.pending()
    assert len(pending) == 1
    assert pending[0]["task"] == "buy milk"
    assert pending[0]["done"] is False


# ---------- complete ----------

def test_complete_marks_task_done():
    t = TodoList()
    task_id = t.add("buy milk")
    t.complete(task_id)
    assert t.pending() == []
    assert len(t.completed()) == 1


def test_complete_preserves_other_tasks_pending():
    t = TodoList()
    a = t.add("a")
    t.add("b")
    t.add("c")
    t.complete(a)
    pending_tasks = [item["task"] for item in t.pending()]
    assert pending_tasks == ["b", "c"]


def test_complete_missing_id_raises_key_error():
    t = TodoList()
    t.add("buy milk")
    with pytest.raises(KeyError):
        t.complete(999)


def test_complete_on_empty_list_raises_key_error():
    t = TodoList()
    with pytest.raises(KeyError):
        t.complete(1)


# ---------- remove ----------

def test_remove_drops_task():
    t = TodoList()
    task_id = t.add("buy milk")
    t.remove(task_id)
    assert len(t) == 0


def test_remove_does_not_renumber_remaining_ids():
    t = TodoList()
    a = t.add("a")
    b = t.add("b")
    c = t.add("c")
    t.remove(b)
    remaining_ids = [item["id"] for item in t.pending()]
    assert remaining_ids == [a, c]


def test_remove_does_not_reuse_ids_after_delete():
    t = TodoList()
    t.add("a")
    t.add("b")
    t.remove(2)
    new_id = t.add("c")
    assert new_id == 3


def test_remove_missing_id_raises_key_error():
    t = TodoList()
    t.add("a")
    with pytest.raises(KeyError):
        t.remove(42)


# ---------- pending / completed filters ----------

def test_pending_excludes_done_tasks():
    t = TodoList()
    t.add("a")
    b = t.add("b")
    t.add("c")
    t.complete(b)
    pending_tasks = [item["task"] for item in t.pending()]
    assert pending_tasks == ["a", "c"]


def test_completed_only_contains_done_tasks():
    t = TodoList()
    a = t.add("a")
    t.add("b")
    c = t.add("c")
    t.complete(a)
    t.complete(c)
    completed_tasks = [item["task"] for item in t.completed()]
    assert sorted(completed_tasks) == ["a", "c"]


def test_pending_returns_fresh_list():
    # Mutating the returned list must not touch internal state.
    t = TodoList()
    t.add("a")
    pending = t.pending()
    pending.clear()
    assert len(t.pending()) == 1


# ---------- clear_done ----------

def test_clear_done_removes_completed_only():
    t = TodoList()
    a = t.add("a")
    t.add("b")
    c = t.add("c")
    t.complete(a)
    t.complete(c)
    removed = t.clear_done()
    assert removed == 2
    remaining = [item["task"] for item in t.pending()]
    assert remaining == ["b"]


def test_clear_done_on_all_pending_removes_nothing():
    t = TodoList()
    t.add("a")
    t.add("b")
    removed = t.clear_done()
    assert removed == 0
    assert len(t) == 2


def test_clear_done_returns_zero_on_empty_list():
    t = TodoList()
    assert t.clear_done() == 0


# ---------- save / load round-trip ----------

def test_save_writes_valid_json(tmp_path):
    t = TodoList()
    t.add("buy milk")
    t.add("walk dog")
    path = tmp_path / "todos.json"
    t.save(str(path))
    # The file should be valid JSON.
    with open(path) as f:
        data = json.load(f)
    assert isinstance(data, list)
    assert len(data) == 2


def test_save_and_load_round_trip(tmp_path):
    t = TodoList()
    a = t.add("a")
    t.add("b")
    t.complete(a)
    path = tmp_path / "todos.json"
    t.save(str(path))

    loaded = TodoList.load(str(path))
    assert len(loaded) == 2
    loaded_completed = [item["task"] for item in loaded.completed()]
    loaded_pending = [item["task"] for item in loaded.pending()]
    assert loaded_completed == ["a"]
    assert loaded_pending == ["b"]


def test_load_missing_file_returns_empty(tmp_path):
    path = tmp_path / "does_not_exist.json"
    loaded = TodoList.load(str(path))
    assert len(loaded) == 0
    assert loaded.pending() == []


def test_load_continues_id_counter(tmp_path):
    t = TodoList()
    t.add("a")  # id 1
    t.add("b")  # id 2
    path = tmp_path / "todos.json"
    t.save(str(path))

    loaded = TodoList.load(str(path))
    new_id = loaded.add("c")
    assert new_id == 3


# ---------- __repr__ ----------

def test_repr_empty():
    t = TodoList()
    assert repr(t) == "TodoList(0 items: 0 pending, 0 done)"


def test_repr_mixed():
    t = TodoList()
    a = t.add("a")
    t.add("b")
    t.add("c")
    t.complete(a)
    assert repr(t) == "TodoList(3 items: 2 pending, 1 done)"


def test_repr_all_done():
    t = TodoList()
    a = t.add("a")
    b = t.add("b")
    t.complete(a)
    t.complete(b)
    assert repr(t) == "TodoList(2 items: 0 pending, 2 done)"
