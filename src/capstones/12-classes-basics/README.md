# Module 12 Capstone: `BankAccount`

## Goal

Write a `BankAccount` class from scratch. The class should hold an owner's name and a balance, support depositing and withdrawing money with proper error handling, let you transfer money to another account, and print nicely when you display it. Along the way you will practice everything from the module: `__init__`, `self`, methods, class vs instance attributes, and `__repr__`. You will also see that dunder methods like `__repr__` and `__len__` are just methods with special names — the advanced course is mostly about learning the rest of that family.

## Why it matters

A bank account is the classic "has some data plus some operations that belong to that data" object. It is exactly the kind of problem classes exist to solve. In a world without classes, you would carry a `dict` around and hope the caller never forgets to check for a negative `amount`; with a class, the rules are encoded in the object itself. The methods guard the balance, the `__repr__` makes debugging painless, and the class attribute `bank_name` documents what is shared across every account in the system.

## Requirements

Implement a class called `BankAccount` with the following pieces.

### Class attribute

- `bank_name = "Python Savings"` — a class-level constant, shared by every account.

### `__init__(self, owner, balance=0)`

- Store `owner` on `self` as `self.owner`.
- Store `balance` on `self` as `self.balance`. The default value is 0.
- You may assume `owner` is a non-empty string and `balance` is a non-negative number. No validation required on construction.

### `deposit(self, amount)`

- Add `amount` to `self.balance`.
- If `amount` is **negative**, raise `ValueError` with a helpful message.
- Return nothing (implicitly `None`).

### `withdraw(self, amount)`

- Subtract `amount` from `self.balance`.
- If `amount` is **negative**, raise `ValueError`.
- If `amount` is **greater than the current balance**, raise `ValueError` (cannot overdraw).
- Return nothing.

### `transfer(self, other, amount)`

- Move `amount` from `self` to `other` (where `other` is another `BankAccount` instance).
- This should behave as if you called `self.withdraw(amount)` followed by `other.deposit(amount)`. Reuse the existing methods rather than duplicating their logic.
- The same error rules apply: `ValueError` if `amount` is negative or if `self` does not have enough balance.

### `__repr__(self)`

- Return a string shaped like:

  ```
  BankAccount(owner='Alice', balance=100)
  ```

  That is: the class name, then `owner=` with the name *quoted* (use `!r` inside your f-string so strings come out with quotes), then `balance=` with the numeric balance.

### `__len__(self)`

- Return the current balance as the "length" of the account.
- Yes, this is a quirky choice — a bank balance is not really a length. The point is to show you that `__len__` is just another method with a special name; you decide what it means. After defining this, calling `len(account)` on your account returns `account.balance`. The built-in `len` is not magic — it is a call to `__len__`.

## Rules

- Python 3.12+.
- Standard library only. No external packages.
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
<summary>Hint 1 — where does `bank_name` go?</summary>

`bank_name` is a **class** attribute, not an instance attribute, so it goes at the top of the class body, outside any method. It is not initialised inside `__init__` — there is only one copy of it, shared by every account.

</details>

<details>
<summary>Hint 2 — raising `ValueError`</summary>

You raise an exception with the `raise` keyword:

```python
if amount < 0:
    raise ValueError("amount must be non-negative")
```

You will do this in both `deposit` and `withdraw`.

</details>

<details>
<summary>Hint 3 — writing `transfer` without duplicating code</summary>

`transfer` should not repeat the validation logic from `withdraw` and `deposit`. Instead, call them on the respective accounts: `self.withdraw(amount)` followed by `other.deposit(amount)`. If `withdraw` raises (because of a negative amount or insufficient balance), the exception propagates and `deposit` never runs — so the money is not lost, it just stays put.

</details>

<details>
<summary>Hint 4 — `__repr__` with `!r`</summary>

Inside an f-string, the `!r` conversion calls `repr()` on the value, which puts quotes around strings. So `f"{self.owner!r}"` produces `'Alice'`, while `f"{self.owner}"` produces `Alice` with no quotes. Use `!r` on the owner so the repr shows string quotes; do not use it on the numeric balance.

</details>

<details>
<summary>Hint 5 — `__len__` returning balance</summary>

`__len__` must return a non-negative integer. Since `balance` in this exercise is always non-negative, you can just `return self.balance`. (If you wanted to support floating-point balances, you would need `int(self.balance)`, but the tests use integer balances so plain `return self.balance` is enough.)

</details>
