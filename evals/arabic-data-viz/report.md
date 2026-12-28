# arabic-data-viz: results

| Condition | Errors | Warnings | File |
| --- | --- | --- | --- |
| baseline | 5 | 6 | `evals/arabic-data-viz/baseline/index.html` |
| with-skill | 0 | 0 | `skills/arabic-data-viz/examples/chart.html` |

Grader: `node skills/arabic-data-viz/scripts/viz-audit.mjs <path> --json`.

## What the baseline got wrong

LTR time axis, no `dir` on the SVG, rotated Arabic series labels, a mix of
Arabic-Indic and Western digits, 10px labels, `#C3CBD5` text on white (1.6:1),
series colors that are three tints of the same blue, no unit in the axis title,
no source line, no table fallback.

## What the with-skill build does

Time runs right to left, y axis on the right, unit in the axis title, one
numeral system, series colors at 4.5:1 or better on white, 13px labels, a source
line with the release name and access date, and the numbers repeated in a
`<details>` table.

## Caveat

The grader checks the rules the skill states. A chart that passes can still be
the wrong chart for the question.
