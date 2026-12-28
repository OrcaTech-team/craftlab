<p align="center">
  <img src="docs/banner.png" alt="craftlab من OrcaTech">
</p>

<p align="center">مهارات للوكلاء في العمل العربي · تصميم RTL صحيح · بحث عربي موثّق · رسوم بيانية عربية · موجزات سوق للشرق الأوسط · MIT</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-1F6FA5" alt="رخصة MIT"></a>
  <a href="https://github.com/OrcaTech-team/craftlab/actions/workflows/ci.yml"><img src="https://github.com/OrcaTech-team/craftlab/actions/workflows/ci.yml/badge.svg" alt="حالة الاختبارات"></a>
  <img src="https://img.shields.io/badge/skills-4-2EA3D0" alt="4 مهارات">
  <img src="https://img.shields.io/badge/arabic-RTL-4FB3E8" alt="عربي RTL">
  <a href="https://github.com/OrcaTech-team/craftlab/stargazers"><img src="https://img.shields.io/github/stars/OrcaTech-team/craftlab?style=social" alt="نجوم المستودع"></a>
</p>

<p align="center">
  <a href="#why">لماذا</a> · <a href="#skills">المهارات</a> · <a href="#install">التثبيت</a> · <a href="#evidence">الأدلة</a> · <a href="README.md">English</a> · <a href="https://orcatech.online">OrcaTech</a>
</p>

<p align="center"><strong>مطوّر بواسطة فريق OrcaTech</strong> · <a href="https://orcatech.online">orcatech.online</a></p>

# craftlab

أربع مهارات للوكلاء الذين يعملون بالعربية: بناء واجهات تُقرأ كعربية لا كإنجليزية
معكوسة، والبحث في المصدر العربي الأول بدل ملخصات إنجليزية عنه، ورسم البيانات
العربية بحيث يكون اتجاه المحاور والأرقام صحيحًا، وكتابة موجز سوق يقدر مؤسس
على اتخاذ قرار به.

<a id="why"></a>

## لماذا هذه الأربع

العمل العربي يفشل بطرق محددة ومتكررة، والإرشاد العام لا يلتقطها:

- تُبنى صفحة RTL بوضع `direction: rtl` على `body`. فتبقى الهوامش فيزيائية،
  ويبقى تباعد الحروف، وينقلب حقل الهاتف على نفسه، ويُعكس الشعار.
- يستشهد جواب بحثي بمقال إنجليزي عن قانون بدل الجريدة الرسمية، فيخطئ في الموعد
  وفي حالة النفاذ معًا.
- يرسم مخططه بلفظ التسميات العربية 45 درجة، ويخلط `١٢٣` مع `123`، ويضع الوحدة
  في تلميح لا يراه أحد.
- يكتب موجز سوق «180 مليون دولار، نمو 14% سنويًا» بلا طريقة ولا سنة ولا مصدر.

كل مهارة هنا تحمل الإصلاح المحدد مع أرقامه: أحجام الخطوط، وارتفاعات السطر،
ونسب التباين، وهندسة المحاور، وصيغة الاستشهاد، وحساب حجم السوق.

<a id="skills"></a>

## المهارات

| المهارة | ما تقدمه للوكيل | الدليل |
| --- | --- | --- |
| [`arabic-rtl-design`](skills/arabic-rtl-design) | الاتجاه والخصائص المنطقية، والخطوط العربية العشرة المجانية الجديرة، وbidi مع الأرقام واللاتيني، والنماذج والجداول والأيقونات والحركة، وقائمة مراجعة من 40 بندًا وأداة فحص | 27 خطأ قبل → 0 بعد، مع صور قبل/بعد |
| [`arabic-research`](skills/arabic-research) | صياغة الاستعلام بالعربي والإنجليزي، وخريطة مصادر مُتحقَّق منها لمصر والسعودية والإمارات والخليج، والتحقق من الوثيقة، والترجمة الأمينة، والاستشهاد، وأداة تقييم الاستشهادات | 0/100 قبل → 100/100 بعد |
| [`arabic-data-viz`](skills/arabic-data-viz) | أنظمة الأرقام والفواصل، وهندسة محاور RTL، وتسميات لا تُلف، ولوحات ألوان بنسب تباين محسوبة، ومولّد رسوم ومدقّق | 5 أخطاء قبل → 0 بعد |
| [`mena-market-brief`](skills/mena-market-brief) | تقدير حجم السوق بطريقة معلنة، وتحويل عملة بتاريخ، ومعالجة الضريبة، وجمع الأسعار بالجنيه والريال، وجداول المنافسين والتنظيم، وقالب ومدقّق | 35/100 قبل → 100/100 بعد |

