import unittest
from dataclasses import replace
from datetime import datetime, timezone, timedelta
from decimal import Decimal
from src.payment_matching import Order, Payment, matches

class MatchingTests(unittest.TestCase):
    def setUp(self):
        now = datetime(2026, 1, 1, tzinfo=timezone.utc)
        self.order = Order(Decimal('8.00'), 'USDT', now, 'payer-example', 'receiver-example')
        self.payment = Payment('test-1', Decimal('8.00'), 'USDT', now + timedelta(minutes=5), 'payer-example', 'receiver-example', True)

    def test_matching(self):
        self.assertTrue(matches(self.order, self.payment, set()))

    def test_duplicate(self):
        self.assertFalse(matches(self.order, self.payment, {'test-1'}))

    def test_expired(self):
        self.assertFalse(matches(self.order, replace(self.payment, received_at=self.order.created_at + timedelta(minutes=31)), set()))

    def test_wrong_amount(self):
        self.assertFalse(matches(self.order, replace(self.payment, amount=Decimal('7')), set()))

    def test_wrong_payer(self):
        self.assertFalse(matches(self.order, replace(self.payment, payer_id='other'), set()))

    def test_unconfirmed(self):
        self.assertFalse(matches(self.order, replace(self.payment, confirmed=False), set()))

if __name__ == '__main__':
    unittest.main()
