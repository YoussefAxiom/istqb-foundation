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
