---
name: arabic-data-viz
description: Chart Arabic data so it reads correctly - axis direction, Arabic-Indic versus Western numerals, units and currency in EGP and SAR, horizontal labels that stay legible, and palettes that work for Egyptian and Gulf audiences. Use when a chart, dashboard, report figure or data table has Arabic titles, labels or values.
license: MIT
metadata:
  author: OrcaTech
  origin: orcatech-original
  version: "1.0.0"
  verified: "2026-12-28"
---

# Arabic Data Visualization

An Arabic chart fails in ways an English one cannot: the axis runs the wrong
way, the labels are rotated until the script is unreadable, two numeral systems
appear in one figure, the unit sits in a tooltip instead of on the axis, and the
legend colors were chosen for a Western audience. Fix those five and the chart
is usable.

## 1. Decide numerals and units before drawing

One chart, one numeral system. This is the rule readers notice first and the
easiest to break when values are formatted in three places.

| Context | Digits | Separators | Example |
| --- | --- | --- | --- |
| Dashboard, product UI, finance | Western `0123456789` | `,` and `.` | `1,284` |
| Egyptian editorial, government print | Arabic-Indic `٠١٢٣٤٥٦٧٨٩` | `٬` and `٫` | `١٬٢٨٤` |
| Saudi / Gulf official print | either, but never mixed | match the digits | `1,284` |
| Axis ticks | match the chart's system | match | - |

```js
const fmt = (n, style = "latn") =>
  new Intl.NumberFormat(style === "arab" ? "ar-EG" : "ar-EG-u-nu-latn", { maximumFractionDigits: 1 }).format(n);
```

Units go in the axis title, once, not on every tick:

- `المبيعات (ألف جنيه)` not `12ألف` on each label.
- Percentages need their base: `نسبة النمو السنوي (%)`, and the caption says
  year over year.
- Per-capita or per-100 indicators keep the denominator in the title
  (`اشتراكات لكل 100 نسمة`), because a value above 100 is normal and confuses
  readers otherwise.

Detail: [`references/numerals-and-units.md`](references/numerals-and-units.md).

## 2. Axis direction

- **Categorical bars**: first category at the right, last at the left. This
  follows from `dir="rtl"`; do not reverse the data array.
- **Time series**: pick one and write it down. For an Arabic-primary document,
  time runs right to left (oldest at the right, newest at the left) to match the
  reading direction. For a bilingual or investor document, keep time left to
  right and say so in the caption. Mixed direction inside one report is worse
  than either choice.
- **Y axis**: labels on the right side, right-aligned, in RTL order.
- **Gridlines**: horizontal only, 1px, low contrast; vertical gridlines add
  noise in a mirrored layout.
- **Legends**: place at the top, aligned to the start edge (right), in the same
  order as the series appear in the plot.

In SVG you set direction explicitly, because SVG text does not inherit layout
direction:

```html
<svg dir="rtl" lang="ar">
  <text x="860" y="24" text-anchor="end" direction="rtl">الإيرادات الشهرية</text>
</svg>
```

Detail, including the coordinate math for an RTL time axis:
[`references/axes-and-layout.md`](references/axes-and-layout.md).

## 3. Labels that stay readable

- **Never rotate Arabic labels.** Rotated Arabic is unreadable, not just
  awkward: the script's baseline and joins assume horizontal rendering. If
  labels do not fit, switch to horizontal bars, shorten the labels, or group
  them.
- Minimum label size 12px, 13-14px preferred; axis titles 13-14px, chart titles
  16-18px.
- `font-variant-numeric: tabular-nums` on tick labels and value labels so
  columns line up.
- Put the value directly on the bar or at the line end instead of relying on a
  hover tooltip. On mobile there is no hover.
- Arabic labels run 20-40% longer than their English equivalents. Budget that
  width before choosing a layout; a 4-column grouped bar chart that works in
  English usually needs to become horizontal bars in Arabic.

## 4. Color

Default palette, tuned for OrcaTech documents and readable on white:

