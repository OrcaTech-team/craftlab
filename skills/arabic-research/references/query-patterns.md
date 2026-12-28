# Query patterns that find Arabic primary sources

Each pattern is a template plus a real example. Replace the bracketed parts.

## Finding the instrument

1. `"[اسم القانون]" "رقم" "لسنة" site:manshurat.org`
   → `"حماية البيانات الشخصية" "رقم 151" "لسنة 2020" site:manshurat.org`
2. `"قانون رقم [N] لسنة [YYYY]" "الجريدة الرسمية"`
3. `"[اسم اللائحة]" "اللائحة التنفيذية" filetype:pdf`
4. `"[اسم القانون]" "تعديل" "قانون رقم"` - finds amendments before you quote.
5. `"[اسم القانون]" "المادة [N]"` - lands on the article text.
6. `site:uqn.gov.sa "[اسم النظام]"` - Saudi gazette.
7. `site:laws.boe.gov.sa "[اسم النظام]"` - consolidated Saudi legislation.
8. `site:almeezan.qa "[اسم القانون]"` - Qatar.
9. `site:qanoon.om "[اسم القانون]"` - Oman.
10. `site:uaelegislation.gov.ae "[اسم القانون]"` - UAE federal.

## Finding the authority's own position

11. `site:[authority-domain] "[الموضوع]"`
    → `site:zatca.gov.sa "الفواتير الإلكترونية"`
12. `site:[authority-domain] "تعميم" "[الموضوع]"` - circulars carry the detail.
13. `site:[authority-domain] "دليل" "[الموضوع]" filetype:pdf` - guides.
14. `"[اسم الجهة]" "بيان" "[التاريخ]"` - press releases around a decision.
15. `"[اسم الجهة]" "قرار رقم" "[السنة]"` - board or ministerial decisions.

## Numbers and statistics

16. `site:[statistics-domain] "[المؤشر]" "[السنة]"`
    → `site:capmas.gov.sa "الرقم القياسي" "ديسمبر 2026"`
17. `"[اسم النشرة]" "الربع [الأول/الثاني]" filetype:pdf`
18. `"[المؤشر]" "مليار جنيه" OR "مليار ريال" "[السنة]"`
19. `site:worldbank.org "[indicator]" "[country]"` for a comparable series.
20. `"[سعر الصرف]" "البنك المركزي" "[الشهر] [السنة]"` for a dated FX rate.

## Companies and competition

21. `site:[exchange-domain] "[اسم الشركة]"`
    → `site:saudiexchange.sa "[اسم الشركة]"`
22. `"[اسم الشركة]" "قوائم مالية" filetype:pdf`
23. `"[اسم الشركة]" "تأسست" OR "تطلق" OR "جولة تمويل"`
24. `site:magnitt.com OR site:wamda.com "[sector]" "[country]"`
25. `"[القطاع]" "عدد الشركات" "[السنة]" site:[authority-domain]`

## Language and spelling variants to run in parallel

| Try | Also try |
| --- | --- |
| إلكتروني | الكتروني, ألكتروني |
| هيئة | هيئه |
| ضريبة القيمة المضافة | VAT, value added tax |
| الجريدة الرسمية | الوقائع المصرية (Egypt only) |
| نظام (Saudi) | قانون (Egypt, UAE) |
| وزارة التجارة | Ministry of Commerce, MC |
| ٢٠٢٦ | 2026 |

## Reading the result page

- A PDF from a `gov` domain with an issue number in the URL is usually the real
  document. A news page that quotes it is a lead.
- If the top results are all law-firm blogs, add `site:` with the authority and
  search again; the primary text exists, it is just ranked lower.
- If the Arabic query returns nothing, the instrument may be known by its
  number only: search `"رقم [N] لسنة [YYYY]"` alone.
- If the English query returns only a summary, search the Arabic title you found
  in that summary; English summaries usually name the Arabic instrument.
