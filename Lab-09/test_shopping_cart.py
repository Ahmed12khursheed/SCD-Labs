"""Task 4 - Unit tests for ShoppingCart (written first, TDD)."""
import unittest
from shopping_cart import ShoppingCart


class TestShoppingCart(unittest.TestCase):
    def setUp(self):
        self.cart = ShoppingCart()

    # --- empty cart ---
    def test_new_cart_is_empty(self):
        self.assertEqual(self.cart.get_total(), 0)
        self.assertEqual(self.cart.get_item_count(), 0)

    # --- add_item ---
    def test_add_single_item(self):
        self.cart.add_item("Pen", 10, 3)
        self.assertEqual(self.cart.get_total(), 30)
        self.assertEqual(self.cart.get_item_count(), 3)

    def test_add_multiple_different_items(self):
        self.cart.add_item("Pen", 10, 3)
        self.cart.add_item("Book", 250.50, 2)
        self.assertAlmostEqual(self.cart.get_total(), 531.0)
        self.assertEqual(self.cart.get_item_count(), 5)

    def test_adding_same_item_updates_quantity(self):
        self.cart.add_item("Pen", 10, 3)
        self.cart.add_item("Pen", 10, 2)
        self.assertEqual(self.cart.get_item_count(), 5)
        self.assertEqual(self.cart.get_total(), 50)

    def test_price_zero_raises(self):
        with self.assertRaises(ValueError):
            self.cart.add_item("Pen", 0, 1)

    def test_price_negative_raises(self):
        with self.assertRaises(ValueError):
            self.cart.add_item("Pen", -5, 1)

    def test_quantity_zero_raises(self):
        with self.assertRaises(ValueError):
            self.cart.add_item("Pen", 10, 0)

    def test_quantity_negative_raises(self):
        with self.assertRaises(ValueError):
            self.cart.add_item("Pen", 10, -2)

    def test_invalid_add_leaves_cart_unchanged(self):
        self.cart.add_item("Pen", 10, 1)
        for args in (("Book", -1, 1), ("Book", 5, 0)):
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    self.cart.add_item(*args)
        self.assertEqual(self.cart.get_item_count(), 1)
        self.assertEqual(self.cart.get_total(), 10)

    def test_empty_name_raises(self):
        with self.assertRaises(ValueError):
            self.cart.add_item("", 10, 1)

    # --- remove_item ---
    def test_remove_existing_item(self):
        self.cart.add_item("Pen", 10, 3)
        self.cart.add_item("Book", 100, 1)
        self.cart.remove_item("Pen")
        self.assertEqual(self.cart.get_item_count(), 1)
        self.assertEqual(self.cart.get_total(), 100)

    def test_remove_nonexistent_item_raises_keyerror(self):
        with self.assertRaises(KeyError):
            self.cart.remove_item("Ghost")

    def test_remove_nonexistent_item_keeps_cart_unchanged(self):
        self.cart.add_item("Pen", 10, 3)
        with self.assertRaises(KeyError):
            self.cart.remove_item("Ghost")
        self.assertEqual(self.cart.get_total(), 30)

    def test_remove_last_item_empties_cart(self):
        self.cart.add_item("Pen", 10, 3)
        self.cart.remove_item("Pen")
        self.assertEqual(self.cart.get_total(), 0)
        self.assertEqual(self.cart.get_item_count(), 0)

    # --- apply_discount ---
    def test_ten_percent_discount(self):
        self.cart.add_item("Book", 100, 2)
        self.cart.apply_discount(10)
        self.assertEqual(self.cart.get_total(), 180)

    def test_zero_percent_discount_changes_nothing(self):
        self.cart.add_item("Book", 100, 1)
        self.cart.apply_discount(0)
        self.assertEqual(self.cart.get_total(), 100)

    def test_hundred_percent_discount_makes_total_zero(self):
        self.cart.add_item("Book", 100, 1)
        self.cart.apply_discount(100)
        self.assertEqual(self.cart.get_total(), 0)

    def test_discount_below_zero_raises(self):
        with self.assertRaises(ValueError):
            self.cart.apply_discount(-1)

    def test_discount_above_hundred_raises(self):
        with self.assertRaises(ValueError):
            self.cart.apply_discount(100.1)

    def test_invalid_discount_keeps_previous_discount(self):
        self.cart.add_item("Book", 100, 1)
        self.cart.apply_discount(20)
        with self.assertRaises(ValueError):
            self.cart.apply_discount(150)
        self.assertEqual(self.cart.get_total(), 80)

    def test_discount_applies_to_items_added_later(self):
        self.cart.apply_discount(50)
        self.cart.add_item("Book", 100, 1)
        self.assertEqual(self.cart.get_total(), 50)

    def test_discount_does_not_change_item_count(self):
        self.cart.add_item("Pen", 10, 4)
        self.cart.apply_discount(25)
        self.assertEqual(self.cart.get_item_count(), 4)


if __name__ == "__main__":
    unittest.main()
