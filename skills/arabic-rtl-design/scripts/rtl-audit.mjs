#!/usr/bin/env node
/**
 * rtl-audit - static checks for Arabic RTL interfaces.
 *
 * It reads source files, not pixels. It catches the mechanical mistakes that
 * are cheap to fix and easy to miss in review; it cannot judge typography or
 * layout, so pair it with a rendered screenshot at 1280 and 390 wide.
 *
 *   node scripts/rtl-audit.mjs src/
 *   node scripts/rtl-audit.mjs src/ --json
 *   node scripts/rtl-audit.mjs examples/after --fail-on-warn
 *
 * Exit codes: 0 clean, 1 findings (errors, or warnings with --fail-on-warn).
 */

import { readdirSync, readFileSync, statSync } from "node:fs";
import { join, relative, extname } from "node:path";

const EXTS = new Set([".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte"]);
const SKIP = new Set(["node_modules", ".git", "dist", "build", ".next", "coverage"]);
const ARABIC = /[\u0600-\u06FF]/;
const AR_DIGITS = /[\u0660-\u0669]/;
const LATIN_DIGITS = /[0-9]/;

const rules = {
  RTL001: { level: "error", msg: "<html> needs lang=\"ar\" dir=\"rtl\"" },
  RTL002: { level: "error", msg: "direction:rtl on body is not enough; put dir on <html>" },
  RTL003: { level: "error", msg: "physical margin/padding; use margin-inline-* / padding-inline-*" },
  RTL004: { level: "error", msg: "physical left/right offset; use inset-inline-*" },
  RTL005: { level: "error", msg: "text-align left/right; use start/end" },
  RTL006: { level: "error", msg: "physical border side; use border-inline-*" },
  RTL007: { level: "error", msg: "physical float; use inline-start/inline-end" },
  RTL008: { level: "error", msg: "letter-spacing on Arabic text breaks the joins; use normal" },
  RTL009: { level: "error", msg: "text-transform:uppercase does nothing for Arabic and breaks mixed strings" },
  RTL010: { level: "error", msg: "font-style:italic is synthesized for Arabic and looks broken" },
  RTL011: { level: "error", msg: "text-align:justify creates rivers in Arabic; use start" },
  RTL012: { level: "warn", msg: "font size below the Arabic minimum (16px body, 13px floor)" },
  RTL013: { level: "error", msg: "body line-height below 1.6 clips Arabic descenders" },
  RTL014: { level: "warn", msg: "scrollLeft/translateX arithmetic breaks in RTL; use scrollIntoView or a --flip variable" },
  RTL015: { level: "error", msg: "email/tel/url input without dir=\"ltr\"" },
  RTL016: { level: "error", msg: "scaleX(-1) on a logo, image or clock; only directional icons are mirrored" },
  RTL017: { level: "error", msg: "rotated Arabic text is unreadable; use horizontal labels" },
  RTL018: { level: "warn", msg: "direction-specific override; prefer logical properties" },
  RTL019: { level: "warn", msg: "Arabic-Indic and Western digits mixed in visible text" },
};

function walk(dir, out = []) {
  for (const name of readdirSync(dir)) {
    if (SKIP.has(name)) continue;
    const p = join(dir, name);
    const st = statSync(p);
    if (st.isDirectory()) walk(p, out);
    else if (EXTS.has(extname(p))) out.push(p);
  }
  return out;
}

function visibleText(src) {
  return src
    .replace(/<style[\s\S]*?<\/style>/gi, " ")
    .replace(/<script[\s\S]*?<\/script>/gi, " ")
    .replace(/<!--[\s\S]*?-->/g, " ")
    .replace(/<[^>]+>/g, " ");
}

