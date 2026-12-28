---
name: arabic-research
description: Research Arabic-speaking markets and law from Arabic primary sources, not from English summaries - query crafting in Arabic and English, official gazettes and authorities, document verification, faithful translation and citations. Use when a question needs Egyptian, Saudi or Gulf facts, regulation, statistics or market data that must hold up to a source check.
license: MIT
metadata:
  author: OrcaTech
  origin: orcatech-original
  version: "1.0.0"
  verified: "2026-12-28"
---

# Arabic Research

Arabic sources are not a translation layer under English ones. The gazette, the
authority's own page and the statistics release are the primary record; English
write-ups about them are usually weeks late and often wrong on numbers, dates
and scope. Research the Arabic record, then translate it yourself, keeping the
original term next to your rendering.

The failure this skill prevents: a confident answer built on an English blog
post that cited a draft law, or on a Gulf-wide figure applied to one country.

## 1. Ask the question twice, in two languages

Write the question in Arabic and in English before searching. The two searches
find different things: Arabic finds the official record, English finds
international coverage and company filings.

- **Arabic query**: use the domain's own words, not a literal translation.
  `ضريبة القيمة المضافة` not `value added tax`; `الجريدة الرسمية` not
  `official newspaper`; `اللائحة التنفيذية` not `executive regulations`.
- **English query**: same entity plus `regulation`, `law`, `ministry`,
  `statistics`, `market size`. Useful for IMF/World Bank/ITU coverage and for
  listed-company disclosures.
- **Search the variants, not just one spelling**:
  - hamza: `إلكتروني` / `الكتروني` / `ألكتروني`
  - ta marbuta: `هيئة` / `هيئه`
  - ya/alif maqsura: `مصطفى` / `مصطفي`
  - digits: `٢٠٢٦` and `2026`, `١٥٪` and `15%`
  - definite article: with and without `ال` (`قانون العمل` / `العمل`)
  - English transliteration: `ZATCA` / `هيئة الزكاة والضريبة والجمارك`
- **Operators that work on Arabic content**: quoted phrases for exact legal
  terms, `site:` for one authority, `filetype:pdf` for releases and gazettes,
  `-site:` to drop aggregators. Google indexes Arabic PDFs well; Bing is often
  better for older gazette issues.

Twenty-five worked query patterns: [`references/query-patterns.md`](references/query-patterns.md).

## 2. Go to the source that owns the fact

| The question is about | The source that owns it | Not |
| --- | --- | --- |
| a law or decree | the official gazette, or the authority's legislation page | news article, law-firm blog |
| a tax rate or deadline | the tax authority's own page | accountant's LinkedIn post |
| population, prices, unemployment | the national statistics office | a market-research summary |
| a licence or permit | the regulator's licensing page | a consultancy deck |
| government tenders | the national procurement portal | a vendor's press release |
| a company's numbers | the exchange filing or the company's own disclosure | a news report about it |
| a market size | your own calculation from statistics plus a stated method | a single "the market is $X billion" line |

The per-country source map with what each body publishes and how to cite it:
[`references/source-map.md`](references/source-map.md).

Rule: when an English source and an Arabic official source disagree on a number
or a date, the Arabic official source wins until you can show it is outdated.

## 3. Verify the document before you rely on it

For any law, decree or official release, record six facts before quoting it:

1. **Issuer** - the exact body that issued it, in Arabic and English.
2. **Instrument number** - `قانون رقم 151 لسنة 2020`, `قرار وزاري رقم 1234 لسنة 2026`.
3. **Date** - issue date, publication date, and effective date are three
   different dates. Most mistakes come from quoting the publication date as the
   effective date.
4. **Status** - draft, approved, in force, amended, suspended, or repealed. A
   cabinet draft that the press covered is not law.
5. **Amendments** - search the instrument number plus `تعديل` and check the
   latest consolidated text. Quoting a 2020 article that was amended in 2025 is
   the most common error in Arabic compliance writing.
6. **Page or article** - `المادة 12` or the gazette page, so a reader can land
   on the same line you did.

Verification protocol, including how to read a gazette issue and how to tell a
draft from an in-force text: [`references/verification.md`](references/verification.md).

## 4. Translate without distorting

- Keep the Arabic term, then a transliteration or literal gloss, then the
  working English: `اللائحة التنفيذية (al-lā'iḥa al-tanfīdhiyya, the executive
  regulations)`.
