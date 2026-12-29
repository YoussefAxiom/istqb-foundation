# Test sheet: the catalogue search field

One input field, designed properly, is the smallest complete example of test design. The field is the search box on `/products` of the public practice shop, and the design below is the one the case set uses.

## The field

| | |
| --- | --- |
| Control | free-text search input, submitted with the form |
| Accepted input | any string, including empty |
| Visible behaviour | the catalogue is filtered, or a "searched products" heading appears with no results |

## Equivalence partitions

| partition | example | expected |
| --- | --- | --- |
| a term that exists | `dress` | only matching products are shown |
| a term that does not exist | `zzzqqq` | no products, and a message the user can act on |
| a partial word | `dre` | either matches on substring or returns nothing, but never an error |
| mixed case | `DRESS` | same result as `dress` |
| leading and trailing spaces | ` dress ` | same result as `dress` |
| an empty field | (empty) | catalogue unchanged, no crash |

## Boundary values

| boundary | why it matters |
| --- | --- |
| length 0 | the empty submission, the cheapest crash |
| length 1 | the shortest real query; some indexes refuse single characters |
| a very long term (255+ characters) | the server or the index may truncate or reject |
| a term with a quote or `<script>` | the result must be text, never markup |

## Cases produced

| case | what it covers |
| --- | --- |
| TC-05 | the empty submission |
| TC-04 | a term that matches nothing, which is also the one observation in the run |
| the remaining search cases in `test-cases.csv` | the partial word, the case-insensitive match and the whitespace variant |

## Why not more cases

Four partitions and four boundaries produce at most eight cases for one field. Adding cases beyond that adds confidence, not coverage, and the syllabus calls that out: the design decides the number, not the appetite.