| Role | Hex | Contrast on white | Use |
| --- | --- | --- | --- |
| Series 1 | `#1F6FA5` | 5.4:1 | primary series, first in the legend |
| Series 2 | `#A65F0B` | 4.9:1 | second series (warm, still distinct in deuteranopia) |
| Series 3 | `#5B6B7A` | 5.5:1 | third series, neutral |
| Series 4 | `#1B7F5A` | 5.0:1 | fourth series |
| Series 5 | `#6B4E9B` | 6.6:1 | fifth series only when the chart needs it |
| Positive | `#1B7F5A` | 5.0:1 | growth, paid, success |
| Negative | `#B42318` | 6.6:1 | decline, overdue, failure |
| Grid | `#E2E9F0` | 1.2:1 | gridlines and axis rules, never text |
| Ink | `#0F0F14` | 19.1:1 | labels and titles |
| Muted | `#5A6672` | 5.9:1 | secondary labels, source line |

Rules:

- Contrast: text at 4.5:1 against its background, marks at 3:1. Every series
  color above clears 4.5:1 on white, so a series color can also be used for its
  own label. The brand cyan `#2EA3D0` is 2.9:1 on white: use it only as a fill
  behind white text or as an accent on a dark surface.
- Do not encode meaning in red versus green alone. Around a fifth of men in the
  region have some red-green deficiency, and green also carries national
  meaning in Saudi Arabia.
- Six or more categories: stop. Group into "أخرى" or split the chart.
- Sequential data: one hue, light to dark. Diverging data: two hues with a
  neutral midpoint.

Full palettes, contrast ratios and dark-mode values:
[`references/palettes.md`](references/palettes.md).

## 5. Choose the chart

| Question | Chart | Avoid |
| --- | --- | --- |
| compare categories | horizontal bars, sorted | vertical bars with long Arabic labels |
| change over time | line, 6-12 points | area charts with many series |
| part of a whole | stacked bar | pie with more than 4 slices |
| distribution | histogram or box | 3D anything |
| correlation | scatter with labeled outliers | dual-axis lines |
| ranking with a long list | horizontal bars with value labels | tables of numbers with no visual |

Detail: [`references/chart-chooser.md`](references/chart-chooser.md).

## 6. Build it, then look at it

`scripts/make_chart.mjs` generates a self-contained RTL chart from a JSON spec:

```bash
node scripts/make_chart.mjs data.json out.html
```

`scripts/viz-audit.mjs` checks a finished chart against the rules above:

```bash
node scripts/viz-audit.mjs examples/chart.html
```

It flags mixed numerals, rotated Arabic, missing units, missing source lines,
text below 12px and text that fails 4.5:1. It cannot tell you whether the chart
answers the question; only looking at it can.

Ship every chart with:

- a title that states the takeaway, not the metric (`ارتفاع الاشتراكات 12% في
  2024`, not `الاشتراكات`);
- the unit in the axis title;
- a source line with the release name and the access date;
- an accessible table (`<details>` with the same numbers) for screen readers and
  for anyone who wants the values.

## 7. Checklist

- [ ] One numeral system across ticks, labels and tooltips.
- [ ] Unit or currency in the axis title, once.
- [ ] Categorical order right to left; time direction stated in the caption.
- [ ] Y labels on the right, right-aligned, horizontal.
- [ ] No rotated Arabic text anywhere.
- [ ] Labels 12px or larger, tabular numerals.
- [ ] Values directly on bars or line ends.
- [ ] Palette from the table above; text contrast 4.5:1, marks 3:1.
- [ ] Source line with release name and access date.
- [ ] Rendered and inspected at desktop and mobile widths.
- [ ] `node scripts/viz-audit.mjs` clean.

## 8. Worked example

`examples/chart.html` plots mobile cellular subscriptions per 100 inhabitants for
Egypt, Saudi Arabia and the UAE, 2019-2024, from the World Bank's
`IT.CEL.SETS.P2` series (ITU source data), pulled from the World Bank API on
2026-12-28. Time runs right to left, the y axis sits on the right, the unit is
in the axis title, series are labeled at their ends, and the numbers are also
available as a table.

![Arabic RTL line chart](../../assets/screenshots/dataviz-example.png)

The figure is regenerated with:

```bash
node scripts/make_chart.mjs examples/mobile-subscriptions.json examples/chart.html
```

## References

- [`references/numerals-and-units.md`](references/numerals-and-units.md) - digit
  systems, separators, currencies, units and formatting code.
- [`references/axes-and-layout.md`](references/axes-and-layout.md) - RTL axis
  geometry, SVG specifics, label strategy.
- [`references/palettes.md`](references/palettes.md) - categorical, sequential
  and status palettes with contrast values, plus dark mode.
- [`references/chart-chooser.md`](references/chart-chooser.md) - chart selection
  with Arabic-specific constraints.