- Do not translate institution names into invented English. Use the body's own
  English name if it publishes one (`Zakat, Tax and Customs Authority`), else
  transliterate and gloss.
- Keep numbers, units and dates exactly as the source prints them, then add the
  converted form in brackets. Never silently convert a Hijri date.
- Legal terms are not synonyms. `قرار` is a decision or decree, `لائحة` is
  regulations, `تعميم` is a circular, `مرسوم` is a decree by a ruler, `قانون
  اتحادي` is a federal law in the UAE. Glossary of 40 terms:
  [`references/glossary-ar-en.md`](references/glossary-ar-en.md).
- Do not "clean up" a quote. If the Arabic is clumsy, translate it clumsily and
  say so; paraphrase only with an explicit marker.
- Direction of the mistake matters: an over-literal translation is visible and
  fixable, a confident paraphrase of a legal sentence is not.

## 5. Cite so the claim can be checked

Every factual sentence that a reader could dispute carries a source marker, and
every marker resolves to an entry with: issuer, title in Arabic, instrument
number, date, page or article, URL, and the date you accessed it.

```markdown
صدر قانون حماية البيانات الشخصية بالقانون رقم 151 لسنة 2020 [S1]، وتتولى
اللائحة التنفيذية تحديد صلاحيات الجهاز القومي لتنظيم الاتصالات [S2].

[S1]: الجريدة الرسمية، قانون رقم 151 لسنة 2020 بإصدار قانون حماية البيانات
      الشخصية، 2020-07-15، العدد 28 مكرر (أ)، ص. 3، https://manshurat.org/،
      اطُّلع عليه 2026-12-28.
[S2]: الجهاز القومي لتنظيم الاتصالات، ...
```

- Archive anything you cite that could change: `https://web.archive.org/save/<url>`
  and cite the archive URL alongside the live one.
- Cite the Arabic title even when you write in English. A reader who wants to
  check you needs the searchable string.
- One number, one source. If two sources give different figures, show both and
  say which you used and why.

`scripts/cite_check.py` grades a finished report against these rules:

```bash
python scripts/cite_check.py report.md            # score and problems
python scripts/cite_check.py report.md --json     # machine output
python scripts/cite_check.py report.md --check-urls   # also fetch each source
```

## 6. Answer shape

1. **The answer**, in two or three sentences, with the decisive number or rule.
2. **What it rests on**: 2-4 bullets, each with its source marker.
3. **What is uncertain**: drafts vs in force, figures that conflict, data older
   than 18 months, anything you could not reach.
4. **What would change the answer**: the amendment, the release, the decision
   that would move it.

Never pad the answer with background the reader did not ask for. A four-line
answer with four real citations beats two pages of context.

## 7. Anti-patterns

| Pattern | Why it fails |
| --- | --- |
| Citing a news article for a law | articles describe drafts, quote partially, and expire |
| Using an English translation of a law as the law | translations lag amendments and flatten scope |
| Quoting Wikipedia Arabic for anything regulatory | circular, undated, no instrument number |
| Treating a Gulf-wide figure as a country figure | Saudi and UAE markets differ by an order of magnitude |
| Reporting a percentage without its base and year | meaningless in high-inflation economies |
| Mixing fiscal and calendar years | Egypt's fiscal year ends 30 June, the Gulf's 31 December |
| Quoting a market size with no method | a number is not a market |
| Trusting a source you could not open | if you could not read it, you cannot cite it |

## 8. Deliverable checklist

- [ ] Question written in Arabic and English; both searched.
- [ ] Each key claim has a source that owns the fact.
- [ ] Every instrument carries number, date, status and article or page.
- [ ] Amendments checked (`تعديل`) before quoting an older text.
- [ ] Arabic term kept beside every translated term.
- [ ] Figures carry year, base, currency and unit.
- [ ] Every source has an access date; volatile pages archived.
- [ ] `cite_check.py` run and its findings addressed.
- [ ] Uncertainty section written, even when short.

## References

- [`references/source-map.md`](references/source-map.md) - verified primary
  sources per country, what each publishes, and how to cite it.
- [`references/query-patterns.md`](references/query-patterns.md) - 25 query
  patterns with real examples.
- [`references/verification.md`](references/verification.md) - document identity,
  gazette reading, draft vs in force, amendment checks.
- [`references/glossary-ar-en.md`](references/glossary-ar-en.md) - 40 legal and
  regulatory terms with translation rules.
