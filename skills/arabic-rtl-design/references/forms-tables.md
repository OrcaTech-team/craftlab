# Forms, validation and tables in RTL

## 1. Form scaffold that behaves

```html
<form dir="rtl" lang="ar" novalidate>
  <div class="field">
    <label for="name">الاسم بالكامل <span class="req" aria-hidden="true">*</span></label>
    <input id="name" name="name" type="text" dir="auto" autocomplete="name"
           aria-describedby="name-err" aria-invalid="true" value="منى عبد الرحمن">
    <p class="error" id="name-err" role="alert">اكتب الاسم كما هو في الهوية.</p>
  </div>

  <div class="field">
    <label for="phone">رقم الموبايل</label>
    <input id="phone" name="phone" type="tel" dir="ltr" inputmode="numeric"
           autocomplete="tel" placeholder="+20 100 123 4567" class="ltr-field">
  </div>

  <div class="field">
    <label for="email">البريد الإلكتروني</label>
    <input id="email" name="email" type="email" dir="ltr" autocomplete="email"
           placeholder="name@company.com" class="ltr-field">
  </div>

  <div class="actions">
    <button type="submit" class="primary">احفظ البيانات</button>
    <button type="button" class="ghost">إلغاء</button>
  </div>
</form>
```

```css
.field { display: grid; gap: .375rem; margin-block-end: 1.25rem; }
.field label { font-size: .9375rem; font-weight: 500; color: var(--ink); }
.req { color: var(--danger); margin-inline-start: .25rem; }
.error { font-size: .875rem; color: var(--danger); margin: 0; }
.ltr-field { direction: ltr; text-align: end; }   /* value keeps LTR order, sits on the start edge */
.actions { display: flex; gap: .75rem; justify-content: flex-start; }
```

Notes that are not obvious until they break:

- `dir="auto"` on free text: a user pasting a Latin address does not get a
  right-aligned mess, and an Arabic address is still right aligned.
- `.ltr-field { text-align: end }`: in an RTL form `end` resolves to the left
  inside an LTR element, so the digits sit where the label starts. Test the caret
  once per browser; if it jumps, drop to `dir="auto"` on that field.
- The submit button goes first in DOM order, so it appears on the right in RTL.
  Do not reorder with CSS.
- Keep the label text and the placeholder in Arabic. A Latin placeholder under an
  Arabic label is the clearest signal the screen was translated, not written.

## 2. Validation messages

- One message per field, under the field, `role="alert"`, `aria-describedby`
  wired to the input, `aria-invalid="true"` on the input.
- Message text says what to do: `اكتب رقم موبايل مصري من 11 رقمًا يبدأ بـ 01`
  beats `رقم غير صحيح`.
- A summary at the top of the form for long forms: list of links to each invalid
  field, focus moves to the summary on submit, each link moves focus to its field.
- Never rely on the red border alone; add the message and an icon on the start
  side.

## 3. Numeric and phone input, concretely

```js
const AR_DIGITS = /[٠-٩]/g;
const toLatin = (s) => s.replace(AR_DIGITS, (d) => String(d.charCodeAt(0) - 0x0660));

const normalisePhone = (raw) => {
  const digits = toLatin(raw).replace(/[^\d+]/g, "");
  if (digits.startsWith("0020")) return "+20" + digits.slice(4);
  if (digits.startsWith("20")) return "+" + digits;
  if (digits.startsWith("0")) return "+20" + digits.slice(1);
  return digits;
};
```

Rules: accept Arabic-Indic and Western digits, strip spaces and dashes, store
E.164, display grouped (`+20 100 123 4567`) inside `<bdi dir="ltr">`.

## 4. Tables

```html
<table dir="rtl">
  <caption>آخر 3 طلبات</caption>
  <thead>
    <tr><th scope="col">العميل</th><th scope="col" class="num">المبلغ</th>
        <th scope="col">التاريخ</th><th scope="col" class="actions-col">إجراءات</th></tr>
  </thead>
  <tbody>
    <tr><th scope="row">منى عبد الرحمن</th>
        <td class="num"><bdi>1,250</bdi> ج.م</td>
        <td>28 ديسمبر 2026</td>
        <td class="actions-col"><a href="#">عرض</a></td></tr>
  </tbody>
</table>
```

```css
table { inline-size: 100%; border-collapse: collapse; }
th, td { padding-block: .625rem; padding-inline: .75rem; text-align: start; }
.num { text-align: end; font-variant-numeric: tabular-nums; }
.actions-col { text-align: end; }
```

- First column rightmost, actions column leftmost, without touching DOM order.
- Numbers aligned on the end edge so the decimal separators line up.
- `<bdi>` inside a numeric cell stops `-` and `ج.م` from reordering around the
  digits.
- Sticky columns: `position: sticky; inset-inline-start: 0;` plus a
  `background` so rows do not show through.
- Zebra striping and hover states are direction-agnostic; nothing to flip.

## 5. Scroll containers and carousels

```js
// Wrong: breaks in RTL, sign differs per engine
container.scrollLeft += 200;

// Right: let the engine resolve the inline direction
container.scrollBy({ left: 200 * dirSign(container), behavior: "smooth" });
function dirSign(el) {
  return getComputedStyle(el).direction === "rtl" ? -1 : 1;
}
```

Even better: give the track `scroll-snap-type: x mandatory` and call
`child.scrollIntoView({ inline: "start", behavior: "smooth" })`. The engine
handles RTL scroll direction, and keyboard navigation keeps working.

Pagination arrows: in RTL "next" is the left chevron and "previous" the right.
Set `aria-label` in Arabic (`التالي`, `السابق`) so the direction is explicit for
screen readers and for whoever tests it.

## 6. Accessibility quick pass

- `lang="ar"` on the document, and on any Latin-only island (`lang="en"`) so a
  screen reader switches voice instead of spelling the Latin out in Arabic.
- Icon-only buttons need an Arabic `aria-label`.
- Focus ring must be visible on dark Arabic marketing pages; a 2px outline with
  `outline-offset: 2px` in a color that hits 3:1 against the surface.
- Test with the keyboard: Tab through the form and confirm focus order follows
  the visual order right to left.
