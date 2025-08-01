
# test_process_orders.py

import unittest
from process_orders import process_orders

class TestProcessOrders(unittest.TestCase):

    def test_product_not_in_inventory(self):
        orders = [{"product": "apple", "quantity": 2}]
        inventory = {"banana": 5}
        with self.assertRaises(ValueError) as context:
            process_orders(orders, inventory)
        self.assertIn("Product 'apple' not found in inventory", str(context.exception))

    def test_not_enough_stock(self):
        orders = [{"product": "apple", "quantity": 10}]
        inventory = {"apple": 5}
        with self.assertRaises(ValueError) as context:
            process_orders(orders, inventory)
        self.assertIn("Not enough stock for 'apple'", str(context.exception))

    def test_successful_order_reduces_inventory(self):
        orders = [{"product": "apple", "quantity": 3}]
        inventory = {"apple": 5}
        result = process_orders(orders, inventory)
        self.assertEqual(result, orders)
        self.assertEqual(inventory["apple"], 2)  # 5 - 3 = 2

    def test_multiple_successful_orders(self):
        orders = [
            {"product": "apple", "quantity": 2},
            {"product": "banana", "quantity": 1}
        ]
        inventory = {"apple": 3, "banana": 1}
        result = process_orders(orders, inventory)
        self.assertEqual(result, orders)
        self.assertEqual(inventory["apple"], 1)
        self.assertEqual(inventory["banana"], 0)

if __name__ == '__main__':
    unittest.main()
