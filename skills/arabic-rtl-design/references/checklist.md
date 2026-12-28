# RTL review checklist

40 items, grouped. Rule ids match `scripts/rtl-audit.mjs` output so a failing
audit line points at the item here.

## Direction and layout

- [ ] `RTL001` `<html>` carries `lang="ar"` and `dir="rtl"`.
- [ ] `RTL002` No `body { direction: rtl }` as the only direction rule.
- [ ] `RTL003` No `margin-left/right` or `padding-left/right` in Arabic-scoped CSS.
- [ ] `RTL004` No `left:` / `right:` positioning; `inset-inline-*` instead.
- [ ] `RTL005` No `text-align: left|right`; `start|end` instead.
- [ ] `RTL006` No `border-left/right`; `border-inline-*` instead.
- [ ] `RTL007` No `float: left|right`; `inline-start|end` instead.
- [ ] Corner radii use logical corner names when asymmetric.
- [ ] Grid and flex order untouched; the layout mirrors because direction changed.

## Typography

- [ ] `RTL008` No non-zero `letter-spacing` in Arabic text.
- [ ] `RTL009` No `text-transform: uppercase`.
- [ ] `RTL010` No `font-style: italic`.
- [ ] `RTL011` No `text-align: justify` on Arabic paragraphs.
- [ ] `RTL012` Body text 16px or larger; nothing below 13px above the fold.
- [ ] `RTL013` Body line height between 1.65 and 1.9.
- [ ] One font family for UI plus at most one display family.
- [ ] Weights 500/600 for UI instead of 400.
- [ ] Vocalised (tashkeel) text at line height 2.0+ with no clipping.
- [ ] Font files preloaded, `font-display: swap`, two weights maximum.

## Numbers, dates, bidi

- [ ] `RTL019` One numeral system per screen, one table, one sentence.
- [ ] `RTL015` Phone, email, URL, IBAN and OTP fields are `dir="ltr"`.
- [ ] Every interpolated id, name, phone and URL wrapped in `<bdi>`.
- [ ] No LRM/RLM characters stored in data.
- [ ] Dates written with month names for humans, ISO in storage.
- [ ] Money formatted through one shared formatter.
- [ ] Plurals handled with all six Arabic categories.
- [ ] Percent, currency and unit never reorder around the number.

## Forms

- [ ] Labels above fields, start-aligned, required marker after the label.
- [ ] Errors under the field with `role="alert"` and `aria-describedby`.
- [ ] Both digit sets accepted on input, normalised before submit.
- [ ] Submit button first in DOM order, secondary action second.
- [ ] Custom selects place the chevron with `inset-inline-end`.
- [ ] Focus order matches visual order when tabbing.

## Tables and scrolling

- [ ] First column rightmost without DOM reordering.
- [ ] Text cells `start`, numeric cells `end` with `tabular-nums`.
- [ ] Actions column on the end side.
- [ ] Sticky columns use `inset-inline-start`.
- [ ] `RTL014` No `scrollLeft` arithmetic; `scrollIntoView` or direction-aware code.
- [ ] Truncated Arabic text keeps at least 6 characters of meaning.

## Icons, motion, media

- [ ] `RTL016` Directional icons mirrored; clocks, media, logos not.
- [ ] `RTL017` No rotated Arabic text (axis labels, tabs, badges).
- [ ] `RTL018` No `scaleX(-1)` on a logo or product image.
- [ ] Entrances and progress fills come from the start edge.
- [ ] Carousel index math inverted for RTL.
- [ ] `prefers-reduced-motion` honoured.

## Final pass

- [ ] Rendered at 1280 wide and 390 wide and inspected.
- [ ] `node scripts/rtl-audit.mjs` clean on touched directories.
