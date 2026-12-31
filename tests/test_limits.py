import unittest
from unittest.mock import patch
from scripts.fetch_data import fetch_limits


def pool(total, day=20261231):
    return {"rc": 0, "data": {"tc": total, "qdate": day, "pool": []}}


class LimitTests(unittest.TestCase):
    @patch("scripts.fetch_data._get")
    def test_total_is_not_list_length(self, get):
        get.side_effect = [pool(77), pool(0)]
        self.assertEqual(fetch_limits("2026-12-31"), {"limit_up": 77, "limit_down": 0})

    @patch("scripts.fetch_data._get")
    def test_partial_and_stale(self, get):
        for bad in [pool(10, 20261230), pool(-1), pool(True), RuntimeError(), {"data": None}]:
            get.side_effect = [bad, pool(16)]
            self.assertEqual(fetch_limits("2026-12-31"), {"limit_up": None, "limit_down": 16})
