import unittest
from tools.decision_check import coverage


class Financing(unittest.TestCase):
    def test_smaller_or_later(self):
        self.assertTrue(coverage(40, 10, 55, 5, ["close", -80])["sufficient"])
        self.assertEqual(coverage(40, 10, 45, 5, ["close", -80]),
                         dict(sufficient=False, gap=10, first_breach=2))
        self.assertEqual(coverage(40, 10, 55, 5, [-80, "close"]),
                         dict(sufficient=False, gap=50, first_breach=1))
        for events in [[-80], ["close", "close"], ["close", None]]:
            with self.assertRaises(ValueError):
                coverage(40, 10, 55, 5, events)
