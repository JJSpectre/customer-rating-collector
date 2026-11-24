# Customer Rating Collector

A Python tool that takes five customer ratings (1 to 5 stars) for a product, draws a text bar chart of how the ratings are spread out, and uses a clear set of rules to categorize the product and recommend what the team should do next.

Built as a project for an introductory programming course at UNC Charlotte. The scenario: a feedback team was reviewing ratings by hand, and different people were making different calls from the same numbers. This program applies the same rules every time.

## How to run it

1. Install [Python 3](https://www.python.org/downloads/)
2. Download `customer_rating_collector.py`
3. Open a terminal in that folder and run:

```
python customer_rating_collector.py
```

## Example

Input: product "Wireless Earbuds" with ratings 4, 5, 2, 4, 2

```
========== Customer Rating Report ==========
Product: Wireless Earbuds

Rating Breakdown:
5 stars | # (1)
4 stars | ## (2)
3 stars |  (0)
2 stars | ## (2)
1 star  |  (0)

Average rating: 3.4 out of 5
Unhappy customers (1 or 2 stars): 2
--------------------------------------------
Overall category: Mixed
Recommendation: Follow up with unhappy customers.
============================================
```

If any rating is outside 1 to 5, the program shows an error instead of a report.

## Decision rules

| Average rating | Category |
|---|---|
| 4.5 or higher | Outstanding |
| 3.5 to under 4.5 | Positive |
| 2.5 to under 3.5 | Mixed |
| Below 2.5 | Negative |

Recommendations are checked in order, and the first match wins:

1. Average of 4.0 or higher with no unhappy customers (1 or 2 stars): feature the product in marketing
2. Three or more unhappy customers, or an average below 2.5: pause sales and investigate
3. At least one unhappy customer: follow up with them
4. Otherwise: keep collecting feedback

## How I built it

- Wrote the decision rules as comments at the top of the file before writing any code
- Planned the program flow with a flowchart
- Split the logic into two functions, `is_valid_rating()` and `count_rating()`, to keep the main program readable
- Tested every category, every recommendation, the invalid input case, and averages just above and below each boundary
