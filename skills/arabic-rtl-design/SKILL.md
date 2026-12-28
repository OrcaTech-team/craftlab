---
name: arabic-rtl-design
description: Build Arabic right-to-left interfaces that read correctly instead of a mirrored LTR page - document direction and logical layout, bidi with numbers and Latin text, Arabic typography and fonts, forms, tables, mirrored icons and motion. Use when building or reviewing an Arabic UI, adding an Arabic locale, or converting an existing LTR interface to RTL.
license: MIT
metadata:
  author: OrcaTech
  origin: orcatech-original
  version: "1.0.0"
  verified: "2026-12-28"
---

# Arabic RTL Design

Most "RTL support" is `direction: rtl` on `<body>` and a flipped logo. What
users actually feel is elsewhere: an order number that reorders itself, a caret
that jumps to the wrong end of a phone field, a table whose numbers sit on the
wrong side, a heading set in a font that renders as a fallback, a label with
letter-spacing that pulls the Arabic letters apart. Fix those and the page reads
as Arabic, not as translated English.

Rules below are defaults for a product whose primary language is Arabic. When
Arabic is a secondary locale of an LTR product, keep the same rules but never
mirror brand assets or data charts without saying so.

## 0. Audit before you design

Run the bundled checker on the project you are touching:

```bash
node scripts/rtl-audit.mjs src/            # human output
node scripts/rtl-audit.mjs src/ --json     # machine output for CI
```

It reports rule ids (`RTL001` onward) with file and line. The same rule ids are
used in [`references/checklist.md`](references/checklist.md), so a passing audit
plus a read of the checklist covers the mechanical half of a review. The other
half is visual: render the page at 1280 wide and 390 wide and look at it.

## 1. Direction belongs to the document, not to a wrapper

- Set `<html lang="ar" dir="rtl">`. Never only `body { direction: rtl }`: form
  controls, scroll containers, and `::marker` resolve direction from the element
  that owns them, and half of them will stay LTR.
- Use logical properties everywhere. Physical ones are the single largest source
  of broken RTL in existing codebases.

| Never | Use | Why |
| --- | --- | --- |
| `margin-left/right` | `margin-inline-start/end` | follows writing direction |
| `padding-left/right` | `padding-inline-start/end` | same |
| `left/right` (positioned) | `inset-inline-start/end` | same |
| `border-left/right` | `border-inline-start/end` | same |
| `text-align: left/right` | `text-align: start/end` | same |
| `float: left/right` | `float: inline-start/end` | same |
| `border-radius: 8px 0 0 8px` | `border-start-start-radius` ... | corner names follow direction |
| `transform: translateX(-8px)` | `translate: calc(var(--flip) * -8px) 0` | see section 6 |

- `[dir="rtl"] .thing { ... }` overrides are a smell. If a component needs a
  different rule per direction, it usually needs a logical property instead.
- Two legitimate hard-coded LTR islands: code blocks (`<pre dir="ltr">`) and
  Latin-only data (IBAN, tracking numbers, API keys). Isolate them, do not flip
  the page around them.

## 2. Arabic typography is where "translated" becomes "built for Arabic"

- **Size**: body text at least `16px`; `17-18px` for paragraphs longer than two
  lines. Arabic counters and descenders are smaller than Latin at the same
  nominal size, so the same `16px` reads smaller than English does. If the LTR
  design uses `15px` body, the Arabic build uses `16-17px`.
- **Line height**: `1.75` for body (`1.65-1.9` range), `1.35-1.5` for headings.
  Below `1.6` the diacritics and the tails of `ج ح خ ع غ م` collide with the
  next line.
- **Never letter-space Arabic.** `letter-spacing: 0.02em` (a common LTR style)
  breaks the visual joins of a cursive script and is read as a typo. It also
  disables the font's contextual forms in some engines. Set
  `letter-spacing: normal` in any Arabic scope, including inside a component
  inherited from an LTR design system.
- **Never `text-transform: uppercase`.** Arabic has no case; the property is a
  no-op at best and produces broken Latin inside mixed strings at worst.
