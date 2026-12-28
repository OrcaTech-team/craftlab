---
name: mena-market-brief
description: Produce a one-page market brief for Egypt, Saudi Arabia or the Gulf that a founder can act on - market size with a stated method, pricing in EGP and SAR, a competitor table with real price points, the regulator that applies, and the assumptions separated from the facts. Use when someone asks about market size, pricing, competitors or regulation in a MENA market.
license: MIT
metadata:
  author: OrcaTech
  origin: orcatech-original
  version: "1.0.0"
  verified: "2026-12-28"
---

# MENA Market Brief

A market brief answers one decision in one page. It is not a report. The reader
should finish it knowing whether to enter, at what price, against whom, and what
they would have to verify before spending money.

The two ways this document fails in this region: a market size with no method,
and a Gulf number applied to Egypt (or the reverse). Both look authoritative and
both are worthless.

## 1. Structure, with word limits

| Section | Content | Length |
| --- | --- | --- |
| سؤال القرار (the decision) | the one question this brief answers, and who decides | 2 lines |
| حجم السوق (size) | TAM / SAM / SOM with the method and year | 6-10 lines + one table |
| المنافسون (competitors) | 5-8 players, price points, positioning, weakness | one table |
| التسعير (pricing) | local price points, VAT treatment, payment rails | 5-8 lines |
| التنظيم (regulation) | the regulator, the licence, the data and consumer rules | one table |
| المخاطر والافتراضات (risks and assumptions) | what is assumed, what is uncertain, what would change the answer | 5 lines |
| المصادر (sources) | every [S#] with issuer, title, date, URL, access date | list |

Total: one page, 400-600 words. If it runs longer, the decision was not clear
enough.

## 2. Sizing that survives a question

Never quote a single "the market is $X billion" line. Produce a number you can
defend in three moves:

1. **Top-down anchor**: population or household count from the national
   statistics office (CAPMAS in Egypt, GASTAT in Saudi Arabia, FCSC/DSC in the
   UAE), times a penetration or spend rate you can source or label as an
   assumption.
2. **Bottom-up check**: number of plausible buyers times annual spend at your
   price. Ten lines of arithmetic beat one analyst quote.
3. **Triangulate**: if the two differ by more than 3x, say so and explain which
   one you believe and why.

Label every figure as one of:

- `[S1]` sourced: a document you read, with issuer, year and URL.
- `[A1]` assumption: your own estimate, with the reasoning in one clause.

A brief with no `[A]` labels is either copying someone or hiding its guesses.

Rules that prevent the usual errors:

- **State the year and the currency**, and whether the figure is nominal or
  real. Egyptian figures from 2022 in EGP are not comparable to 2026 without an
  inflation note.
- **Convert with a dated rate** and show both currencies:
  `1.2 مليار جنيه (≈ 24.5 مليون دولار بسعر 49.0 ج.م/دولار في 2026-12-20)`.
  An undated conversion is a guess.
- **Fiscal year**: Egypt's runs July-June, the Gulf's is the calendar year.
  Mixing them shifts every growth rate.
- **Define the slice**: "SME accounting software in Egypt" is a market;
  "software in MENA" is a press release.

Method detail with worked arithmetic: [`references/pricing.md`](references/pricing.md).

## 3. Pricing research

Collect at least five real, public price points, each with a URL and a date.
Price pages change; a price without a date is a rumour.

Record for each: vendor, plan, price, currency, billing period, VAT treatment,
what is included, and whether the price is a list price or a promotion.

- **VAT**: Egypt 14 percent standard rate, Saudi Arabia 15, UAE 5, Oman 5,
  Bahrain 10, Qatar and Kuwait none. State whether your price points are
  inclusive or exclusive, and verify the current rate with the tax authority
  before quoting a net figure.
- **Annual versus monthly**: annual discounts of 15-25 percent are normal;
  comparing a monthly price to an annual one is the most common pricing table
  error.
- **Local rails**: Egypt - Fawry, InstaPay, Meeza, cards, cash on delivery;
  Saudi - mada, STC Pay, Apple Pay; UAE - cards, Apple Pay, Aani. A pricing plan
  that assumes card-first checkout loses a large share of Egyptian SMB buyers.
- **Purchasing power**: the same $30/month product is a different decision in
  Cairo than in Riyadh. Show local price and the local comparison
  (`أقل من راتب يومين لمهندس` is more useful than a USD figure).

## 4. Competitors

Five to eight players, no more. For each: what it actually does, the entry
price, who owns it (local, regional, international), how it sells (direct,
reseller, marketplace), and its visible weakness.

Where to find them, in order: Arabic search for the category plus `برنامج`,
`تطبيق`, `منصة`; the app stores with the country filter; LinkedIn company
search filtered by country; the local startup databases (MAGNiTT, Wamda) for
funding; the procurement portal (Etimad in Saudi Arabia) to see who already
sells to government; and the trade press.

Do not list a global player as a local competitor unless it has local pricing,
local support and a local entity. "Salesforce is in the market" is not
competitive analysis for an Egyptian SMB product.

## 5. Regulation

One table: what you need, from whom, and what it costs in time. Then the two or
three rules that actually shape the product (data, consumer, sector licence).

- Egypt: company setup through GAFI, tax registration with the Egyptian Tax
  Authority, personal data under Law 151 of 2020, consumer protection rules,
  sector licences from the financial, health or telecom regulator.
- Saudi Arabia: commercial registration plus a MISA licence for foreign
  investment, ZATCA for tax and e-invoicing, SDAIA for personal data, NCA
  controls for anything touching government or critical infrastructure, CST for
  telecom and cloud.
- UAE: mainland or free zone decides the regulator; TDRA for data and digital
  government, the Federal Tax Authority for VAT and corporate tax, DFSA or ADGM
  for financial activity inside the free zones.

Country tables with the bodies, what they publish and the questions they answer:
[`references/egypt.md`](references/egypt.md),
[`references/gulf.md`](references/gulf.md).

Every regulatory line in the brief carries a source and a date. A licence
requirement quoted from memory is how a client ends up with a fine.

## 6. The brief template

Copy [`references/brief-template.md`](references/brief-template.md) and fill it.
A worked example is in [`examples/sample-brief.md`](examples/sample-brief.md).

## 7. Lint it before you send it

```bash
python scripts/brief_lint.py brief.md            # score and problems
python scripts/brief_lint.py brief.md --json
```

It checks: the six sections exist, every line with a number carries `[S#]` or
`[A#]`, every source has a URL and a date, every assumption is listed, a
currency appears, the competitor table has at least five rows, and the brief is
dated. It cannot check whether your numbers are right; that is what the sources
are for.

## 8. Anti-patterns

| Pattern | Why it fails |
| --- | --- |
| "The MENA market is $X billion" | not a market, not a decision |
| Statista screenshot with no definition | the reader cannot check the slice or the year |
| USD-only pricing | the buyer pays in EGP or SAR |
| Ignoring VAT | every price is 14-15 percent off for a business buyer |
| Treating Saudi as one market | Riyadh, Jeddah and the Eastern Province differ |
| Quoting a draft regulation as law | see the arabic-research skill |
| A competitor list with no prices | prices are the analysis |
| No "what would change my mind" line | the brief cannot be trusted or updated |

## 9. Checklist

- [ ] The decision question is stated in one line.
- [ ] Size has a method, a year, a currency, and `[S#]`/`[A#]` on every figure.
- [ ] Top-down and bottom-up are within 3x, or the gap is explained.
- [ ] FX conversion carries a rate and a date.
- [ ] Five or more dated price points with VAT treatment.
- [ ] Competitor table has 5-8 rows and a price column.
- [ ] Regulatory table names the body and the instrument.
- [ ] Assumptions are separated from facts.
- [ ] Sources list has issuer, title, date, URL, access date.
- [ ] `brief_lint.py` passes at 85 or above.

## References

- [`references/egypt.md`](references/egypt.md) - institutions, statistics,
  payment rails and the regulatory map for Egypt.
- [`references/gulf.md`](references/gulf.md) - Saudi Arabia and the UAE, plus
  the smaller Gulf markets.
- [`references/pricing.md`](references/pricing.md) - sizing arithmetic, FX and
  inflation handling, pricing collection method.
- [`references/brief-template.md`](references/brief-template.md) - the fill-in
  template.
