# Choosing a chart for Arabic data

| Question | Use | Why, in Arabic specifically |
| --- | --- | --- |
| Compare categories | horizontal bars, sorted by value | category names fit without rotation |
| Show change over time | line, 6-12 points | month names fit under the axis horizontally |
| Part of a whole | 100 percent stacked bar | pie labels collide once they are Arabic |
| Ranking | horizontal bars with values at the end | reading order right to left stays intact |
| Distribution | histogram | no labels on individual points |
| Correlation | scatter, outliers labeled | two Arabic labels per point is enough |
| Progress to a target | bullet or gauge with one number | avoids a dual axis |
| Two metrics, different units | two small multiples | dual axes confuse in any language |
| Geography | choropleth with a legend | place names on a map need a size threshold |
| Table of numbers | native table, not a chart | Arabic numerals align better in a table |

## Sizes that work

- Bar thickness 18-28px; gap between bars 30-40 percent of the bar.
- Line width 2-2.5px; points only when there are fewer than 10.
- Chart height 240-320px on desktop, 200-240px on mobile.
- Title 16-18px, subtitle 13-14px, ticks 12-13px, source 12px.

## What to cut

- No 3D, no shadows, no gradients on data marks.
- No dual y axes.
- No pie with more than four slices; use a sorted bar.
- No legend when the series are labeled directly.
- No gridlines on a bar chart that has value labels.
- No animation on a static report figure; if you animate, honour
  `prefers-reduced-motion`.

## The caption

Every figure carries three lines under it, in this order:

1. **What it shows**, if the title does not already say it.
2. **Source**: issuing body, release name, reference period, access date.
3. **Definition**, when the metric is easy to misread (`لكل 100 نسمة`, `شامل
   الضريبة`, `بالأسعار الجارية`).

Example:

```markdown
![اشتراكات الموبايل لكل 100 نسمة](chart.png)
*المصدر: World Bank Open Data، مؤشر IT.CEL.SETS.P2 (بيانات ITU)، 2019-2024،
اطُّلع عليه 2026-12-28. القيمة لكل 100 نسمة، وقد تتجاوز 100 بسبب تعدد الشرائح.*
```