كل مهارة عبارة عن `SKILL.md` فيه `name` و`description`، ومجلد `references/`
بالتفاصيل، ومجلد `scripts/` حين تستحق أداة فحص أو مولّد أن توجد.

### ما تقوله الأرقام وما لا تقوله

كل زوج هو بناء واحد لنفس الموجز بدون المهارة وبناء واحد باتباعها، ويقيّمه المُدقّق
المرفق بالمهارة نفسها والذي كتبه المؤلف نفسه. فالأرقام تقول إن الإرشاد يغيّر مخرجًا
قابلًا للقياس - ملف الأساس فيه فعلًا ٢٧ ملاحظة - ولا تقول إن نموذجًا يستخدم المهارة
يتفوّق على النموذج نفسه بدونها. القياس مرة واحدة لكل حالة، بلا محكّم أعمى وبلا نموذج
ثانٍ. الجولة المسجّلة كاملة في [README.md](README.md#one-recorded-run).

<a id="install"></a>

## التثبيت

أمر واحد، لأي وكيل يقرأ مهارات `SKILL.md`:

```bash
# مهارة واحدة
npx skills add OrcaTech-team/craftlab --skill arabic-rtl-design --yes

# استعراض ما في المستودع
npx skills add OrcaTech-team/craftlab --list
```
‏`--yes` تتخطى سؤال التأكيد؛ شيلها لو عايز يتسألك.

أو استنسخ واربط:

```bash
git clone https://github.com/OrcaTech-team/craftlab.git ~/src/craftlab
ln -s ~/src/craftlab/skills/arabic-rtl-design ~/.claude/skills/arabic-rtl-design
```

<a id="evidence"></a>

## الأدلة

كل مهارة تأتي مع أداة تقييم حتمية وتجربة في [`evals/`](evals/README.md): مهمة
واحدة، وناتج بلا المهارة، وناتج بالمهارة، والـJSON الخام. والأرقام قابلة
لإعادة الإنتاج بأمر واحد:

```bash
python scripts/run_eval_checks.py
```

الطريقة وحدودها مكتوبة في [`evals/README.md`](evals/README.md): عينة واحدة لكل
حالة، ومقيّم واحد، وبلا مراجعة عمياء، وأدوات تقيس الميكانيكا لا الذوق. ولا يوجد
رقم واحد في هذا المستودع مُقدَّر أو مُقرَّب لتحسين الشكل.

### قبل وبعد

| قبل | بعد |
| --- | --- |
| ![قبل](assets/screenshots/rtl-before-desktop.png) | ![بعد](assets/screenshots/rtl-after-desktop.png) |

شعار وساعة معكوسان، وتسميات متباعدة الحروف، ونص بحجم 13 بكسل، ونظامان للأرقام،
وتسميات مخطط ملفوفة، وأرقام على الحافة الخطأ. الصفحة المعاد بناؤها تصلح كل بند
وتنجح في `rtl-audit.mjs` بلا أي ملاحظة.

### مخطط عربي

![مخطط عربي](assets/screenshots/dataviz-example.png)

اشتراكات الهاتف المحمول لكل 100 نسمة في مصر والسعودية والإمارات، 2019-2024.
المصدر: World Bank Open Data، المؤشر `IT.CEL.SETS.P2` (بيانات ITU)، بتاريخ
2026-12-28. الزمن من اليمين إلى اليسار، والوحدة في عنوان المحور، ونظام أرقام
واحد، والأرقام نفسها متاحة كجدول.

## البنية

```
craftlab/
├── skills/            أربع مهارات، كل واحدة SKILL.md + references/ + scripts/
├── evals/             مهمة وناتجان وأداة تقييم لكل مهارة
├── scripts/           validate.py و run_eval_checks.py
├── assets/screenshots/ الأدلة المرئية
└── docs/              مصدر البانر وصورته
```

## بوابة الجودة

تعمل الاختبارات مع كل دفعة: التحقق من الـfrontmatter والروابط الداخلية
والمراجع، وفحص صياغة كل ملفات `.py` و`.mjs`، وإعادة تشغيل أدوات التقييم
الأربع والتأكد من أن كل رقم منشور ما زال قابلًا لإعادة الإنتاج.

## الرخصة

MIT. انظر [LICENSE](LICENSE).

<p align="center"><strong>مطوّر بواسطة فريق OrcaTech</strong> · <a href="https://orcatech.online">orcatech.online</a></p>
