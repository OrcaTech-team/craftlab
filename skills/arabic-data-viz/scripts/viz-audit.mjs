#!/usr/bin/env node
/**
 * viz-audit - check an Arabic chart against the rules in SKILL.md.
 *
 *   node scripts/viz-audit.mjs examples/chart.html
 *   node scripts/viz-audit.mjs examples/chart.html --json
 *
 * Static checks only: it reads the markup and the inline CSS. It cannot judge
 * whether the chart answers the question, so still open the render.
 *
 * Exit codes: 0 clean, 1 findings.
 */

import { readFileSync } from "node:fs";

const file = process.argv[2];
const json = process.argv.includes("--json");
if (!file) {
  console.error("usage: node scripts/viz-audit.mjs <chart.html> [--json]");
  process.exit(2);
}

const raw = readFileSync(file, "utf8");
const findings = [];
const add = (rule, level, message, detail) => findings.push({ rule, level, message, detail });

const visible = raw
  .replace(/<style[\s\S]*?<\/style>/gi, " ")
  .replace(/<script[\s\S]*?<\/script>/gi, " ")
  .replace(/<!--[\s\S]*?-->/g, " ")
  .replace(/<[^>]+>/g, " ");
const ARABIC = /[\u0600-\u06FF]/;
const AR_DIGITS = /[\u0660-\u0669]/;
const LATIN_DIGITS = /[0-9]/;
const UNIT_TOKENS = /(لكل|نسمة|جنيه|ريال|درهم|دينار|%|٪|ألف|مليون|مليار|طن|كيلو|متر|ساعة|يوم|شهر|سنة)/;

// VIZ001: direction on the chart root
const svgTag = raw.match(/<svg\b[^>]*>/i)?.[0] ?? "";
const rootDir = /dir\s*=\s*["']rtl["']/i.test(svgTag) || /<html[^>]*dir\s*=\s*["']rtl["']/i.test(raw);
if (ARABIC.test(visible) && !rootDir) {
  add("VIZ001", "error", "chart has Arabic labels but no dir=\"rtl\" on <svg> or <html>", svgTag.slice(0, 90));
}

// VIZ002: rotated Arabic
for (const m of raw.matchAll(/<text\b[^>]*transform\s*=\s*["'][^"']*rotate[^>]*>([^<]*)</gi)) {
  if (ARABIC.test(m[1])) add("VIZ002", "error", "rotated Arabic label", m[1].trim().slice(0, 40));
}
for (const m of raw.matchAll(/writing-mode\s*:\s*vertical[^;]*/gi)) {
  add("VIZ002", "error", "vertical writing mode on a chart label", m[0]);
}

// VIZ003: two numeral systems in visible text
if (AR_DIGITS.test(visible) && LATIN_DIGITS.test(visible)) {
  const ar = (visible.match(/[\u0660-\u0669]+/g) ?? []).slice(0, 3).join(", ");
  const la = (visible.match(/[0-9]+/g) ?? []).slice(0, 3).join(", ");
  add("VIZ003", "warn", "Arabic-Indic and Western digits both appear in the chart text", `arabic-indic: ${ar} | western: ${la}`);
}

// VIZ004: unit present
if (!UNIT_TOKENS.test(visible)) {
  add("VIZ004", "warn", "no unit or currency token found in titles, labels or caption", null);
}

// VIZ005: label size floor
for (const m of raw.matchAll(/font-size\s*=\s*["']?(\d+(?:\.\d+)?)(?:px)?["']?/gi)) {
  if (parseFloat(m[1]) < 12) add("VIZ005", "warn", `SVG text at ${m[1]}px (floor is 12px)`, null);
}
for (const m of raw.matchAll(/font-size\s*:\s*(\d+(?:\.\d+)?)px/gi)) {
  if (parseFloat(m[1]) < 12) add("VIZ005", "warn", `CSS font-size ${m[1]}px (floor is 12px)`, null);
}

// VIZ006: text contrast against the page background
function lum(hex) {
  const h = hex.replace("#", "");
  const [r, g, b] = [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16) / 255);
  const f = (c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4);
  return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
}
function ratio(a, b) {
  const [hi, lo] = [lum(a), lum(b)].sort((x, y) => y - x);
  return (hi + 0.05) / (lo + 0.05);
}
const bg = raw.match(/body\s*\{[^}]*background(?:-color)?\s*:\s*(#[0-9a-f]{6})/i)?.[1] ?? "#FFFFFF";
for (const m of raw.matchAll(/<text\b[^>]*fill\s*=\s*["'](#[0-9a-fA-F]{6})["'][^>]*>/gi)) {
  const r = ratio(m[1], bg);
  if (r < 4.5) add("VIZ006", "warn", `text fill ${m[1]} is ${r.toFixed(2)}:1 on ${bg} (needs 4.5:1)`, null);
}

// VIZ007: source line
if (!/المصدر|Source\s*:/i.test(visible)) {
  add("VIZ007", "error", "no source line under the chart", null);
}

// VIZ008: accessible table fallback
if (!/<table\b/i.test(raw) && !/<details\b/i.test(raw)) {
  add("VIZ008", "warn", "no table or <details> fallback with the numbers", null);
}

const errors = findings.filter((f) => f.level === "error");
const warnings = findings.filter((f) => f.level === "warn");

if (json) {
  console.log(JSON.stringify({ file, errors: errors.length, warnings: warnings.length, findings }, null, 2));
} else {
  for (const f of findings) console.log(`${f.rule}  ${f.level}  ${f.message}${f.detail ? `\n    ${f.detail}` : ""}`);
  console.log(`\n${file}: ${errors.length} error(s), ${warnings.length} warning(s)`);
  if (!findings.length) console.log("clean");
}
process.exit(errors.length ? 1 : 0);
