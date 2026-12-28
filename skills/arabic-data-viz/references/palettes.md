# Palettes with measured contrast

Contrast ratios below are WCAG 2.1 ratios computed against the stated
background. Text needs 4.5:1, marks (bars, lines) need 3:1.

## Categorical, light background (#FFFFFF)

| # | Hex | On white | On #0F0F14 | Use |
| --- | --- | --- | --- | --- |
| 1 | `#1F6FA5` | 5.42:1 | 3.53:1 | first series, links, primary accent |
| 2 | `#A65F0B` | 4.93:1 | 3.88:1 | second series |
| 3 | `#5B6B7A` | 5.48:1 | 3.48:1 | third series, neutral comparison |
| 4 | `#1B7F5A` | 4.96:1 | 3.85:1 | fourth series, positive status |
| 5 | `#6B4E9B` | 6.59:1 | 2.90:1 | fifth series only |
| 6 | `#0F6B63` | 6.36:1 | 3.01:1 | sixth series only |

Every one of these clears 4.5:1 on white, so the same hex works for the bar and
for its label. On the dark surface only the first four clear 3:1.

## Status

| Meaning | Hex | On white |
| --- | --- | --- |
| positive, paid, growth | `#1B7F5A` | 4.96:1 |
| negative, overdue, decline | `#B42318` | 6.57:1 |
| warning, pending | `#A65F0B` | 4.93:1 |
| neutral, no data | `#5B6B7A` | 5.48:1 |

Do not use color alone: pair every status with a word or a shape.

## Sequential (one hue, light to dark)

`#E7F1F8` → `#BBD8EA` → `#7FB6D6` → `#3F8CBB` → `#1F6FA5` → `#14496B`

Use for intensity: heat maps, choropleths, density. Adjacent steps should differ
by at least 1.2:1 in contrast so they stay separable in print; check the pair you
actually use.

## Diverging

`#B42318` ← `#E7A9A3` ← `#F4F7FA` → `#A9CBE0` → `#1F6FA5`

Two hues, neutral middle. Label both ends with what they mean
(`انخفاض` / `ارتفاع`), never with "negative"/"positive" alone.

## Dark mode (#0F0F14 background)

| Role | Hex | On #0F0F14 |
| --- | --- | --- |
| series 1 | `#4FB3E8` | 8.14:1 |
| series 2 | `#E0A93B` | 9.02:1 |
| series 3 | `#8CC7E6` | 10.40:1 |
| series 4 | `#8FBF6A` | 8.95:1 |
| ink | `#F4F7FA` | 17.78:1 |
| muted | `#A7B3BF` | 8.96:1 |
| grid | `#253040` | 1.43:1 |

Dark-mode series are lighter, not the same hex dimmed. Recompute contrast; a
palette that passes on white usually fails on black.

## Cultural notes that change a choice

- **Green** is the Saudi national color. Using green to mean "good" in a chart
  that also shows Saudi data reads as a category, not a status. Use the blue
  series for data and reserve green for status words.
- **Gold and deep green** read as premium in Gulf brand work; **Nile blue and
  warm sand** read as Egyptian. Neither is a data palette; keep them for chrome.
- Avoid imagery that implies alcohol, gambling or interest-bearing finance when
  the chart is for a Saudi government or family audience.
- Red carries a stronger negative charge than in English markets. Use it for
  actual failures, not for "slightly below target".
