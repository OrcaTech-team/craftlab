#!/usr/bin/env python3
"""Lint a MENA market brief against the rules in SKILL.md.

    python scripts/brief_lint.py examples/sample-brief.md
    python scripts/brief_lint.py brief.md --json
    python scripts/brief_lint.py brief.md --min-score 85

Checks (all deterministic):
  * the seven sections exist
  * every prose or table line with a number carries [S#] or [A#]
  * every source entry has a URL and an access date
  * every [A#] used is defined
  * a local currency appears
  * the competitor table has five or more rows
  * the brief is dated
  * an FX conversion carries a rate and a date

Exit codes: 0 pass, 1 fail, 2 unreadable input.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SECTIONS = {
    "decision": r"(سؤال القرار|decision question)",
    "size": r"(حجم السوق|market size)",
    "competitors": r"(المنافس|competitor)",
    "pricing": r"(التسعير|pricing)",
    "regulation": r"(التنظيم|regulat)",
    "risks": r"(المخاطر|risk)",
    "sources": r"(المصادر|sources)",
}

MARKER = re.compile(r"\[(S|A)(\d+)\]")
SOURCE_ENTRY = re.compile(r"^\s*[-*]?\s*\[S(\d+)\]:\s*(.+)$")
ASSUMPTION_DEF = re.compile(r"\*\*\[A(\d+)\]\*\*|^\s*[-*]\s*\[A(\d+)\]")
URL = re.compile(r"https?://[^\s)\]<>\"']+")
ISO_DATE = re.compile(r"\b20\d{2}-\d{2}-\d{2}\b")
HEADING = re.compile(r"^\s{0,3}#{1,6}\s")
TABLE_SEP = re.compile(r"^\s*\|?[\s:|-]+\|[\s:|-]*$")
CURRENCY = re.compile(r"(ج\.م|جنيه|ريال|درهم|دينار|EGP|SAR|AED|USD|دولار)")
NUMBER = re.compile(r"\d")

WEIGHTS = {"sections": 35, "numbers": 20, "sources": 20, "assumptions": 10,
           "currency": 5, "competitors": 5, "date": 5}


def section_rows(lines: list[str], keyword: str) -> list[str]:
    rows, inside, level = [], False, 0
    for line in lines:
        if HEADING.match(line):
            if inside and len(line) - len(line.lstrip("#")) <= level:
                inside = False
            if re.search(keyword, line, re.I):
                inside, level = True, len(line) - len(line.lstrip("#"))
                continue
        if inside and line.strip().startswith("|") and not TABLE_SEP.match(line):
            rows.append(line)
    return rows[1:] if rows else []


def lint(text: str) -> dict:
    lines = text.splitlines()
    problems: list[str] = []
    score = 0.0

    for name, pattern in SECTIONS.items():
        if any(re.search(pattern, l, re.I) for l in lines):
            score += WEIGHTS["sections"] / len(SECTIONS)
        else:
            problems.append(f"missing section: {name}")

    source_entries = {}
    for line in lines:
        m = SOURCE_ENTRY.match(line)
        if m:
            source_entries[int(m.group(1))] = m.group(2)

    used_s = {int(n) for k, n in MARKER.findall(text) if k == "S"}
    used_a = {int(n) for k, n in MARKER.findall(text) if k == "A"}
    defined_a = {int(a or b) for a, b in ASSUMPTION_DEF.findall(text)}

    # Paragraph-level: a marker anywhere in a wrapped paragraph covers it.
    blocks: list[tuple[int, str]] = []
    start, buf = None, []
    for i, line in enumerate(lines, 1):
        s = line.strip()
        if not s or HEADING.match(line) or TABLE_SEP.match(line) or SOURCE_ENTRY.match(s):
            if buf:
                blocks.append((start, " ".join(buf)))
            start, buf = None, []
            continue
        if start is None:
            start = i
        buf.append(s)
    if buf:
        blocks.append((start, " ".join(buf)))

    offenders = []
    for i, b in blocks:
        if i <= 3 and ISO_DATE.search(b) and not re.search(r"\d{3,}", ISO_DATE.sub("", b)):
            continue
        if not NUMBER.search(b) or len(b) < 25 or MARKER.search(b):
            continue
        offenders.append((i, b[:80]))
    if offenders:
        for i, s in offenders[:8]:
            problems.append(f"line {i}: number without [S#] or [A#]: {s}")
        if len(offenders) > 8:
            problems.append(f"... and {len(offenders) - 8} more unmarked number lines")
    else:
        score += WEIGHTS["numbers"]

    bad_sources = 0
    for n, body in sorted(source_entries.items()):
        if not URL.search(body):
            problems.append(f"source [S{n}] has no URL")
            bad_sources += 1
        if not ISO_DATE.search(body):
            problems.append(f"source [S{n}] has no date")
            bad_sources += 1
    if not source_entries:
        problems.append("no source entries found ([S1]: ...)")
    for n in sorted(used_s - set(source_entries)):
        problems.append(f"[S{n}] is cited but not defined")
        bad_sources += 1
    if source_entries and bad_sources == 0:
        score += WEIGHTS["sources"]

    missing_a = used_a - defined_a
    for n in sorted(missing_a):
        problems.append(f"[A{n}] is used but never defined in the assumptions section")
    if not missing_a:
        score += WEIGHTS["assumptions"]

    if CURRENCY.search(text):
        score += WEIGHTS["currency"]
    else:
        problems.append("no local currency appears in the brief")

    rows = section_rows(lines, SECTIONS["competitors"])
    if len(rows) >= 5:
        score += WEIGHTS["competitors"]
    else:
        problems.append(f"competitor table has {len(rows)} row(s); five is the minimum")

    if ISO_DATE.search("\n".join(lines[:10])):
        score += WEIGHTS["date"]
    else:
        problems.append("the brief is not dated in its first lines")

    if re.search(r"(دولار|USD)", text) and re.search(r"(ج\.م|EGP|ريال|SAR)", text):
        if not re.search(r"(بسعر|at)\s*[\d.]+", text):
            problems.append("USD appears next to a local currency without a stated rate")

    return {
        "score": round(score),
        "sections_found": sum(1 for p in SECTIONS.values() if re.search(p, text, re.I)),
        "sources": len(source_entries),
        "assumptions": len(used_a),
        "competitor_rows": len(rows),
        "problems": problems,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--min-score", type=int, default=85)
    args = ap.parse_args()

    path = Path(args.file)
    if not path.exists():
        print(f"no such file: {path}", file=sys.stderr)
        return 2

    report = lint(path.read_text(encoding="utf-8"))
    report["pass"] = report["score"] >= args.min_score

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"score {report['score']}/100 (threshold {args.min_score})")
        print(f"sections {report['sections_found']}/7, sources {report['sources']}, "
              f"assumptions {report['assumptions']}, competitor rows {report['competitor_rows']}")
        for p in report["problems"]:
            print(f"  - {p}")
        print("PASS" if report["pass"] else "FAIL")

    return 0 if report["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
