import os
import tempfile
import unittest

import check_cases

HEADER = "id,title,technique,feature,preconditions,steps,test_data,expected_result,priority\n"
GOOD = ('TC-01,Login ok,Equivalence partitioning,Login,Signed out,'
        '"1. open 2. type",a real account,User reaches the account page,High\n')


def write(text):
    handle = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8")
    handle.write(text)
    handle.close()
    return handle.name


class CheckCasesTest(unittest.TestCase):
    def tearDown(self):
        for path in getattr(self, "paths", []):
            os.unlink(path)

    def run_on(self, text):
        path = write(text)
        self.paths = getattr(self, "paths", []) + [path]
        return check_cases.load(path)

    def test_good_set_is_consistent(self):
        header, rows = self.run_on(HEADER + GOOD)
        self.assertEqual(check_cases.check(header, rows), [])

    def test_missing_column_is_reported(self):
        header, rows = self.run_on("id,title\nTC-01,x\n")
        self.assertIn("missing column: technique", check_cases.check(header, rows))

    def test_duplicate_id_is_reported(self):
        header, rows = self.run_on(HEADER + GOOD + GOOD)
        problems = check_cases.check(header, rows)
        self.assertTrue(any("duplicate id TC-01" in p for p in problems), problems)

    def test_unknown_technique_is_reported(self):
        bad = GOOD.replace("Equivalence partitioning", "Vibes")
        header, rows = self.run_on(HEADER + bad)
        self.assertTrue(any("unknown technique" in p for p in check_cases.check(header, rows)))

    def test_empty_expected_result_is_reported(self):
        bad = ('TC-02,Login fails,Equivalence partitioning,Login,Signed out,'
               '"1. open",x,,High\n')
        header, rows = self.run_on(HEADER + bad)
        self.assertTrue(any("empty expected_result" in p for p in check_cases.check(header, rows)))

    def test_coverage_counts_each_technique(self):
        second = GOOD.replace("TC-01", "TC-02").replace(
            "Equivalence partitioning", "Boundary value analysis")
        header, rows = self.run_on(HEADER + GOOD + second)
        by_technique, by_feature = check_cases.coverage(rows)
        self.assertEqual(by_technique["Equivalence partitioning"], 1)
        self.assertEqual(by_technique["Boundary value analysis"], 1)
        self.assertEqual(by_feature["Login"], 2)

    def test_completeness_lists_unused_design_techniques(self):
        header, rows = self.run_on(HEADER + GOOD)
        self.assertEqual(
            check_cases.completeness(rows),
            ["boundary value analysis", "decision table", "state transition"],
        )

    def test_completeness_is_case_insensitive(self):
        row = GOOD.replace("Equivalence partitioning", "STATE TRANSITION")
        header, rows = self.run_on(HEADER + row)
        self.assertNotIn("state transition", check_cases.completeness(rows))

    def test_main_returns_one_on_problems(self):
        path = write(HEADER + GOOD.replace("Equivalence partitioning", "Vibes"))
        self.paths = getattr(self, "paths", []) + [path]
        self.assertEqual(check_cases.main(["check_cases.py", path]), 1)


if __name__ == "__main__":
    unittest.main()