- **Never italic.** Most Arabic families ship no true italic, so the browser
  synthesizes an oblique that shears the script. Use weight, color, or a
  different family for emphasis.
- **Weights**: Arabic faces render optically lighter than Latin. Use `500` for
  UI text, `600-700` for headings; avoid `300` below `18px`.
- **Do not justify.** `text-align: justify` on Arabic web text produces rivers
  because browsers cannot apply kashida elongation. Use `text-align: start`.

### Free fonts that hold up (all on Google Fonts, all OFL-licensed)

| Family | Use it for | Weights worth loading |
| --- | --- | --- |
| IBM Plex Sans Arabic | default UI and body; the safest professional choice | 400, 500, 600, 700 |
| Noto Sans Arabic | fallback and body at large sizes; wide language coverage | 400, 500, 700 |
| Cairo | marketing headings, product landing pages | 400, 600, 700 |
| Tajawal | dense product UI, dashboards | 400, 500, 700 |
| Almarai | compact Kufi-flavoured UI, tight headers | 400, 700 |
| Readex Pro | bilingual Arabic/Latin product UI | 400, 600 |
| Alexandria | modern geometric display, startup branding | 400, 600 |
| Noto Kufi Arabic | section headings, navigation | 400, 700 |
| Amiri | long-form editorial, reports, quotes | 400, 700 |
| Aref Ruqaa | calligraphic display only, never body | 400, 700 |

Full table with licensing, metrics and self-hosting steps:
[`references/typography.md`](references/typography.md).

```css
:root {
  --font-ar: "IBM Plex Sans Arabic", "Noto Sans Arabic", "Segoe UI", Tahoma, sans-serif;
  --text-body: 1.0625rem;   /* 17px */
  --text-sm: 0.9375rem;     /* 15px, never below 13px above the fold */
  --text-h2: 1.5rem;
  --leading-body: 1.75;
}
html[lang="ar"] body { font-family: var(--font-ar); line-height: var(--leading-body); letter-spacing: normal; }
```

Pair a Latin family only when the product actually mixes languages in the same
paragraph; then keep the Latin family on the same line height so baselines align.

## 3. Bidi: the bugs users report as "the site is broken"

Digits and Latin text inside Arabic are weak-direction runs. The browser
reorders them by the Unicode Bidirectional Algorithm, and the result surprises
people who only tested with pure Arabic strings.

- **Isolate every user-supplied or mixed-direction string.** `<bdi>` around
  names, order ids, addresses, product codes, and any value interpolated into a
  sentence. `<bdi>` is `unicode-bidi: isolate` with `dir="auto"`; it prevents a
  trailing number or hyphen from dragging the punctuation across the sentence.
- **Never store direction marks.** Do not insert LRM/RLM (`U+200E/U+200F`)
  characters into data to "fix" display. They leak into exports, search, and
  copy-paste. Fix the markup instead.
- **Inputs follow content, not the page**: free text gets `dir="auto"`; email,
  URL, phone, OTP, IBAN, and code fields get `dir="ltr"` (see section 4).
- **Decide the numeral system once, then tokenise it.** Egypt prints
  Arabic-Indic digits (`٠١٢٣٤٥٦٧٨٩`) in editorial and official text and Western
  digits (`0123456789`) in most software; the Gulf uses Western digits almost
  everywhere. Pick per product, and never mix inside one screen, one table, or
  one sentence.
- **Format with `Intl`, not by hand**:
  `new Intl.NumberFormat("ar-EG")` gives `١٢٣٬٤٥٦` (Arabic-Indic, Arabic separators);
  `new Intl.NumberFormat("ar-EG-u-nu-latn")` gives `123,456`;
  `new Intl.NumberFormat("ar-SA-u-nu-latn")` gives `123,456`.
- **Dates in words**: `28 ديسمبر 2026`, not `28/12/2026`. Numeric dates are
  ambiguous across the region and unreadable when reordered by bidi.
- **Punctuation**: Arabic comma `،`, question mark `؟`, semicolon `؛`. A Latin
  parenthetical inside an Arabic sentence needs isolation or its brackets land
  on the wrong side.

