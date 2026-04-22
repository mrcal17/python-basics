class BankAccount:
    # bank_name is a class attribute: one value, shared by every BankAccount.
    bank_name = "Python Savings"

    def __init__(self, owner, balance=0):
        # Store per-instance data on self.
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        # TODO: raise ValueError if amount is negative.
        # TODO: otherwise, add amount to self.balance.
        raise NotImplementedError

    def withdraw(self, amount):
        # TODO: raise ValueError if amount is negative.
        # TODO: raise ValueError if amount > self.balance (no overdraft).
        # TODO: otherwise, subtract amount from self.balance.
        raise NotImplementedError

    def transfer(self, other, amount):
        # TODO: move `amount` from self to `other` by calling
        # self.withdraw(amount) then other.deposit(amount).
        # Reuse those methods — do not duplicate their validation logic.
        raise NotImplementedError

    def __repr__(self):
        # TODO: return a string like:
        #   BankAccount(owner='Alice', balance=100)
        # Use !r on self.owner so the name is quoted in the output.
        raise NotImplementedError

    def __len__(self):
        # TODO: return self.balance as the "length" of the account.
        # This is a quirky but legal use of __len__.
        raise NotImplementedError
