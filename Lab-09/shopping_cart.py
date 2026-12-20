"""Task 4 - ShoppingCart (production code)."""
class ShoppingCart:
    def __init__(self):
        self._items = {}          # name -> {"price": float, "quantity": int}
        self._discount = 0        # percentage, 0-100

    @staticmethod
    def _is_number(value):
        return isinstance(value, (int, float)) and not isinstance(value, bool)

    def add_item(self, name, price, quantity):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("name must be a non-empty string")
        if not self._is_number(price) or price <= 0:
            raise ValueError("price must be a positive number")
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("quantity must be a whole number greater than zero")

        if name in self._items:
            # same product again: update its quantity (and keep the latest price)
            self._items[name]["quantity"] += quantity
            self._items[name]["price"] = price
        else:
            self._items[name] = {"price": price, "quantity": quantity}

    def remove_item(self, name):
        if name not in self._items:
            raise KeyError(f"item '{name}' is not in the cart")
        del self._items[name]

    def get_total(self):
        subtotal = sum(i["price"] * i["quantity"] for i in self._items.values())
        return round(subtotal * (1 - self._discount / 100), 2)

    def get_item_count(self):
        return sum(i["quantity"] for i in self._items.values())

    def apply_discount(self, percentage):
        if not self._is_number(percentage) or not 0 <= percentage <= 100:
            raise ValueError("discount must be between 0 and 100")
        self._discount = percentage
