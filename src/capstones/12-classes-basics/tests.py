import pytest

from bank_account import BankAccount


# ---------- Class attribute ----------

def test_bank_name_is_class_attribute():
    # The class itself should expose bank_name.
    assert BankAccount.bank_name == "Python Savings"


def test_bank_name_visible_from_instance():
    a = BankAccount("Alice")
    assert a.bank_name == "Python Savings"


# ---------- __init__ ----------

def test_init_stores_owner():
    a = BankAccount("Alice", 100)
    assert a.owner == "Alice"


def test_init_stores_balance():
    a = BankAccount("Alice", 100)
    assert a.balance == 100


def test_init_default_balance_is_zero():
    a = BankAccount("Bob")
    assert a.balance == 0


# ---------- deposit ----------

def test_deposit_increases_balance():
    a = BankAccount("Alice", 100)
    a.deposit(50)
    assert a.balance == 150


def test_deposit_zero_is_allowed():
    a = BankAccount("Alice", 100)
    a.deposit(0)
    assert a.balance == 100


def test_deposit_negative_raises_value_error():
    a = BankAccount("Alice", 100)
    with pytest.raises(ValueError):
        a.deposit(-10)


def test_deposit_negative_does_not_change_balance():
    a = BankAccount("Alice", 100)
    try:
        a.deposit(-10)
    except ValueError:
        pass
    assert a.balance == 100


# ---------- withdraw ----------

def test_withdraw_decreases_balance():
    a = BankAccount("Alice", 100)
    a.withdraw(30)
    assert a.balance == 70


def test_withdraw_exact_balance_leaves_zero():
    a = BankAccount("Alice", 100)
    a.withdraw(100)
    assert a.balance == 0


def test_withdraw_negative_raises_value_error():
    a = BankAccount("Alice", 100)
    with pytest.raises(ValueError):
        a.withdraw(-5)


def test_withdraw_more_than_balance_raises_value_error():
    a = BankAccount("Alice", 100)
    with pytest.raises(ValueError):
        a.withdraw(500)


def test_withdraw_failure_does_not_change_balance():
    a = BankAccount("Alice", 100)
    try:
        a.withdraw(500)
    except ValueError:
        pass
    assert a.balance == 100


# ---------- transfer ----------

def test_transfer_decreases_sender_balance():
    a = BankAccount("Alice", 100)
    b = BankAccount("Bob", 50)
    a.transfer(b, 30)
    assert a.balance == 70


def test_transfer_increases_receiver_balance():
    a = BankAccount("Alice", 100)
    b = BankAccount("Bob", 50)
    a.transfer(b, 30)
    assert b.balance == 80


def test_transfer_more_than_balance_raises_and_leaves_both_unchanged():
    a = BankAccount("Alice", 100)
    b = BankAccount("Bob", 50)
    with pytest.raises(ValueError):
        a.transfer(b, 500)
    # Sender's withdraw should have failed before receiver's deposit ran.
    assert a.balance == 100
    assert b.balance == 50


def test_transfer_negative_raises():
    a = BankAccount("Alice", 100)
    b = BankAccount("Bob", 50)
    with pytest.raises(ValueError):
        a.transfer(b, -10)


# ---------- __repr__ ----------

def test_repr_format():
    a = BankAccount("Alice", 100)
    assert repr(a) == "BankAccount(owner='Alice', balance=100)"


def test_repr_with_zero_balance():
    a = BankAccount("Bob")
    assert repr(a) == "BankAccount(owner='Bob', balance=0)"


# ---------- __len__ ----------

def test_len_returns_balance():
    a = BankAccount("Alice", 250)
    assert len(a) == 250


def test_len_updates_after_deposit():
    a = BankAccount("Alice", 100)
    a.deposit(50)
    assert len(a) == 150


def test_len_updates_after_withdraw():
    a = BankAccount("Alice", 100)
    a.withdraw(40)
    assert len(a) == 60
