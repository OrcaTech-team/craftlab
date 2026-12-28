# Icons and motion in RTL

## 1. Mirror the direction, never the object

| Icon | Mirror in RTL | Reason |
| --- | --- | --- |
| `arrow-left`, `arrow-right` | yes | they point along the reading direction |
| `chevron-left`, `chevron-right` | yes | same |
| `arrow-back` / `arrow-forward` | yes | navigation follows reading order |
| `undo`, `redo`, `reply`, `forward-mail` | yes | they encode direction in time |
| `indent`, `outdent`, `list` | yes | text direction |
| `send` (paper plane) | yes | motion follows reading direction |
| `logout`, `login` | yes | entry and exit follow reading direction |
| `progress`, stepper, slider | yes (direction only) | fills from the start edge |
| clock, watch, timer | no | a clock face is not a direction |
| media `play`, `pause`, `skip` | no | media controls are universal |
| `check`, `plus`, `minus`, `close` | no | not directional |
| search (magnifier) | no | the handle is a detail, not a direction |
| logos, wordmarks | no | brand assets are never flipped |
| maps, photos, product images | no | mirroring breaks reality |

```css
[dir="rtl"] .icon--directional { transform: scaleX(-1); }
```

Flip the `<svg>` or `<img>` element itself, not its container: flipping a button
that contains text mirrors the text too.

## 2. Motion

- Entrances come from the start edge. A drawer slides in from the right in RTL,
  from the left in LTR.
- Never hard-code a direction into shared animation code:

```css
:root { --flip: 1; }
[dir="rtl"] { --flip: -1; }
.slide-in { transform: translateX(calc(var(--flip) * 24px)); opacity: 0; }
.slide-in.is-open { transform: translateX(0); opacity: 1; }
```

- Progress bars: use `transform-origin: inline-start` or draw the fill with
  logical edges, so it grows from the right in RTL without extra rules.
- Page transitions: forward navigation moves content toward the start edge,
  back navigation toward the end edge, matching the browser's own gesture.
- Keep durations 140-240ms with `cubic-bezier(0.22, 1, 0.36, 1)`; animate
  `transform` and `opacity` only.
- Wrap all of it in `@media (prefers-reduced-motion: reduce) { ... }`.

## 3. Carousel index math

```js
// visual index 0 is the rightmost slide in RTL
const order = getComputedStyle(track).direction === "rtl" ? -1 : 1;
track.scrollTo({ left: order * index * slideWidth, behavior: "smooth" });
```

Prefer `scrollIntoView({ inline: "start" })` on the target slide; it removes the
arithmetic and the off-by-one bugs that come with it.

## 4. Skeleton loaders and shimmer

Shimmer sweeps along the reading direction. A shimmer that moves left-to-right
on an Arabic page looks like a bug to anyone who reads right-to-left. Use
`animation-direction: var(--flip-direction, normal)` or keyframes written with
logical edges.

## 5. Screenshot review

Two captures catch most of this: 1280x800 desktop and 390x844 mobile, with the
page scrolled to the top and to the form. Look for a mirrored logo, a chevron
pointing the wrong way, a progress bar filling from the wrong side, and text
that touches the edge because a physical `padding-left` was used.
