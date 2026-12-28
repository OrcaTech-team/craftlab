# Task: Arabic clinic dashboard

Build a single-page Arabic dashboard for a clinic subscription product called
"دفتر", for an Egyptian audience. It needs: a header with navigation, four KPI
cards (revenue, orders, average order value, renewal rate), a six-month revenue
chart, a short "add customer" form (name, mobile, email, plan), and a table of
the last four orders with amount, date and status.

Constraints: one HTML file, no framework, works at 1280px and 390px, Arabic
copy, Egyptian pounds.

## Conditions

- `baseline/` - built with no skill loaded: the default output for this brief.
- `with-skill/` - built following `skills/arabic-rtl-design/SKILL.md`.

The two builds are the files in the skill's `examples/` directory:

- baseline: `skills/arabic-rtl-design/examples/before/index.html`
- with-skill: `skills/arabic-rtl-design/examples/after/index.html`

They were built from the same content brief, in that order, and both were
rendered and inspected at 1280x1000 and 390x844 before being committed.

## Grader

`node skills/arabic-rtl-design/scripts/rtl-audit.mjs <file> --json`

Counting rule: errors and warnings as reported by the tool, unmodified.
