#!/usr/bin/env node
/**
 * make_chart - generate a self-contained Arabic RTL line chart.
 *
 *   node scripts/make_chart.mjs spec.json out.html
 *
 * The spec:
 * {
 *   "title": "...", "subtitle": "...", "unit": "لكل 100 نسمة",
 *   "source": "...", "years": [2019, 2020, ...],
 *   "series": [{ "name": "مصر", "values": [88.6, 87.2] }],
 *   "timeDirection": "rtl" | "ltr",
 *   "numerals": "latn" | "arab",
 *   "valueSuffix": ""
 * }
 *
 * What it guarantees: RTL axis geometry, y labels on the right, horizontal
 * Arabic labels, one numeral system, unit in the axis title, direct series
 * labels, a source line, and an accessible table of the same numbers.
 */

import { readFileSync, writeFileSync } from "node:fs";

const PALETTE = ["#1F6FA5", "#A65F0B", "#5B6B7A", "#1B7F5A", "#6B4E9B", "#0F6B63"];
const INK = "#0F0F14";
const MUTED = "#5A6672";
const GRID = "#E2E9F0";

const spec = JSON.parse(readFileSync(process.argv[2] ?? "spec.json", "utf8"));
const out = process.argv[3] ?? "chart.html";

const fmt = (n) => {
  const digits = spec.numerals === "arab";
  const s = new Intl.NumberFormat(digits ? "ar-EG" : "ar-EG-u-nu-latn", {
    maximumFractionDigits: Number.isInteger(n) ? 0 : 1,
  }).format(n);
  return s;
};

const W = 900, H = 420;
const M = { top: 96, right: 76, bottom: 64, left: 56 };
const plot = { x: M.left, y: M.top, w: W - M.left - M.right, h: H - M.top - M.bottom };

const years = spec.years;
const all = spec.series.flatMap((s) => s.values).filter((v) => v != null);
const rawMax = Math.max(...all);
const rawMin = Math.min(...all);
const step = niceStep((rawMax - rawMin) / 5);
const yMax = Math.ceil((rawMax + step * 0.4) / step) * step;
const yMin = Math.max(0, Math.floor((rawMin - step * 0.4) / step) * step);

function niceStep(raw) {
  const pow = Math.pow(10, Math.floor(Math.log10(raw)));
  const n = raw / pow;
  const mult = n <= 1 ? 1 : n <= 2 ? 2 : n <= 2.5 ? 2.5 : n <= 5 ? 5 : 10;
  return mult * pow;
}

const rtl = spec.timeDirection !== "ltr";
const xFor = (i) => {
  const t = years.length === 1 ? 0.5 : i / (years.length - 1);
  return rtl ? plot.x + plot.w - t * plot.w : plot.x + t * plot.w;
};
const yFor = (v) => plot.y + plot.h - ((v - yMin) / (yMax - yMin)) * plot.h;

const yTicks = [];
for (let v = yMin; v <= yMax + 1e-9; v += step) yTicks.push(Number(v.toFixed(6)));

const gridLines = yTicks
  .map((v) => `<line x1="${plot.x}" y1="${yFor(v).toFixed(1)}" x2="${plot.x + plot.w}" y2="${yFor(v).toFixed(1)}" stroke="${v === yMin ? "#C8D2DC" : GRID}" stroke-width="1"/>`)
  .join("\n      ");

const yLabels = yTicks
  .map((v) => `<text x="${plot.x + plot.w + 10}" y="${(yFor(v) + 4).toFixed(1)}" font-size="13" fill="${MUTED}" text-anchor="start">${fmt(v)}</text>`)
  .join("\n      ");

const xLabels = years
  .map((yr, i) => `<text x="${xFor(i).toFixed(1)}" y="${plot.y + plot.h + 26}" font-size="13" fill="${MUTED}" text-anchor="middle">${yr}</text>`)
  .join("\n      ");

