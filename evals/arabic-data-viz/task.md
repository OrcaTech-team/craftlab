# Task: Arabic connectivity chart

Chart mobile cellular subscriptions per 100 inhabitants for Egypt, Saudi Arabia
and the UAE, 2019-2024, for an Arabic business report. Title, axis labels and
caption in Arabic. One chart, one source line.

## Conditions

- `baseline/index.html` - built with no skill loaded.
- with-skill: `skills/arabic-data-viz/examples/chart.html`, generated from
  `examples/mobile-subscriptions.json` with `scripts/make_chart.mjs`.

Both use the same data, from the World Bank `IT.CEL.SETS.P2` series fetched on
2026-12-28.

## Grader

`node skills/arabic-data-viz/scripts/viz-audit.mjs <file> --json`
