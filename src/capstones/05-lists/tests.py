import pytest

from shopping_list import ShoppingList


# ---------- Construction and length ----------

def test_new_list_is_empty():
    sl = ShoppingList()
    assert len(sl) == 0


def test_len_updates_after_add():
    sl = ShoppingList()
    sl.add("milk")
    sl.add("bread")
    assert len(sl) == 2


# ---------- add ----------

def test_add_single_item():
    sl = ShoppingList()
    sl.add("milk")
    assert sl.has("milk")


def test_add_multiple_items_preserves_order():
    sl = ShoppingList()
    sl.add("milk")
    sl.add("bread")
    sl.add("eggs")
    assert sl.as_list() == ["milk", "bread", "eggs"]


def test_add_allows_duplicates():
    sl = ShoppingList()
    sl.add("milk")
    sl.add("milk")
    assert len(sl) == 2
    assert sl.as_list() == ["milk", "milk"]


# ---------- remove ----------

def test_remove_existing_item():
    sl = ShoppingList()
    sl.add("milk")
    sl.add("bread")
    sl.remove("milk")
    assert sl.as_list() == ["bread"]
    assert len(sl) == 1


def test_remove_missing_item_raises_value_error():
    sl = ShoppingList()
    sl.add("milk")
    with pytest.raises(ValueError):
        sl.remove("bread")


def test_remove_from_empty_raises_value_error():
    sl = ShoppingList()
    with pytest.raises(ValueError):
        sl.remove("anything")


def test_remove_only_removes_first_occurrence():
    sl = ShoppingList()
    sl.add("milk")
    sl.add("bread")
    sl.add("milk")
    sl.remove("milk")
    assert sl.as_list() == ["bread", "milk"]


# ---------- has ----------

def test_has_returns_true_when_present():
    sl = ShoppingList()
    sl.add("milk")
    assert sl.has("milk") is True


def test_has_returns_false_when_absent():
    sl = ShoppingList()
    sl.add("milk")
    assert sl.has("bread") is False


def test_has_on_empty_is_false():
    sl = ShoppingList()
    assert sl.has("anything") is False


# ---------- clear ----------

def test_clear_empties_the_list():
    sl = ShoppingList()
    sl.add("milk")
    sl.add("bread")
    sl.clear()
    assert len(sl) == 0
    assert sl.as_list() == []


def test_clear_on_empty_is_fine():
    sl = ShoppingList()
    sl.clear()
    assert len(sl) == 0


# ---------- sorted_items ----------

def test_sorted_items_returns_sorted_copy():
    sl = ShoppingList()
    sl.add("milk")
    sl.add("apple")
    sl.add("bread")
    assert sl.sorted_items() == ["apple", "bread", "milk"]


def test_sorted_items_does_not_mutate_internal_order():
    sl = ShoppingList()
    sl.add("milk")
    sl.add("apple")
    sl.add("bread")
    sl.sorted_items()
    # Original insertion order preserved
    assert sl.as_list() == ["milk", "apple", "bread"]


# ---------- as_list: the copy rule ----------

def test_as_list_returns_a_copy_not_the_internal_list():
    sl = ShoppingList()
    sl.add("milk")
    returned = sl.as_list()
    returned.append("hacked")
    # The ShoppingList itself must be unaffected
    assert sl.as_list() == ["milk"]
    assert len(sl) == 1


def test_as_list_returns_equal_contents():
    sl = ShoppingList()
    sl.add("milk")
    sl.add("bread")
    assert sl.as_list() == ["milk", "bread"]


# ---------- __repr__ ----------

def test_repr_contains_class_name():
    sl = ShoppingList()
    sl.add("milk")
    assert "ShoppingList" in repr(sl)


def test_repr_contains_items():
    sl = ShoppingList()
    sl.add("milk")
    sl.add("bread")
    r = repr(sl)
    assert "milk" in r
    assert "bread" in r
