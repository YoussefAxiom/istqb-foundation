"""Tests for testdesign.py. Run with: python -m unittest -v"""
import unittest

from testdesign import (boundary_values, branch_coverage, decision_table,
                        equivalence_partitions, is_fully_covered)


class TestDesign(unittest.TestCase):
    def test_partitions(self):
        result = equivalence_partitions(1, 100, [0, 1, 50, 100, 101])
        self.assertEqual(result["below"], [0])
        self.assertEqual(result["valid"], [1, 50, 100])
        self.assertEqual(result["above"], [101])

    def test_boundaries(self):
        self.assertEqual(boundary_values(1, 100), [0, 1, 2, 99, 100, 101])

    def test_decision_table_size(self):
        table = decision_table(["is_member", "has_coupon", "over_100"])
        self.assertEqual(len(table), 8)
        self.assertEqual(len({tuple(sorted(r.items())) for r in table}), 8)

    def test_decision_table_needs_conditions(self):
        with self.assertRaises(ValueError):
            decision_table([])

    def test_branch_coverage(self):
        edges = ["a", "b", "c", "d"]
        self.assertEqual(branch_coverage(edges, ["a", "b"]), 50.0)
        self.assertTrue(is_fully_covered(edges, ["a", "b", "c", "d"]))
        self.assertFalse(is_fully_covered(edges, ["a"]))

    def test_coverage_ignores_duplicates(self):
        self.assertEqual(branch_coverage(["a", "b"], ["a", "a"]), 50.0)


if __name__ == "__main__":
    unittest.main()
