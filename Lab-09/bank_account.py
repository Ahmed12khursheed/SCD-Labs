"""Task 3 - BankAccount (production code)."""


class InsufficientFundsError(ValueError):
    """Raised when a withdrawal is larger than the available balance."""


class BankAccount:
    def __init__(self):
        self._balance = 0

    @staticmethod
    def _validate_amount(amount):
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError("amount must be a number")
        if amount <= 0:
            raise ValueError("amount must be positive")

    def deposit(self, amount):
        self._validate_amount(amount)
        self._balance += amount

    def withdraw(self, amount):
        self._validate_amount(amount)
        if amount > self._balance:
            raise InsufficientFundsError("insufficient funds")
        self._balance -= amount

    def get_balance(self):
        return self._balance