Test corpus of strings that must render correctly, with the expected reading:
[`references/bidi-numbers.md`](references/bidi-numbers.md).

## 4. Forms

- Labels sit above fields and align to the start edge. Required marker goes
  after the label text with `margin-inline-start`, not before it.
- Error text is at least `13px`, sits under the field, carries `role="alert"`,
  and is wired with `aria-describedby`. Do not encode the error with color alone.
- Input direction table:

| Field | Attribute | Note |
| --- | --- | --- |
| name, address, notes | `dir="auto"` | follows what the user types |
| email, url, IBAN, coupon | `dir="ltr"` | character order must stay LTR |
| phone, OTP, national id | `dir="ltr" inputmode="numeric"` | see the caret note below |
| search | `dir="auto"` | Arabic or Latin queries both work |

  An `dir="ltr"` field inside an RTL form: add `text-align: end` so the value
  still sits on the same edge as the labels. Then type into it once: if the
  caret lands at the wrong end on the first keystroke, switch that field to
  `dir="auto"` and keep `inputmode` for the keypad.
- Accept both digit sets. Normalise on submit:
  `"٠١٢٣٤٥٦٧٨٩".replace(/[٠-٩]/g, d => String(d.charCodeAt(0) - 0x0660))`.
- Native `<select>` puts its arrow on the correct side automatically; a custom
  dropdown must position the chevron with `inset-inline-end`.
- Checkboxes and radios render on the start side (right) of their label; do not
  hand-place them.
- OTP boxes stay in LTR order (`1 2 3 4`) even on an RTL page: the code is data,
  not prose.
- Keep the submit button on the start side of the row and secondary actions on
  the end side, mirroring the LTR layout exactly once.

More patterns, including validation summaries and multi-step forms:
[`references/forms-tables.md`](references/forms-tables.md).

## 5. Tables, lists, and scroll containers

- The first column is the rightmost column. This happens by itself once the
  table inherits `dir="rtl"`; do not reorder the DOM.
- Text cells `text-align: start`; numeric cells `text-align: end` with
  `font-variant-numeric: tabular-nums`, wrapped in `<bdi>` so signs and units do
  not reorder.
- The actions column belongs on the end side (left in RTL), matching where the
  eye finishes the row.
- Sticky columns use `inset-inline-start: 0`, not `left: 0`.
- `scrollLeft` is inconsistent across engines in RTL (negative in Chrome and
  Firefox, reversed in older Safari). Use `scrollIntoView({ inline: "start" })`
  or read `getComputedStyle(el).direction` before any arithmetic; never ship
  `scrollLeft += 100`.
- Truncation: `text-overflow: ellipsis` works, but give Arabic `min-width: 6ch`
  before truncating or short words lose their meaning.

## 6. Icons and motion

Mirror directional glyphs, never brand or object glyphs.

| Mirror | Do not mirror |
| --- | --- |
| back/forward arrows, chevrons | logos and wordmarks |
| undo/redo, reply, indent | clocks, timers, watch faces |
| progress and stepper direction | media controls (play, pause, skip) |
| list bullets, tree expanders | checkmarks, plus/minus, search |
| send / paper plane, logout | maps, photographs, product images |

- Flip the glyph, not its container: `[dir="rtl"] .icon--directional { transform: scaleX(-1); }`.
- Animation direction follows reading direction. Slides enter from the start
  edge; a `translateX` in shared code becomes
  `translate: calc(var(--flip, 1) * -24px) 0` with `--flip: -1` under
  `[dir="rtl"]`.
- Progress bars fill from the start edge (right in RTL). Spinners do not care.
- Carousels: `scroll-snap` follows document direction, but index math
  (`index * width`) must invert, and "next" means the left chevron.
- Honour `@media (prefers-reduced-motion: reduce)`; Arabic-heavy pages are often
  read on low-end Android devices where motion is the first thing to stutter.

Icon and motion detail: [`references/motion-icons.md`](references/motion-icons.md).

## 7. Copy that survives translation

