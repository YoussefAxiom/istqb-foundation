# ISTQB Foundation Level: test plan and test design package

The practical package for the **ISTQB Foundation Level** course on MaharaTech (ITIDA). The course is about the vocabulary and the techniques, so the work here is a test plan and a set of test designs for a real, public practice site, using the techniques the syllabus names.

**Course:** ISTQB Foundation Level, MaharaTech (ITIDA), completed December 2026.
**Certificate:** [verify it](https://maharatech.gov.eg/mod/customcert/verify_certificate.php?code=mOovSwqkX6) · Credential ID `mOovSwqkX6` · [image](certificate/certificate.png)

**System under test:** [automationexercise.com](https://automationexercise.com/), a public shop whose owner states on the home page that it exists for automation and testing practice. No account was created and nothing was purchased.

## What is in here

| File | What it is |
| --- | --- |
| `test-plan.md` | Scope, objectives, approach, entry and exit criteria, risks, and the test levels for this system |
| `test-design-techniques.md` | Equivalence partitioning, boundary value analysis, decision table and state transition, each applied to a named feature |
| `test-cases.csv` | The 14 cases that come out of those designs, ready to run |
| `certificate/certificate.png` | The certificate, captured from the issuer's verification page |

## How the design was built

1. Read the site's navigation and the features a shopper can actually reach: home, catalogue, product detail, search, cart, login, signup, contact.
2. Picked the four techniques the syllabus requires and matched each to the feature where it earns its place. Boundary value analysis goes on the search field and the cart quantity, not on the login form where it proves nothing.
3. Wrote one case per partition and per boundary, so the count of cases is driven by the design and not by guesswork.
4. Set exit criteria before running anything, so "done" is defined in advance.

The cases are designed, not executed, in this repository. The execution side, with real observed results, lives in the [software-testing-concepts-techniques](https://github.com/YoussefAxiom/software-testing-concepts-techniques) repository, which runs the same site.

## Why the plan is written this way

A one-person test effort on a public practice site does not need a 40-page IEEE plan. It needs the parts that change decisions: what is in scope, what "good enough" means, which risks are worth the time, and what has to be true before testing starts. The plan here keeps those four and drops the rest.

## The checker

`check_cases.py` validates the set instead of trusting it: required columns, unique ids, a known technique and priority, a non-empty expected result, and which of the four syllabus design techniques the set never uses.

It earned its place immediately. On its first real run it found two malformed rows: `TC-03` and `TC-10` each had a comma inside the expected result without quotes, so those rows carried 10 and 11 fields instead of 9 and every later column shifted. Both are fixed in the committed CSV, and CI now runs the checker on every push.

```bash
python check_cases.py test-cases.csv   # exits 1 and names the problem
python -m unittest -v                  # 9 tests on the checker
```

## Interview question

**You designed 18 cases with four techniques. How do you know the set is enough, and what does the count not tell you?**

The count tells you nothing. What makes the set defensible is coverage by design technique and by feature, with the exit criteria written before running anything - here every one of the four syllabus techniques is used, and every reachable feature has at least one case. What it still does not tell you: whether the expected results (the oracle) are right, and whether a path nobody thought about is untested. A green set is evidence of care, not of correctness.

## A worked test sheet and a defect report

Two documents that turn the techniques into something a team can use:

- [`input-field-test-sheet.md`](input-field-test-sheet.md) - one input field (the catalogue search) designed with equivalence partitions and boundary values, and the cases that fall out of it.
- [`defect-report.md`](defect-report.md) - a complete report, filled with the one real observation from the executed session in the sibling repository, and filed as an observation rather than a defect because the expectation was arguable.

## Interview question: what is the difference between an error, a defect and a failure?

An **error** is the human mistake - a developer writes `>=` where `>` was meant. A **defect** is that mistake in the code: the wrong comparison now exists in a build. A **failure** is a defect executing and producing a wrong observable result, such as a search that returns one product too many. The chain matters because the three are found in different places: a review finds the defect before it ships, a test finds the failure, and neither of them tells you who made the error - which is why a good report describes the failure and its evidence, not the person.
