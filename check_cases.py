#!/usr/bin/env python3
"""Check the ISTQB test-case set: schema, ids, technique coverage and completeness.

Run it on test-cases.csv. It exits 0 when the set is consistent and 1 when it is not,
printing every problem it finds instead of stopping at the first one.
"""

import csv
import sys
from collections import Counter

REQUIRED = ["id", "title", "technique", "feature", "preconditions", "steps",
            "test_data", "expected_result", "priority"]

# The four design techniques the Foundation syllabus names.
DESIGN_TECHNIQUES = {
    "equivalence partitioning",
    "boundary value analysis",
    "decision table",
    "state transition",
}

# Check types that are not design techniques but legitimately appear in a set.
CHECK_TYPES = {"smoke", "integration", "data validation"}

TECHNIQUES = DESIGN_TECHNIQUES | CHECK_TYPES

PRIORITIES = {"high", "medium", "low"}


def load(path):
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames or [], list(reader)


def check(header, rows):
    problems = []
    for name in REQUIRED:
        if name not in header:
            problems.append(f"missing column: {name}")
    if problems:
        return problems

    seen = set()
    for index, row in enumerate(rows, start=2):
        case_id = (row.get("id") or "").strip()
        if not case_id:
            problems.append(f"line {index}: no id")
        elif case_id in seen:
            problems.append(f"line {index}: duplicate id {case_id}")
        seen.add(case_id)

        for field in ("title", "feature", "steps", "expected_result"):
            if not (row.get(field) or "").strip():
                problems.append(f"{case_id or 'line %d' % index}: empty {field}")

        technique = (row.get("technique") or "").strip().lower()
        if technique not in TECHNIQUES:
            problems.append(f"{case_id}: unknown technique {technique!r}")

        priority = (row.get("priority") or "").strip().lower()
        if priority and priority not in PRIORITIES:
            problems.append(f"{case_id}: unknown priority {priority!r}")

    return problems


def coverage(rows):
    by_technique = Counter((row["technique"] or "").strip() for row in rows)
    by_feature = Counter((row["feature"] or "").strip() for row in rows)
    return by_technique, by_feature


def completeness(rows):
    """Which of the four syllabus design techniques this set never uses."""
    used = {(row["technique"] or "").strip().lower() for row in rows}
    return sorted(DESIGN_TECHNIQUES - used)


def main(argv):
    path = argv[1] if len(argv) > 1 else "test-cases.csv"
    header, rows = load(path)
    problems = check(header, rows)

    print(f"{path}: {len(rows)} cases, {len(header)} columns")
    by_technique, by_feature = coverage(rows)
    print("\ndesign technique vs check type, by count:")
    for name, count in sorted(by_technique.items()):
        print(f"  {name:<28} {count}")
    print("\nby feature:")
    for name, count in sorted(by_feature.items()):
        print(f"  {name:<28} {count}")

    missing = completeness(rows)
    for name in missing:
        print(f"\nwarning: no case uses the {name} technique")

    if problems:
        print(f"\n{len(problems)} problem(s):")
        for problem in problems:
            print("  -", problem)
        return 1
    print("\nconsistent")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
