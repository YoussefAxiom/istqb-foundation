# Test plan: automationexercise.com

| | |
| --- | --- |
| **Version** | 1.0 |
| **Date** | 29 December 2026 |
| **Author** | Youssef Ahmed |
| **System under test** | automationexercise.com, public shop, Chrome |
| **Test basis** | The site's own navigation, product catalogue and forms, plus the ISTQB Foundation Level syllabus for vocabulary |

## 1. Objective

Find out whether a shopper can browse, search, put items in a cart and sign in, and whether the site tells the truth when something goes wrong. The test effort is aimed at the parts a first-time visitor touches, because that is where a broken shop costs the most.

## 2. Scope

**In scope**

- Home page: loads, navigation present, featured products render with a name and a price
- Catalogue: product count, product tiles, category and brand filters
- Product detail: name, price and availability match the catalogue tile
- Search: a real term and a term with no matches
- Cart: empty state, add one item, quantity change, remove
- Login: valid form submission, wrong password, empty fields
- Signup: required-field handling and duplicate email
- Contact form: required fields

**Out of scope**

- Payment and checkout with real money. The site has no payment step and no purchase was made.
- Accounts: no account was created, so anything behind a successful login is untested.
- Performance, load, security and accessibility testing. Different skills, different tools, and none of them is what this course covers.
- Mobile browsers.

## 3. Test approach

Risk-based, manual, black box. The four design techniques in `test-design-techniques.md` generate the cases in `test-cases.csv`. Each case carries the technique that produced it, so coverage can be checked against the design rather than against a feeling.

No automation in this package. The point of this repository is the design; the same site is automated separately in [selenium-qa-suite](https://github.com/YoussefAxiom/selenium-qa-suite).

## 4. Test levels and types

| Level | What it means here |
| --- | --- |
| Component | Not applicable: there is no access to the site's code, only its pages |
| Integration | A page that depends on another: product detail after a catalogue click, cart after add-to-cart |
| System | A whole shopper journey: home → catalogue → product → cart |
| Acceptance | Not run: no requirements document exists, so there is nothing to accept against |

Types covered: functional, usability (empty states and error messages), and a small amount of data validation.

## 5. Entry criteria

- The site responds and the home page renders.
- The catalogue shows at least one product, otherwise nothing downstream can be tested.
- The browser session is clean: empty cart, signed out.

## 6. Exit criteria

- Every case in `test-cases.csv` has a result recorded, pass, fail or blocked.
- Every failure has either a defect report or a note saying why it is not a defect.
- The four design techniques each have at least one executed case.

Testing stops when those three hold, not when the time runs out.

## 7. Risks, and what was done about them

| Risk | Impact | Response |
| --- | --- | --- |
| The site changes under the test | Cases fail for the wrong reason | Every case records the URL and the date it was run |
| No requirements to test against | "Correct" is a judgement call | Expected results come from what the page itself promises: a price shown in the catalogue must be the price on the detail page |
| Shared public site, other people's data | Cannot create accounts or place orders | Test data is synthetic, no account was created, nothing was purchased |
| Cart state lives in the session | A stale cart corrupts later cases | The cart is cleared between cases that depend on it |
| One tester, no review | A blind spot survives | The design is written down per technique so a second person can check the coverage |

## 8. Deliverables

`test-cases.csv` (the designed cases), `test-design-techniques.md` (the derivation), and an execution log kept in the companion repository where the cases were actually run.
