"""MaharaTech: ISTQB Foundation Level — test design techniques as code.

The syllabus techniques turned into generators so a test analyst can produce
cases mechanically instead of by memory: equivalence partitions, boundary
values, decision tables and a simple statement/branch coverage checker.
"""
from itertools import product


def equivalence_partitions(low: int, high: int, values: list) -> dict:
    """Classify values into below / inside / above the valid range."""
    result = {"below": [], "valid": [], "above": []}
    for v in values:
        if v < low:
            result["below"].append(v)
        elif v > high:
            result["above"].append(v)
        else:
            result["valid"].append(v)
    return result


def boundary_values(low: int, high: int) -> list:
    """The 3-value boundary set: just inside, on and just outside each edge."""
    return [low - 1, low, low + 1, high - 1, high, high + 1]


def decision_table(conditions: list) -> list:
    """Every combination of True/False conditions, one row per rule."""
    if not conditions:
        raise ValueError("need at least one condition")
    return [dict(zip(conditions, combo)) for combo in product([True, False], repeat=len(conditions))]


def branch_coverage(edges: list, covered: list) -> float:
    """Percentage of decision branches exercised by the executed edges."""
    if not edges:
        raise ValueError("no edges")
    hit = len(set(edges) & set(covered))
    return round(100 * hit / len(edges), 2)


def is_fully_covered(edges: list, covered: list) -> bool:
    return branch_coverage(edges, covered) == 100.0
