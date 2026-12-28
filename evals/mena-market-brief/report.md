# mena-market-brief: results

| Condition | Score | Sources | Assumptions | Competitor rows |
| --- | --- | --- | --- | --- |
| baseline | 35/100 | 0 | 0 | 0 |
| with-skill | 100/100 | 5 | 9 | 5 |

Grader: `python skills/mena-market-brief/scripts/brief_lint.py <path> --json`.

## What the baseline did

Produced a plausible one-pager: "$180 million in 2025, 14% CAGR to 2030",
"prices range from $10 to $50", "80% gross margin", "1,000 customers = 3 million
EGP". None of those numbers has a source, a method or a year-specific
definition. "Sources: Statista, GSMA, company websites, industry reports" is not
a source list. It reads exactly like a brief a client would forward to their
board, which is why this failure is expensive.

## What the with-skill brief did

Stated the decision question, built the size from three labeled assumptions and
one verified price point, showed the top-down and bottom-up figures and explained
the 4.6x gap instead of averaging it, converted EGP to USD at a dated rate,
listed five competitors with the price column filled where a price is public and
"not public" where it is not, and separated nine assumptions from five sources.

## Caveat

The brief is honest about what it could not verify (the VAT rate, the payment
rails, the law number). That is the point: a brief that shows its gaps is
usable, a brief that hides them is not. It still needs a human to fill those
gaps before it goes to a client.
