# arabic-rtl-design: results

| Condition | Errors | Warnings | File |
| --- | --- | --- | --- |
| baseline | 27 | 14 | `skills/arabic-rtl-design/examples/before/index.html` |
| with-skill | 0 | 0 | `skills/arabic-rtl-design/examples/after/index.html` |

Grader: `node skills/arabic-rtl-design/scripts/rtl-audit.mjs <path> --json`.

## What changed

The baseline build is the same content, laid out the way an LTR page usually
gets translated: `direction: rtl` on `body`, physical margins, letter-spaced
labels, uppercase Latin kickers, `font-size: 13px`, `line-height: 1.35`, mixed
Arabic-Indic and Western digits, a phone field without `dir`, a mirrored logo
and clock, rotated Arabic chart labels, numbers aligned to the wrong edge, and a
`translateX` animation.

The with-skill build fixes each of those and adds the things the baseline simply
did not have: a 17px body at 1.75 line height, one numeral system, `<bdi>` around
every value, `dir="ltr"` on the phone and email fields, horizontal chart labels,
tabular numerals in the table, and month names instead of `28/12/2026`.

## What the grader does not measure

Whether the page is well designed. Both builds share a layout; the audit counts
mechanical RTL violations, not taste. A visual read of the two screenshots in
`assets/screenshots/` is still required, and that read is a judgement call by one
person.