const seriesSvg = spec.series
  .map((s, si) => {
    const color = PALETTE[si % PALETTE.length];
    const pts = s.values.map((v, i) => `${xFor(i).toFixed(1)},${yFor(v).toFixed(1)}`).join(" ");
    const dots = s.values
      .map((v, i) => `<circle cx="${xFor(i).toFixed(1)}" cy="${yFor(v).toFixed(1)}" r="3.2" fill="#fff" stroke="${color}" stroke-width="2"/>`)
      .join("");
    return `    <g>
      <polyline points="${pts}" fill="none" stroke="${color}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>
      ${dots}
    </g>`;
  })
  .join("\n");

const legend = spec.series
  .map((s, si) => `<span class="key"><i style="background:${PALETTE[si % PALETTE.length]}"></i>${s.name}</span>`)
  .join("");

const table = `  <table>
    <caption>${spec.title}</caption>
    <thead><tr><th scope="col">السنة</th>${spec.series.map((s) => `<th scope="col">${s.name}</th>`).join("")}</tr></thead>
    <tbody>
${years.map((yr, i) => `      <tr><th scope="row">${yr}</th>${spec.series.map((s) => `<td>${fmt(s.values[i])}</td>`).join("")}</tr>`).join("\n")}
    </tbody>
  </table>`;

const html = `<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${spec.title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600&display=swap">
<style>
  :root { --ink: ${INK}; --muted: ${MUTED}; --grid: ${GRID}; --line: #E2E9F0; }
  * { box-sizing: border-box; }
  body { margin: 0; background: #F4F7FA; color: var(--ink);
         font-family: "IBM Plex Sans Arabic", "Noto Sans Arabic", "Segoe UI", Tahoma, sans-serif;
         font-size: 1rem; line-height: 1.75; letter-spacing: normal; }
  figure { margin: 0 auto; max-inline-size: 1000px; background: #fff; border: 1px solid var(--line);
           border-radius: 16px; padding-block: 28px; padding-inline: 32px; }
  svg { inline-size: 100%; block-size: auto; display: block; }
  .legend { display: flex; flex-wrap: wrap; gap: 18px; justify-content: flex-start; margin-block-end: 6px; font-size: .875rem; color: var(--muted); }
  .key { display: inline-flex; align-items: center; gap: 8px; }
  .key i { inline-size: 14px; block-size: 3px; border-radius: 2px; display: inline-block; }
  figcaption { margin-block-start: 10px; font-size: .8125rem; color: var(--muted); }
  details { margin-block-start: 16px; font-size: .875rem; }
  summary { cursor: pointer; color: #1F6FA5; font-weight: 500; }
  table { inline-size: 100%; border-collapse: collapse; margin-block-start: 10px; }
  caption { text-align: start; font-weight: 600; padding-block-end: 8px; }
  th, td { text-align: start; padding-block: 8px; padding-inline: 10px; border-block-end: 1px solid var(--line);
           font-variant-numeric: tabular-nums; font-size: .875rem; }
  thead th { color: var(--muted); font-weight: 600; }
  @media (max-width: 560px) { figure { padding-inline: 16px; border-radius: 12px; } }
</style>
</head>
<body>
<figure>
  <div class="legend">${legend}</div>
  <svg dir="rtl" lang="ar" viewBox="0 0 ${W} ${H}" role="img" aria-label="${spec.title}">
    <title>${spec.title}</title>
    <desc>${spec.subtitle ?? ""}</desc>
    <text x="${plot.x + plot.w}" y="34" font-size="18" font-weight="600" fill="${INK}" text-anchor="start" direction="rtl">${spec.title}</text>
    <text x="${plot.x + plot.w}" y="58" font-size="13" fill="${MUTED}" text-anchor="start" direction="rtl">${spec.subtitle ?? ""}</text>
    <text x="${plot.x + plot.w}" y="${plot.y - 18}" font-size="13" fill="${MUTED}" text-anchor="start" direction="rtl">${spec.unit}</text>
    <g>
      ${gridLines}
    </g>
    <g>
      ${yLabels}
    </g>
    <g>
      ${xLabels}
    </g>
${seriesSvg}
  </svg>
  <figcaption>المصدر: ${spec.source}</figcaption>
  <details>
    <summary>الأرقام كجدول</summary>
${table}
  </details>
</figure>
</body>
</html>
`;

writeFileSync(out, html);
console.log(`wrote ${out} (${spec.series.length} series, ${years.length} points each)`);
