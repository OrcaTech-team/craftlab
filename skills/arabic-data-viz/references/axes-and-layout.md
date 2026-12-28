# Axis geometry and layout in RTL charts

## 1. The coordinate rule

Everything in an SVG chart is positioned in absolute pixels, so direction does
not flip anything for you. Decide the mapping once:

```js
// RTL time axis: newest at the left, oldest at the right
const plot = { x: 60, y: 40, w: 700, h: 300 };   // in a 900x400 viewBox
const xFor = (i, n) => plot.x + plot.w - (i / (n - 1)) * plot.w;
// i = 0 is the oldest point and lands at the right edge
```

For categorical bars, the first category gets the largest x:

```js
const barW = plot.w / n;
const xForBar = (i) => plot.x + plot.w - (i + 1) * barW;
```

Write these two helpers once per chart and never hand-place a label.

## 2. Where things go

| Element | Position in RTL | Note |
| --- | --- | --- |
| Chart title | top, start edge (right) | `text-anchor="end"` at the right margin |
| Axis title (y) | above the y axis, right side | rotate nothing |
| Y tick labels | right of the plot, right-aligned | `text-anchor="start"` at the axis x |
| X tick labels | under the plot, centered per tick | horizontal only |
| Legend | top, start edge, series order | same order as the plot |
| Source line | bottom, start edge, 12-13px muted | release name + access date |
| Unit | in the y axis title | once |

In SVG, set direction on the root and on text that mixes scripts:

```html
<svg dir="rtl" lang="ar" viewBox="0 0 900 400">
  <text x="840" y="28" text-anchor="end" font-size="18" font-weight="600">اشتراكات الموبايل لكل 100 نسمة</text>
  <text x="840" y="52" text-anchor="end" font-size="13" fill="#5A6672">2019 - 2024</text>
</svg>
```

`direction="rtl"` on a `<text>` matters when the string mixes Arabic and digits:
without it, a label like `2024 مصر` can reorder.

## 3. Gridlines and axes

- Horizontal gridlines only, `#E2E9F0`, 1px, behind the marks.
- The baseline (zero) is darker than the gridlines: `#C8D2DC`.
- No box around the plot; no tick marks on the x axis unless the axis is
  continuous.
- 4-6 y ticks. More than 6 is noise; fewer than 4 makes reading values a guess.

## 4. Labels that fit

Arabic labels average 20-40 percent longer than the English string. Three
options, in order of preference:

1. **Horizontal bars.** Long category names go on the y axis, left-aligned to
   the start edge, with the value at the end of each bar. This solves almost
   every overflow problem.
2. **Shorten.** `الاشتراكات الشهرية المدفوعة` becomes `الاشتراكات المدفوعة`.
3. **Group.** Twelve months become four quarters.

Never rotate. If a chart needs rotated Arabic to fit, the chart type is wrong.

## 5. Lines, labels, annotations

- Label each series at its last point (the left end in an RTL time axis) instead
  of a legend box when there are three series or fewer.
- Add a 2px white halo (`paint-order: stroke; stroke: #fff; stroke-width: 3`)
  behind labels that cross a line.
- Annotate one event per chart at most, with a short Arabic sentence and a
  hairline leader.
- End the y axis at a round number, not at the maximum value.

## 6. Mobile

- Below 480px, drop to 4-5 x ticks, reduce the title to 15-16px, and move the
  legend under the title.
- Keep tap targets for any interactive element at 44px.
- Always ship the table fallback: on a 390px screen a table of six numbers is
  often more useful than the chart.
