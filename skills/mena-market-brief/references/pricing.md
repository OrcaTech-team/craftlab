# Sizing, converting and pricing: the arithmetic

## 1. Sizing, worked

Question: how big is the market for a clinic-management subscription in Egypt?

**Top-down anchor**

- Private clinics in Egypt: `[S1]` (a CAPMAS or ministry count, with year).
- Share that are small enough to buy software rather than build it: 70 percent
  `[A1]` (reasoning: the rest are hospital-affiliated).
- Annual software spend per clinic: 6,000 EGP `[A2]` (from five public price
  points, see section 3).

```
TAM = 45,000 clinics x 70% x 6,000 EGP = 189 مليون جنيه سنويًا
```

**Bottom-up check**

- Target: 3 cities, 12,000 clinics `[A3]`.
- Realistic reach in 24 months at current sales capacity: 1.5 percent.
- Revenue: `12,000 x 1.5% x 6,000 = 1.08 مليون جنيه سنويًا` (SOM).

If the top-down TAM and the bottom-up SOM imply a different average price, one
of the assumptions is wrong. Say which.

**Triangulation rule**: if two methods differ by more than 3x, do not average
them. Explain the gap and pick one.

## 2. Currency and inflation

- Convert with a dated rate and show both numbers:
  `189 مليون جنيه ≈ 3.86 مليون دولار بسعر 49.0 في 2026-12-20 [S4]`.
- Multi-year EGP series: state nominal or real, and if real, which deflator.
- A 20 percent EGP price increase during 20 percent inflation is not growth.
- Gulf currencies are pegged, so USD comparisons there are stable; do not carry
  that assumption into Egypt, Türkiye or Lebanon.

## 3. Collecting price points

For each vendor record: plan name, price, currency, period, VAT treatment, what
is included, URL, date seen.

| Vendor | Plan | Price | Period | VAT | Includes | Seen |
| --- | --- | --- | --- | --- | --- | --- |
| مثال | أساسي | 250 ج.م | شهري | شامل | 3 مستخدمين | 2026-12-28 |

Five points minimum, spread across local and regional vendors. If the market is
opaque and you can only find three, say so; do not invent a fourth.

Rules:

- Compare like with like: monthly to monthly, per-seat to per-seat, VAT
  treatment stated for both.
- An annual-only vendor's price divides by 12 for comparison, but note that the
  buyer pays the year up front, which is a different decision.
- Promotions expire. Record the list price and the promotional price separately.
- If a price is "contact sales", that is a data point about the segment, not a
  gap to fill with a guess.

## 4. Turning prices into a recommendation

- Place your price relative to the median of the five points, not the cheapest.
- State the anchor the buyer will use (`سعر الاشتراك مقارنة بأجر موظف استقبال`).
- For SMB markets, annual prepay with a discount beats monthly billing for cash
  flow, but monthly lowers the entry barrier; pick one and say why.
- Price in the local currency. USD pricing in Egypt transfers FX risk to the
  buyer and is a churn source when the pound moves.

## 5. What a defensible size claim looks like

> حجم السوق القابل للخدمة في القاهرة والإسكندرية حوالي 72 مليون جنيه سنويًا،
> محسوب من 12,000 عيادة خاصة [S1] × 70% قابلة للاشتراك [A1] × 8,500 جنيه
> متوسط الإنفاق السنوي من خمسة أسعار معلنة [S2][S3][S4][S5][S6]. الرقم
> بالأسعار الجارية لعام 2026، ولم يُحوَّل إلى الدولار.

Every component is either sourced or labeled, the year is stated, and a reader
can recompute it in ten seconds.
