#!/usr/bin/env python3
"""Grade an Arabic research report against the citation rules in SKILL.md.

    python scripts/cite_check.py report.md
    python scripts/cite_check.py report.md --json
    python scripts/cite_check.py report.md --check-urls
    python scripts/cite_check.py report.md --min-score 85

What it measures (all deterministic):
  * every prose line that states a number carries a [S#] marker
  * every source entry has a URL, an access date and an Arabic title
  * every marker used in the text resolves to an entry
  * optional: every URL answers 200/403/429

Exit codes: 0 pass, 1 fail, 2 unreadable input.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

MARKER = re.compile(r"\[S(\d+)\]")
ENTRY = re.compile(r"^\s*(?:[-*]\s*)?\[S(\d+)\]:\s*(.+)$")
URL = re.compile(r"https?://[^\s)\]<>\"']+")
ACCESS_DATE = re.compile(r"(اطُّلع عليه|اطلع عليه|accessed)\s*[:：]?\s*(\d{4}-\d{2}-\d{2})", re.I)
ISO_DATE = re.compile(r"\b(20\d{2}-\d{2}-\d{2})\b")
ARABIC = re.compile(r"[\u0600-\u06FF]")
HEADING = re.compile(r"^\s{0,3}#{1,6}\s")
SKIP_LINE = re.compile(r"^\s*(\||-{3,}|>|\*\s*$|```)")


def strip_code(text: str) -> str:
    return re.sub(r"```[\s\S]*?```", "", text)


def analyse(text: str) -> dict:
    text = strip_code(text)
    entries: dict[int, str] = {}
    body_lines: list[tuple[int, str]] = []

    for i, line in enumerate(text.splitlines(), 1):
        m = ENTRY.match(line.strip())
        if m:
            entries[int(m.group(1))] = m.group(2)
            continue
        if HEADING.match(line) or SKIP_LINE.match(line):
            continue
        body_lines.append((i, line))

    used = {int(n) for n in MARKER.findall(text)}
    problems: list[str] = []

    # Work in blocks (paragraphs) so a marker at the end of a wrapped paragraph
    # counts for the whole paragraph, which is how people write.
    blocks: list[tuple[int, str]] = []
    current_start, current = None, []
    for i, line in body_lines:
        if not line.strip():
            if current:
                blocks.append((current_start, " ".join(current)))
            current_start, current = None, []
        else:
            if current_start is None:
                current_start = i
            current.append(line.strip())
    if current:
        blocks.append((current_start, " ".join(current)))

    numeric_blocks = [(i, b) for i, b in blocks if re.search(r"\d", b) and len(b) > 25]
    uncited = [(i, b) for i, b in numeric_blocks if not MARKER.search(b)]
    for i, b in uncited:
        problems.append(f"block at line {i}: number without a source marker: {b[:90]}")

    for n in sorted(used - set(entries)):
        problems.append(f"marker [S{n}] is used but has no source entry")
    for n in sorted(set(entries) - used):
        problems.append(f"source [S{n}] is defined but never cited")

    source_issues = {"missing_url": [], "missing_date": [], "missing_arabic": []}
    for n, body in sorted(entries.items()):
        if not URL.search(body):
            source_issues["missing_url"].append(n)
            problems.append(f"source [S{n}] has no URL")
        if not (ACCESS_DATE.search(body) or ISO_DATE.search(body)):
            source_issues["missing_date"].append(n)
            problems.append(f"source [S{n}] has no access date (YYYY-MM-DD)")
        if not ARABIC.search(body):
            source_issues["missing_arabic"].append(n)
            problems.append(f"source [S{n}] has no Arabic title")

    cited_ratio = 1.0 if not numeric_blocks else (len(numeric_blocks) - len(uncited)) / len(numeric_blocks)
    completeness = 1.0
    if entries:
        bad = len(source_issues["missing_url"]) + len(source_issues["missing_date"]) + len(source_issues["missing_arabic"])
        completeness = max(0.0, 1 - bad / (3 * len(entries)))
    score = round(100 * (0.6 * cited_ratio + 0.4 * completeness)) if entries else 0

    return {
        "score": score,
        "numeric_blocks": len(numeric_blocks),
        "uncited_numeric_blocks": len(uncited),
        "sources": len(entries),
        "markers_used": len(used),
        "source_issues": source_issues,
        "problems": problems,
        "urls": sorted({u for body in entries.values() for u in URL.findall(body)}),
    }


def check_urls(urls: list[str]) -> dict[str, str]:
    result = {}
    for url in urls:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "craftlab-cite-check"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                result[url] = str(resp.status)
        except urllib.error.HTTPError as exc:
            result[url] = str(exc.code)
        except Exception as exc:  # noqa: BLE001
            result[url] = type(exc).__name__
    return result


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file", help="markdown report to check")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--check-urls", action="store_true")
    ap.add_argument("--min-score", type=int, default=80)
    args = ap.parse_args()

    path = Path(args.file)
    if not path.exists():
        print(f"no such file: {path}", file=sys.stderr)
        return 2

    report = analyse(path.read_text(encoding="utf-8"))
    if args.check_urls:
        report["url_status"] = check_urls(report["urls"])
        dead = {u: s for u, s in report["url_status"].items() if s not in ("200", "403", "429")}
        if dead:
            report["problems"].append(f"{len(dead)} source URL(s) did not answer 200/403/429")
    report["pass"] = report["score"] >= args.min_score and report["sources"] > 0

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"score {report['score']}/100  (threshold {args.min_score})")
        print(f"numeric blocks {report['numeric_blocks']}, uncited {report['uncited_numeric_blocks']}, sources {report['sources']}")
        for p in report["problems"]:
            print(f"  - {p}")
        if args.check_urls:
            for url, status in report["url_status"].items():
                print(f"  {status} {url}")
        print("PASS" if report["pass"] else "FAIL")

    return 0 if report["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