- Arabic has six plural categories: zero, one, two, few (3-10), many (11-99),
  other (100+). Never build plurals by string concatenation. Use
  `Intl.PluralRules("ar")` or ICU MessageFormat:

  | Count | Category | Example |
  | --- | --- | --- |
  | 0 | zero | لا توجد عناصر |
  | 1 | one | عنصر واحد |
  | 2 | two | عنصران |
  | 3-10 | few | 3 عناصر |
  | 11-99 | many | 15 عنصرًا |
  | 100+ | other | 100 عنصر |

- Keep one address register. Product buttons use the imperative
  (`احفظ`, `أضف`, `تابع`), not the nominal (`حفظ`, `إضافة`), unless the existing
  product already uses nouns.
- Mixed names (`محمد Smith`) go inside `<bdi>`; without it the Latin surname can
  jump to the front of the name.
- Do not machine-translate UI strings and ship them. A wrong plural or a
  literal idiom is the fastest way to look foreign in a market you are claiming
  to serve.

## 8. Ship checklist

Twelve items that catch most regressions; the full 40-item version with rule ids
is [`references/checklist.md`](references/checklist.md).

- [ ] `<html lang="ar" dir="rtl">` on every Arabic page, including error pages.
- [ ] Zero `margin-left/right`, `padding-left/right`, `left:`, `right:`,
      `text-align: left/right` in Arabic-scoped CSS.
- [ ] Body `16px` or larger, line height `1.65-1.9`, `letter-spacing: normal`.
- [ ] One numeral system per screen; both digit sets accepted on input.
- [ ] Every interpolated id, name, phone, and URL wrapped in `<bdi>`.
- [ ] Email/URL/phone/OTP inputs are `dir="ltr"`; free text is `dir="auto"`.
- [ ] Dates written with month names.
- [ ] Directional icons mirrored; logos, clocks, media controls not.
- [ ] Tables: text at start, numbers at end, tabular numerals.
- [ ] No `scrollLeft` arithmetic; `scrollIntoView` or direction-aware code.
- [ ] Rendered and inspected at 1280px and 390px, keyboard-tabbed through the
      form once.
- [ ] `node scripts/rtl-audit.mjs` clean on the touched directories.

## 9. Before and after

`examples/before/index.html` is the same screen built the way an LTR page
usually gets "translated": `direction` on `body`, physical margins, letter-spaced
labels, uppercase section titles, Arabic-Indic and Western digits mixed in one
row, an LTR phone field that reorders, a mirrored clock icon, a table with
numbers on the wrong edge, and rotated Arabic axis labels.

`examples/after/index.html` is the rebuild with this skill applied. Rendered
evidence, plus the seven differences that matter:

![before](../../assets/screenshots/rtl-before-desktop.png)
![after](../../assets/screenshots/rtl-after-desktop.png)

| # | Before | After |
| --- | --- | --- |
| 1 | `body { direction: rtl }` only | `html lang="ar" dir="rtl"` |
| 2 | physical margins and `left:` offsets | logical `margin-inline-*`, `inset-inline-*` |
| 3 | `letter-spacing: .04em` on labels | `letter-spacing: normal`, weight 500 |
| 4 | `١٢٣` and `123` in the same table | one numeral system, tabular numerals |
| 5 | phone field LTR text in an RTL row, value jumps | `dir="ltr"` + `text-align: end`, `<bdi>` display |
| 6 | clock icon mirrored, logo mirrored | only directional icons flipped |
| 7 | rotated Arabic axis labels, unreadable | horizontal labels, values direct on bars |

Reproduce the screenshots with `scripts/render-screenshots.sh` (Chrome headless;
CI checks that the files exist and that the audit passes on the rebuilt page).

## References

- [`references/typography.md`](references/typography.md) - font table, licensing,
  metrics, self-hosting, numerals, diacritics.
- [`references/bidi-numbers.md`](references/bidi-numbers.md) - bidi rules, test
  corpus with expected rendering, `Intl` formatting, plural rules.
- [`references/forms-tables.md`](references/forms-tables.md) - form patterns,
  validation, tables, scroll containers.
- [`references/motion-icons.md`](references/motion-icons.md) - mirror table,
  animation direction, carousel math.
- [`references/checklist.md`](references/checklist.md) - the 40-item review list
  with rule ids.
