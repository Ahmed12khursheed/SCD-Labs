"""Task 3 - Unit tests for BankAccount (written first, TDD)."""
import unittest
from bank_account import BankAccount, InsufficientFundsError


class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.account = BankAccount()

    # --- initial state ---
    def test_initial_balance_is_zero(self):
        self.assertEqual(self.account.get_balance(), 0)

    # --- deposit ---
    def test_deposit_increases_balance(self):
        self.account.deposit(100)
        self.assertEqual(self.account.get_balance(), 100)

    def test_multiple_deposits_accumulate(self):
        self.account.deposit(100)
        self.account.deposit(50.5)
        self.assertAlmostEqual(self.account.get_balance(), 150.5)

    def test_deposit_zero_raises_and_balance_unchanged(self):
        with self.assertRaises(ValueError):
            self.account.deposit(0)
        self.assertEqual(self.account.get_balance(), 0)

    def test_deposit_negative_raises_and_balance_unchanged(self):
        self.account.deposit(100)
        with self.assertRaises(ValueError):
            self.account.deposit(-20)
        self.assertEqual(self.account.get_balance(), 100)

    def test_deposit_non_number_raises(self):
        for bad in ("100", None, True):
            with self.subTest(bad=bad):
                with self.assertRaises(TypeError):
                    self.account.deposit(bad)
        self.assertEqual(self.account.get_balance(), 0)

    # --- withdraw ---
    def test_withdraw_decreases_balance(self):
        self.account.deposit(100)
        self.account.withdraw(40)
        self.assertEqual(self.account.get_balance(), 60)

    def test_withdraw_entire_balance(self):
        self.account.deposit(100)
        self.account.withdraw(100)
        self.assertEqual(self.account.get_balance(), 0)

    def test_withdraw_more_than_balance_raises(self):
        self.account.deposit(100)
        with self.assertRaises(InsufficientFundsError):
            self.account.withdraw(100.01)
        self.assertEqual(self.account.get_balance(), 100)

    def test_withdraw_from_empty_account_raises(self):
        with self.assertRaises(InsufficientFundsError):
            self.account.withdraw(1)
        self.assertEqual(self.account.get_balance(), 0)

    def test_withdraw_zero_raises_and_balance_unchanged(self):
        self.account.deposit(100)
        with self.assertRaises(ValueError):
            self.account.withdraw(0)
        self.assertEqual(self.account.get_balance(), 100)

    def test_withdraw_negative_raises_and_balance_unchanged(self):
        self.account.deposit(100)
        with self.assertRaises(ValueError):
            self.account.withdraw(-10)
        self.assertEqual(self.account.get_balance(), 100)

    def test_withdraw_non_number_raises(self):
        self.account.deposit(100)
        with self.assertRaises(TypeError):
            self.account.withdraw("10")
        self.assertEqual(self.account.get_balance(), 100)

    # --- combined ---
    def test_sequence_of_transactions(self):
        self.account.deposit(200)
        self.account.withdraw(50)
        self.account.deposit(25)
        self.account.withdraw(75)
        self.assertEqual(self.account.get_balance(), 100)

    def test_accounts_are_independent(self):
        other = BankAccount()
        self.account.deposit(500)
        self.assertEqual(other.get_balance(), 0)


if __name__ == "__main__":
    unittest.main()
