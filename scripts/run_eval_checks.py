#!/usr/bin/env python3
"""Re-run every evaluation grader and compare with the committed results.

    python scripts/run_eval_checks.py           # verify
    python scripts/run_eval_checks.py --update  # rewrite evals/*/results.json

CI runs the verify mode, so a grader change or a drifted artifact fails the
build instead of quietly changing a published number.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVALS = ROOT / "evals"

CASES = [
    {
        "skill": "arabic-rtl-design",
        "cmd": ["node", "skills/arabic-rtl-design/scripts/rtl-audit.mjs"],
        "conditions": {
            "baseline": "skills/arabic-rtl-design/examples/before",
            "with-skill": "skills/arabic-rtl-design/examples/after",
        },
        "keep": ["errors", "warnings"],
    },
    {
        "skill": "arabic-data-viz",
        "cmd": ["node", "skills/arabic-data-viz/scripts/viz-audit.mjs"],
        "conditions": {
            "baseline": "evals/arabic-data-viz/baseline/index.html",
            "with-skill": "skills/arabic-data-viz/examples/chart.html",
        },
        "keep": ["errors", "warnings"],
    },
    {
        "skill": "arabic-research",
        "cmd": ["python3", "skills/arabic-research/scripts/cite_check.py"],
        "conditions": {
            "baseline": "evals/arabic-research/baseline/report.md",
            "with-skill": "evals/arabic-research/with-skill/report.md",
        },
        "keep": ["score", "sources", "numeric_blocks", "uncited_numeric_blocks"],
    },
    {
        "skill": "mena-market-brief",
        "cmd": ["python3", "skills/mena-market-brief/scripts/brief_lint.py"],
        "conditions": {
            "baseline": "evals/mena-market-brief/baseline/brief.md",
            "with-skill": "skills/mena-market-brief/examples/sample-brief.md",
        },
        "keep": ["score", "sources", "assumptions", "competitor_rows"],
    },
]


def run(cmd: list[str], target: str) -> dict:
    proc = subprocess.run(
        cmd + [target, "--json"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if not proc.stdout.strip():
        raise RuntimeError(f"grader produced no output for {target}: {proc.stderr[:400]}")
    return json.loads(proc.stdout)


def main() -> int:
    update = "--update" in sys.argv
    failures = 0
    print(f"{'skill':<20}{'condition':<12}{'result'}")
    for case in CASES:
        committed_path = EVALS / case["skill"] / "results.json"
        committed = json.loads(committed_path.read_text()) if committed_path.exists() else {}
        fresh = {}
        for condition, target in case["conditions"].items():
            report = run(case["cmd"], target)
            fresh[condition] = {k: report.get(k) for k in case["keep"]}
            print(f"{case['skill']:<20}{condition:<12}{fresh[condition]}")
        fresh["_grader"] = " ".join(case["cmd"][1:])
        if update:
            committed_path.write_text(json.dumps(fresh, indent=2, ensure_ascii=False) + "\n")
            print(f"{'':<20}{'':<12}wrote {committed_path.relative_to(ROOT)}")
            continue
        for condition in case["conditions"]:
            if committed.get(condition) != fresh[condition]:
                print(f"  MISMATCH {case['skill']}/{condition}: committed {committed.get(condition)} != fresh {fresh[condition]}")
                failures += 1
    print("\nall results reproduce" if not failures else f"\n{failures} mismatch(es)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
