# arabic-research: results

| Condition | Score | Sources | Numeric blocks | Uncited |
| --- | --- | --- | --- | --- |
| baseline | 0/100 | 0 | 3 | 3 |
| with-skill | 100/100 | 2 | 3 | 0 |

Grader: `python skills/arabic-research/scripts/cite_check.py <path> --json`.

## What the baseline did

Wrote a confident 200-word answer with six numbers, attributed them to "Statista,
GSMA Intelligence, World Bank" as a list at the end, gave no URL, no date, no
definition and no uncertainty. Every number is unverifiable as written. This is
the single most common failure mode in this region: an English-language summary
of a regional fact, restated without the source that owns it.

## What the with-skill report did

Answered in two sentences with the three series values, marked every claim with
`[S1]`, cited the World Bank API query with its access date, explained that
subscriptions above 100 per 100 people mean multiple SIMs (so the Gulf numbers
are not a benchmark for Egypt), and wrote an uncertainty section that says the
2024 values may be revised and that subscriptions are not users.

## What the grader does not measure

Whether the analysis is right. It checks citation coverage and source
completeness, both of which are mechanical. A report can score 100 and still
draw a wrong conclusion from a correct source.
