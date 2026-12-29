# Test design techniques, applied

Four techniques from the ISTQB Foundation syllabus, each on the feature where it actually earns its place. Every case in `test-cases.csv` comes from one of these, and the case ID says which.

## 1. Equivalence partitioning: login

The email field accepts any text, but only one partition can ever succeed. Splitting the input space:

| Partition | Example | Expected |
| --- | --- | --- |
| A registered email, correct password | a real account | logged in |
| A registered email, wrong password | `qa.probe.2026@example.com` / `WrongPass123` | "Your email or password is incorrect!" |
| An email that is not registered | `nobody@example.com` / any password | same message as above |
| A string that is not an email at all | `notanemail` | rejected or the same message |

One case per partition is enough. Testing ten wrong passwords proves the same thing ten times.

Deliberate choice: the site's error message does not say which of the two values was wrong. That is the safer design, and a case asserts the message stays that way.

## 2. Boundary value analysis: the search field and cart quantity

Boundaries, not middles.

| Field | Boundaries | Cases |
| --- | --- | --- |
| Search, empty | 0 characters | search submits, catalogue unchanged or empty result |
| Search, 1 character | 1 | some result or a clean empty result |
| Search, a term with no match | `zzzqqq` | zero products, and a message the user can act on |
| Search, very long term | 200 characters | no crash, no server error page |
| Cart quantity | 0, 1, 2, 9999 | 0 and 9999 are the interesting ones: does the cart accept a nonsense quantity? |

The middle of a range is where defects hide least often. The edges are where validation is forgotten.

## 3. Decision table: signup

The signup form has four conditions that combine, so a table beats a list of cases.

| # | Name filled | Email filled | Email is new | Password filled | Expected |
| --- | --- | --- | --- | --- | --- |
| 1 | yes | yes | yes | yes | account created |
| 2 | no | yes | yes | yes | blocked, name required |
| 3 | yes | no | - | yes | blocked, email required |
| 4 | yes | yes | no | yes | blocked, email already exists |
| 5 | yes | yes | yes | no | blocked, password required |
| 6 | no | no | - | no | blocked, first missing field named |

Rules 2 to 6 all end in "blocked", but they are not the same test: the message tells the user which field to fix, and a form that only says "error" fails rule 6 while passing 1.

## 4. State transition: the cart

The cart is a small state machine, and the interesting cases are the transitions, not the states.

| From | Event | To | Case |
| --- | --- | --- | --- |
| Empty | open the cart page | Empty, with a message and a link to the catalogue | TC-09 |
| Empty | add a product | One line, quantity 1, line total equals the price | TC-10 |
| One line | change quantity to 3 | Line total becomes 3 × price | TC-11 |
| One line | remove the line | Empty again | TC-12 |
| One line | reload the page | The line survives, because the cart is in the session | TC-13 |
| One line | sign out, if signed in | Cart behaviour after logout is undefined by the site, so this is recorded, not asserted | TC-14 |

A transition that leaves the cart in a state the user cannot explain is a defect even when no error message appears.

## What the techniques deliberately do not cover

- Combinations of every filter at once. The site has three category levels and eight brands; the full cross product is 24 combinations for very little information. The partition cases cover each dimension once.
- Anything behind a successful login. No account was created, so no case depends on one.
