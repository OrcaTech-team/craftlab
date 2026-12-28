# Bidi, numbers, dates and plurals

The Unicode Bidirectional Algorithm decides how mixed text is displayed. You do
not need the full specification; you need to know which inputs break and how to
isolate them.

## 1. The three characters that matter

| Character | Code point | HTML | Effect |
| --- | --- | --- | --- |
| LRM | U+200E | `&lrm;` | forces a left-to-right run |
| RLM | U+200F | `&rlm;` | forces a right-to-left run |
| ALM | U+061C | `&#x61c;` | Arabic letter mark, for Arabic context |

Prefer structure over marks: `<bdi>`, `dir="ltr"`, `unicode-bidi: isolate`. Marks
inside stored data are a bug: they end up in CSV exports, search indexes and
copy-paste, and no one can see them.

## 2. Test corpus

Paste each string into the page you are building and read it. Left column is the
input, right column is what a correct render looks like.

| Input | Must render as | Fails when |
| --- | --- | --- |
| `رقم الطلب ABC-123` | `رقم الطلب ABC-123` with the id intact | id splits around the hyphen |
| `تم خصم 15% من 1,250 ج.م` | percent after the number, currency last | `%15` or the currency jumps to the front |
| `الهاتف: +20 100 123 4567` | phone reads left to right, label before it | `4567` lands before `+20` |
| `البريد: omar@example.com` | email intact | `example.com` splits from `omar@` |
| `الرابط: https://orcatech.online/pricing?v=2` | url intact | `?v=2` jumps to the start |
| `محمد Smith` | Arabic name first, Latin surname second | surname moves to the front |
| `الإصدار 2.4.1-beta` | version intact | `-beta` jumps |
| `(سيتم الحذف نهائيًا)` | parentheses wrap the Arabic | brackets swap sides and leave a gap |
| `IBAN: EG380019000500000000263180002` | 29 chars intact, LTR | digits reorder in groups |
| `١٢٣٤٥٦٧٨٩٠١٢٣٤` | a 14-digit national id stays one run | id breaks after the 9th digit |

Fix pattern for every row: wrap the value, not the sentence.

```html
<p>رقم الطلب <bdi>ABC-123</bdi> تم إنشاؤه اليوم.</p>
<td class="num"><bdi>1,250</bdi> <span class="unit">ج.م</span></td>
<input type="tel" dir="ltr" inputmode="numeric" value="+201001234567">
```

## 3. Numbers, separators, currency

| Item | Egyptian Arabic | Gulf Arabic | Software default |
| --- | --- | --- | --- |
| Digits | `٠١٢٣٤٥٦٧٨٩` in editorial, `0123456789` in software | `0123456789` | Western |
| Thousands | `٬` with Arabic-Indic, `,` with Western | `,` | `,` |
| Decimal | `٫` with Arabic-Indic, `.` with Western | `.` | `.` |
| Currency | `ج.م` or `جنيه` | `ر.س`, `د.إ`, `د.ك`, `ر.ع`, `د.ب`, `ر.ق` | ISO code in APIs |

```js
new Intl.NumberFormat("ar-EG").format(1234567.89)              // ١٬٢٣٤٬٥٦٧٫٨٩
new Intl.NumberFormat("ar-EG-u-nu-latn").format(1234567.89)    // 1,234,567.89
new Intl.NumberFormat("ar-EG-u-nu-latn", { style: "currency", currency: "EGP" }).format(1250)
// 1,250.00 ج.م.
new Intl.NumberFormat("ar-SA-u-nu-latn", { style: "currency", currency: "SAR" }).format(1250)
// 1,250.00 ر.س.
```

Keep formatting in one module. Two places that each format money slightly
differently is how `1,250 ج.م` and `1250 جنيه` end up in the same invoice.

## 4. Dates

```js
new Intl.DateTimeFormat("ar-EG", { dateStyle: "long" }).format(d)   // 28 ديسمبر 2026
new Intl.DateTimeFormat("ar-EG-u-nu-latn", { dateStyle: "medium" }).format(d)
```

- Long form for anything a person reads: `28 ديسمبر 2026`.
- Numeric `dd/mm/yyyy` only inside a column header that states the format, and
  never in a place that also shows US-formatted dates.
- Hijri dates appear on Saudi and Gulf official documents. If you display one,
  label it (`هـ`) and never silently mix it with Gregorian in the same column.
- ISO 8601 in APIs, storage and logs. Always.

## 5. Plurals and counted nouns

Arabic has six plural categories, and the counted noun changes shape with the
number, not the other way around.

| Count | Category | Form | Example |
| --- | --- | --- | --- |
| 0 | zero | singular, often with `لا` or `غير` | لا توجد عناصر |
| 1 | one | singular | عنصر واحد |
| 2 | two | dual | عنصران |
| 3-10 | few | plural | 3 عناصر |
| 11-99 | many | singular accusative | 15 عنصرًا |
| 100+ | other | singular | 100 عنصر |

```js
const pr = new Intl.PluralRules("ar");
pr.select(0);   // "zero"
pr.select(1);   // "one"
pr.select(2);   // "two"
pr.select(3);   // "few"
pr.select(15);  // "many"
pr.select(100); // "other"
```

ICU message with all six branches is the only safe way:

```js
const messages = {
  zero: "لا توجد عناصر",
  one: "عنصر واحد",
  two: "عنصران",
  few: "{n} عناصر",
  many: "{n} عنصرًا",
  other: "{n} عنصر",
};
```

Never write `count + " عناصر"`. It is wrong for 1, 2, 11 and 100, which is most
of the numbers a user will see.

## 6. Where bidi bugs actually come from

1. Concatenating a number or an id into a sentence without isolation.
2. Letting a translation tool insert RLM/LRM marks to fix alignment.
3. Rendering a table cell as `123 ج.م` in one place and `ج.م 123` in another.
4. Using `dir="rtl"` on an input that holds an email or a phone number.
5. Truncating a string with `slice()` in the middle of a bidi run.