function auditFile(path) {
  const raw = readFileSync(path, "utf8");
  const lines = raw.split("\n");
  const findings = [];
  const add = (rule, line, detail) =>
    findings.push({ rule, level: rules[rule].level, file: path, line, message: rules[rule].msg, detail });

  const isHtml = /\.html?$/.test(path);
  const hasArabic = ARABIC.test(visibleText(raw));

  // Document-level direction
  if (isHtml) {
    const htmlTag = raw.match(/<html\b[^>]*>/i)?.[0] ?? "";
    const hasDir = /dir\s*=\s*["']rtl["']/i.test(htmlTag);
    const hasLang = /lang\s*=\s*["']ar["']/i.test(htmlTag);
    if (!hasDir || !hasLang) {
      const line = lines.findIndex((l) => /<html\b/i.test(l)) + 1 || 1;
      add("RTL001", line, htmlTag || "<html> not found");
    }
    if (!hasDir && /direction\s*:\s*rtl/i.test(raw)) {
      const line = lines.findIndex((l) => /direction\s*:\s*rtl/i.test(l)) + 1 || 1;
      add("RTL002", line, "direction:rtl without dir=\"rtl\" on <html>");
    }
  }

  lines.forEach((line, i) => {
    const n = i + 1;
    const t = line.trim();
    if (!t || t.startsWith("//") || t.startsWith("*")) return;

    if (/(?:^|[;{\s])(margin|padding)-(left|right)\s*:/i.test(line)) add("RTL003", n, t);
    if (/(?:^|[;{\s])(left|right)\s*:\s*[^;]+;/i.test(line) && !/text-align/i.test(line)) add("RTL004", n, t);
    if (/text-align\s*:\s*(left|right)\b/i.test(line)) add("RTL005", n, t);
    if (/border-(left|right)\b/i.test(line)) add("RTL006", n, t);
    if (/float\s*:\s*(left|right)\b/i.test(line)) add("RTL007", n, t);
    const ls = line.match(/letter-spacing\s*:\s*([^;}]+)/i);
    if (hasArabic && ls && !/^\s*(normal|0|0px)\s*$/.test(ls[1])) add("RTL008", n, t);
    if (/text-transform\s*:\s*uppercase/i.test(line)) add("RTL009", n, t);
    if (/font-style\s*:\s*italic/i.test(line)) add("RTL010", n, t);
    if (/text-align\s*:\s*justify/i.test(line)) add("RTL011", n, t);
    if (/scrollLeft\s*(\+=|-=|=)/.test(line) || /translateX\(/.test(line)) add("RTL014", n, t);
    if (/(\[dir\s*=\s*["']rtl["']\])/.test(line) && /[{]\s*$/.test(t)) add("RTL018", n, t);
    if (/scaleX\(-1\)/i.test(line) && /(logo|brand|wordmark|photo|image|product|avatar|chart|clock|timer)/i.test(line)) add("RTL016", n, t);

    const fs = line.match(/font-size\s*:\s*([\d.]+)px/i);
    if (fs) {
      const px = parseFloat(fs[1]);
      if (px < 13) add("RTL012", n, `${px}px`);
      else if (px < 16 && /(^|[;{\s])(body|html|p)\b/.test(line)) add("RTL012", n, `${px}px body`);
    }
    const lh = line.match(/line-height\s*:\s*(?:([\d.]+)|([\d.]+)px)/i);
    if (lh && /(^|[;{\s])(body|html|p)\b/.test(line)) {
      const value = parseFloat(lh[1] ?? lh[2]);
      const ratio = lh[1] ? value : value / 16;
      if (ratio < 1.6) add("RTL013", n, `line-height ${lh[1] ?? lh[2]}`);
    }
  });

  // Whole-file checks
  for (const tag of raw.match(/<input\b[^>]*>/gi) ?? []) {
    const type = tag.match(/type\s*=\s*["']([^"']+)["']/i)?.[1]?.toLowerCase();
    if (!["email", "tel", "url"].includes(type)) continue;
    if (!/dir\s*=\s*["']ltr["']/i.test(tag)) {
      const line = raw.slice(0, raw.indexOf(tag)).split("\n").length;
      add("RTL015", line, tag.replace(/\s+/g, " ").slice(0, 80));
    }
  }
  for (const tag of raw.match(/<[^>]*scaleX\(-1\)[^>]*>/gi) ?? []) {
    if (/class\s*=\s*["'][^"']*(logo|brand|wordmark|photo|image|product|avatar|chart)[^"']*["']/i.test(tag)) {
      const line = raw.slice(0, raw.indexOf(tag)).split("\n").length;
      add("RTL016", line, tag.replace(/\s+/g, " ").slice(0, 80));
    }
  }
  for (const tag of raw.match(/<text\b[^>]*transform\s*=\s*["'][^"']*rotate[^>]*>/gi) ?? []) {
    const line = raw.slice(0, raw.indexOf(tag)).split("\n").length;
    add("RTL017", line, tag.replace(/\s+/g, " ").slice(0, 80));
  }
  if (hasArabic) {
    const text = visibleText(raw);
    if (AR_DIGITS.test(text) && LATIN_DIGITS.test(text)) add("RTL019", 1, "both digit systems in visible text");
  }

  return findings;
}

function main() {
  const args = process.argv.slice(2);
  const json = args.includes("--json");
  const failOnWarn = args.includes("--fail-on-warn");
  const targets = args.filter((a) => !a.startsWith("--"));
  if (targets.length === 0) targets.push(".");

  const files = targets.flatMap((t) => {
    try {
      return statSync(t).isDirectory() ? walk(t) : [t];
    } catch {
      console.error(`not found: ${t}`);
      process.exitCode = 1;
      return [];
    }
  });

  const findings = files.flatMap(auditFile);
  const errors = findings.filter((f) => f.level === "error");
  const warnings = findings.filter((f) => f.level === "warn");

  if (json) {
    console.log(JSON.stringify({ files: files.length, errors: errors.length, warnings: warnings.length, findings }, null, 2));
  } else {
    for (const f of findings) {
      console.log(`${relative(process.cwd(), f.file)}:${f.line}  ${f.rule}  ${f.level}  ${f.message}${f.detail ? `\n    ${f.detail}` : ""}`);
    }
    console.log(`\n${files.length} file(s) scanned: ${errors.length} error(s), ${warnings.length} warning(s)`);
    if (errors.length === 0 && warnings.length === 0) console.log("clean");
  }

  if (errors.length > 0 || (failOnWarn && warnings.length > 0)) process.exit(1);
}

main();
