# Numerals, separators, currencies and units

## 1. Two digit systems, one decision

| System | Digits | Zero code point | Where it is normal |
| --- | --- | --- | --- |
| Western / Latin | `0123456789` | U+0030 | software, dashboards, finance, Gulf official print |
| Arabic-Indic | `٠١٢٣٤٥٦٧٨٩` | U+0660 | Egyptian editorial and government print, formal documents |
| Extended Arabic-Indic (Persian) | `۰۱۲۳۴۵۶۷۸۹` | U+06F0 | Iran, some Urdu text; wrong for Arab markets |

Rules:

- One system per chart, including ticks, value labels, tooltips and the table
  below it. A chart with `١٢٣` on the axis and `123` on the bars looks broken
  even to readers who accept both.
- Never mix within one string: `١٢٣,456` is unreadable.
- Pick by the audience, not by the country: an Egyptian SaaS dashboard for
  finance teams uses Western digits; the same company's printed annual report
  can use Arabic-Indic.
- If you localise by locale code, remember that `ar-EG` defaults to Arabic-Indic
  digits and `ar-SA` also defaults to Arabic-Indic in most ICU builds. Force the
  Latin numbering system explicitly when you want Western digits.

```js
const nf = (locale, opts = {}) => new Intl.NumberFormat(locale, opts);

nf("ar-EG").format(1234567.89);                 // ١٬٢٣٤٬٥٦٧٫٨٩
nf("ar-EG-u-nu-latn").format(1234567.89);       // 1,234,567.89
nf("ar-SA-u-nu-latn").format(1234567.89);       // 1,234,567.89
nf("ar-EG-u-nu-latn", { notation: "compact" }).format(24_600);   // 24 ألف
nf("ar-EG-u-nu-latn", { style: "percent" }).format(0.127);       // 12.7%
```

Separators follow the numbering system: `٬` (U+066C) for thousands and `٫`
(U+066B) for decimals with Arabic-Indic digits; `,` and `.` with Western digits.

## 2. Currencies

| Market | Local symbol | ISO | Note |
| --- | --- | --- | --- |
| Egypt | `ج.م` | EGP | also written `جنيه` in prose; 100 piastres |
| Saudi Arabia | `ر.س` | SAR | also `ريال`; 100 halalas |
| UAE | `د.إ` | AED | also `درهم`; 100 fils |
| Qatar | `ر.ق` | QAR | 100 dirhams |
| Kuwait | `د.ك` | KWD | 3 decimals, not 2 |
| Oman | `ر.ع` | OMR | 3 decimals, not 2 |
| Bahrain | `د.ب` | BHD | 3 decimals, not 2 |

- Three-decimal currencies break naive `toFixed(2)`. Use `Intl.NumberFormat`
  with `style: "currency"` and let it choose the fraction digits.
- In axis titles put the currency in words or symbol once: `الإيراد (ألف ج.م)`.
- Say whether a price is VAT-inclusive. Egypt's standard VAT rate is 14 percent,
  Saudi Arabia's is 15, the UAE's is 5, Oman's is 5, Bahrain's is 10; Qatar and
  Kuwait have no VAT. Rates change: verify against the tax authority before you
  print a chart of net versus gross.
- Do not convert currencies inside a chart without stating the rate and its
  date. In EGP-denominated series, an FX move can look like growth.

## 3. Magnitudes

| Value | Arabic label | English label |
| --- | --- | --- |
| 1,000 | ألف | thousand |
| 1,000,000 | مليون | million |
| 1,000,000,000 | مليار | billion |
| 1,000,000,000,000 | تريليون | trillion |

- Put the magnitude in the axis title (`المبيعات (مليون جنيه)`) and keep raw
  numbers on the ticks. Compact labels on every tick (`1.2م`) are hard to scan.
- Round ticks to 1, 2, 2.5 or 5 times a power of ten. Never let a formatter
  produce `١٢٬٣٤٥٫٦٧` on an axis.
- Percentages: one decimal at most, and always name the base in the caption
  (`نسبة التغيير مقارنة بالشهر السابق`).

## 4. Dates on an axis

- Month names in Arabic (`يناير`, `فبراير`, `مارس`, `أبريل`, `مايو`, `يونيو`,
  `يوليو`, `أغسطس`, `سبتمبر`, `أكتوبر`, `نوفمبر`, `ديسمبر`). Egyptian usage also
  accepts `يناير` etc.; the Levant uses `كانون الثاني` and `شباط`, so do not
  reuse a Levantine string set for an Egyptian audience.
- Fiscal years: Egypt's runs 1 July to 30 June; Saudi Arabia's runs on the
  calendar year. Label the axis `السنة المالية 2025/2026` when it matters.
- Hijri dates appear in Saudi official releases. If you plot them, label them
  (`هـ`) and do not mix them into a Gregorian axis.
