import unittest

from src.auth.permissions import can_review
from src.billing.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_fee_is_unchanged(self):
        self.assertEqual(checkout()["fee_cents"], 250)

    def test_label_is_readable(self):
        self.assertIn(checkout()["label"], ("Payment due", "Amount due"))

    def test_review_requires_the_reviewer_role(self):
        self.assertTrue(can_review("reviewer"))
        self.assertFalse(can_review("buyer"))
