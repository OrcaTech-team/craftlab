# Arabic typography for the web

Everything here is about making Arabic text look set on purpose instead of
inherited from a Latin design system.

## 1. Metrics that decide whether text looks right

| Property | Latin default in most design systems | Arabic build |
| --- | --- | --- |
| Body size | 15-16px | 16-18px (17px is the sweet spot) |
| Line height, body | 1.4-1.5 | 1.65-1.9 (1.75 default) |
| Line height, headings | 1.1-1.25 | 1.35-1.5 |
| Letter spacing | 0 to +0.02em | always `normal`, including tracking utilities |
| Weight for UI text | 400 | 500 |
| Weight for headings | 600 | 600-700 |
| Italic | available | avoid, no true italics in most families |
| Uppercase | available | meaningless, never apply |

Why the size bump: Arabic glyphs have a smaller x-height relative to their em
box than Latin ones, and the script carries most of its information in the
baseline band plus dots above and descenders below. At the same nominal size
Arabic reads smaller, and at the same line height the descenders of
`ج ح خ ع غ م` collide with the next line's dots.

## 2. Families worth shipping

All ten are on Google Fonts under the SIL Open Font License, which allows
embedding, modification and commercial use, including self-hosting.

| Family | Character | Best use | Weights | Notes |
| --- | --- | --- | --- | --- |
| IBM Plex Sans Arabic | neutral grotesque, engineered | default UI + body | 100-700 | pairs with IBM Plex Sans for bilingual products |
| Noto Sans Arabic | humanist, very wide coverage | fallback, long body text | 100-900 variable | largest language coverage, safest fallback |
| Cairo | geometric, slightly wide | marketing, landing headings | 200-1000 variable | popular for startup sites |
| Tajawal | compact, clean | dashboards, dense UI | 200-900 | good at 14-16px in tables |
| Almarai | Kufi-flavoured, tight | product headers, nav | 300, 400, 700, 800 | only four weights, plan around them |
| Readex Pro | multi-script, even color | bilingual AR/EN UI | 160-700 variable | designed for Arabic + Latin harmony |
| Alexandria | modern geometric | brand display | 100-900 variable | good for large hero type |
| Noto Kufi Arabic | squared Kufi | section headings | 100-900 variable | poor for body copy |
| Amiri | Naskh, calligraphic classic | editorial, quotes, reports | 400, 700 | set larger (18-19px), line height 1.9 |
| Aref Ruqaa | Ruqaa calligraphy | display only, logos, covers | 400, 700 | never for UI or body |

Stack to start from:

```css
--font-ar: "IBM Plex Sans Arabic", "Noto Sans Arabic", "Segoe UI", Tahoma, sans-serif;
```

`Segoe UI` and `Tahoma` are the two fallbacks that exist on Windows and render
Arabic acceptably; `Tahoma` is the classic one and is present on macOS too.

## 3. Loading and self-hosting

Arabic subsets are small: a single weight of a UI family is usually 25-45 KB
WOFF2 for the Arabic block, so self-hosting is cheap and removes a third-party
request.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet"
      href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap">
```

Self-hosted equivalent:

1. Download the family's WOFF2 files (Google Fonts serves `arabic` and `latin`
   subsets separately; keep both).
2. Declare with `unicode-range` so Latin-only pages do not download the Arabic
   block and vice versa:

```css
@font-face {
  font-family: "IBM Plex Sans Arabic";
  src: url("/fonts/IBMPlexSansArabic-Regular.woff2") format("woff2");
  font-weight: 400;
  font-display: swap;
  unicode-range: U+0600-06FF, U+0750-077F, U+0870-088E, U+FB50-FDFF, U+FE70-FEFF;
}
```

3. Preload only the weight used above the fold, one file:

```html
<link rel="preload" href="/fonts/IBMPlexSansArabic-Regular.woff2" as="font" type="font/woff2" crossorigin>
```

Rules of thumb: load 2 weights, not 5 (Arabic files are bigger than their Latin
siblings); never load a display face for body copy; if the product is bilingual,
load the Arabic family first because it is the slower request on mobile.

## 4. Numerals inside the font

- Western digits `0123456789` are present in every Arabic family.
- Arabic-Indic digits `٠١٢٣٤٥٦٧٨٩` are present in most but not all; check the
  family's glyph coverage before you design a screen around them.
- Pick one system per product and expose it as a token, for example
  `--numeral-style: latn` in a design system. Mixing `١٢٣` in a heading with
  `123` in the table below it is the most common "looks off" complaint in
  Egyptian products.
- Tabular figures: `font-variant-numeric: tabular-nums` matters in tables and
  money columns. Not every Arabic family ships tabular figures; if the columns
  wobble, use a family that does (IBM Plex Sans Arabic and Noto Sans Arabic both
  behave) or set the numeric cells in the paired Latin family.

## 5. Diacritics (tashkeel)

- Fully vocalised text (Quranic quotes, children's material, some legal text)
  needs line height 2.0-2.2 and no `text-overflow: ellipsis` clipping.
- Do not strip tashkeel programmatically from user content: it changes meaning
  in words like `عَلِم` and `عِلْم`.
- Font size for vocalised text goes up by about 10 percent over the same text
  without diacritics.

## 6. Common mistakes seen in shipped products

| Symptom | Cause | Fix |
| --- | --- | --- |
| Text looks "thin and small" | Latin size and weight inherited | 17px body, weight 500 |
| Words look spaced out | `letter-spacing` from a Latin utility | reset to `normal` in Arabic scope |
| Emphasis looks broken | synthesized italic | weight or color instead |
| Diacritics clipped at the top | tight line height or `overflow: hidden` | line height 1.9+, padding on the line box |
| Headline looks like a fallback | display family has no Arabic glyphs | pick a family with Arabic coverage and test with a real string |
| Numbers wobble in a table | proportional figures | `tabular-nums` |
| Mixed Arabic and Latin baselines look off | two families with different metrics | match line height, or use Readex Pro |
