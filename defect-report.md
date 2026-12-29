# Defect report

A defect report exists to let someone else reproduce and judge a problem without asking you a question. The template below is filled with the one real observation from the executed session, and it is deliberately filed as an observation rather than a defect: the expectation was arguable, so it is not a bug until someone decides it is.

## DEF-001 - search with no results shows no empty-state message

| field | value |
| --- | --- |
| id | DEF-001 (observation, not confirmed as a defect) |
| title | Searching for a term that matches nothing leaves the results area blank with no message |
| reported by | Youssef Ahmed |
| date | 29 December 2026 |
| system under test | automationexercise.com, public practice shop |
| environment | Chrome, signed out, empty cart, desktop viewport |
| severity | low - the page does not break, the user is only left without an explanation |
| priority | low |
| status | open, needs a product decision |

## Steps to reproduce

1. Open `/products`.
2. Type `zzzqqq` in the search field and submit.
3. Look at the results area.

## Expected

A message that says no products matched, and a way back to the full catalogue.

## Actual

The heading `SEARCHED PRODUCTS` appears with zero product tiles, followed by the category and brand sidebar and then nothing. No text explains that nothing matched.

## Evidence

Recorded in the execution log of the sibling repository: `software-testing-concepts-techniques/execution-log.md`, case `TC-04`, verdict `Observation`.

## Why this is not filed as a defect yet

The expectation is a design opinion, not a stated requirement: nothing in the site says an empty state must exist. It becomes a defect the moment the product owner agrees that a user should be told, which is why the report says what was seen and leaves the judgement to them.

## What would close it

Either a message in the empty results area, or a decision that the current behaviour is intended - both are valid outcomes of a report like this, and both need the same evidence to make.
