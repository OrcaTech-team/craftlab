#!/usr/bin/env python3
"""Validate the craftlab skill library.

Checks every skill's frontmatter, structure, cross-references, links and the
README tables. Standard library only, so CI needs no install step.

    python scripts/validate.py            # report, exit 1 on errors
    python scripts/validate.py --strict   # also fail on warnings
    python scripts/validate.py --external-links   # report external link status

Exit codes: 0 clean, 1 problems found, 2 bad usage.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

ALLOWED_FRONTMATTER = {"name", "description", "license", "metadata", "allowed-tools", "version"}
REQUIRED_METADATA = {"author", "version"}
MAX_SKILL_LINES = 600
MIN_DESCRIPTION = 40
MAX_DESCRIPTION = 1024
PLACEHOLDER = re.compile(r"\b(TODO|TBD|FIXME|lorem ipsum|XXX)\b", re.I)
ARABIC = re.compile(r"[\u0600-\u06FF]")

errors: list[str] = []
warnings: list[str] = []
notes: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def parse_frontmatter(text: str, where: str) -> tuple[dict, str]:
    """Parse the small YAML subset skills use: scalars, one nested map."""
    if not text.startswith("---\n"):
        err(f"{where}: file must start with a YAML frontmatter block")
        return {}, text
    end = text.find("\n---\n", 3)
    if end == -1:
        err(f"{where}: frontmatter block is not closed with ---")
        return {}, text
    raw = text[4:end]
    body = text[end + 5 :]
    data: dict = {}
    current_key = None
    for line in raw.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if re.match(r"^\s+\S", line) and current_key:
            k, _, v = line.strip().partition(":")
            data[current_key][k.strip()] = v.strip().strip('"').strip("'")
            continue
        k, _, v = line.partition(":")
        current_key = k.strip()
        v = v.strip()
        if not v:
            data[current_key] = {}
        elif v.startswith("[") and v.endswith("]"):
            data[current_key] = [x.strip() for x in v[1:-1].split(",") if x.strip()]
        else:
            data[current_key] = v.strip('"').strip("'")
    return data, body


def headings(text: str) -> set[str]:
    out = set()
    for line in text.splitlines():
        m = re.match(r"^#{1,6}\s+(.*?)\s*$", line)
        if m:
            title = m.group(1)
            slug = re.sub(r"[^\w\s-]", "", title.lower()).strip().replace(" ", "-")
            out.add(slug)
    return out


def check_links(path: Path, text: str, anchor_cache: dict[Path, set[str]]) -> int:
    """Check relative markdown links and anchors. Returns count checked."""
    checked = 0
    # Links inside fenced code blocks are examples, not links.
    text = re.sub(r"```[\s\S]*?```", "", text)
    for m in re.finditer(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", text):
        target = m.group(1)
        if target.startswith(("http://", "https://", "mailto:", "#")):
            if target.startswith("#"):
                slug = target[1:]
                if slug and slug not in headings(text):
                    err(f"{rel(path)}: anchor '{target}' has no matching heading")
                checked += 1
            continue
        checked += 1
        file_part, _, anchor = target.partition("#")
        if not file_part:
            continue
        dest = (path.parent / file_part).resolve()
        if not dest.exists():
            err(f"{rel(path)}: link target '{target}' does not exist")
            continue
        if anchor and dest.suffix == ".md":
            if dest not in anchor_cache:
                anchor_cache[dest] = headings(dest.read_text(encoding="utf-8"))
            if anchor not in anchor_cache[dest]:
                err(f"{rel(path)}: anchor '{target}' has no matching heading in {rel(dest)}")
    return checked


def check_skill(skill_dir: Path, anchor_cache: dict[Path, set[str]]) -> dict:
    name = skill_dir.name
    skill_md = skill_dir / "SKILL.md"
    info = {"name": name, "files": 0, "lines": 0}
    if not skill_md.exists():
        err(f"skills/{name}: missing SKILL.md")
        return info
    text = skill_md.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(text, f"skills/{name}/SKILL.md")

    unknown = set(fm) - ALLOWED_FRONTMATTER
    if unknown:
        err(f"skills/{name}/SKILL.md: unknown frontmatter keys {sorted(unknown)}")

    if fm.get("name") != name:
        err(f"skills/{name}/SKILL.md: frontmatter name '{fm.get('name')}' must equal directory name '{name}'")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(fm.get("name", ""))):
        err(f"skills/{name}/SKILL.md: name must be kebab-case")

    desc = str(fm.get("description", ""))
    if not (MIN_DESCRIPTION <= len(desc) <= MAX_DESCRIPTION):
        err(f"skills/{name}/SKILL.md: description must be {MIN_DESCRIPTION}-{MAX_DESCRIPTION} chars (has {len(desc)})")
    if not re.search(r"\b(use when|use for|use before|use after)\b", desc, re.I):
        warn(f"skills/{name}/SKILL.md: description should say when to use the skill ('Use when ...')")

    if fm.get("license") != "MIT":
        err(f"skills/{name}/SKILL.md: license must be MIT")
    meta = fm.get("metadata") or {}
    if not isinstance(meta, dict) or not REQUIRED_METADATA.issubset(meta):
        err(f"skills/{name}/SKILL.md: metadata must include {sorted(REQUIRED_METADATA)}")

    if not re.search(r"^#\s+\S", body, re.M):
        err(f"skills/{name}/SKILL.md: needs an H1 title")
    if PLACEHOLDER.search(body):
        err(f"skills/{name}/SKILL.md: contains a placeholder marker")
    lines = len(text.splitlines())
    info["lines"] = lines
    if lines > MAX_SKILL_LINES:
        err(f"skills/{name}/SKILL.md: {lines} lines, keep it under {MAX_SKILL_LINES}")

    # Every skill must ship references and a runnable check where it makes sense.
    refs = sorted((skill_dir / "references").glob("*.md")) if (skill_dir / "references").exists() else []
    if not refs:
        err(f"skills/{name}: missing references/ content")
    for r in refs:
        if not r.read_text(encoding="utf-8").strip():
            err(f"{rel(r)}: empty reference file")

    # Files mentioned in SKILL.md as references/... or scripts/... must exist.
    for m in re.finditer(r"`((?:references|scripts|examples|assets)/[^`\s]+)`", body):
        target = skill_dir / m.group(1)
        if not target.exists():
            err(f"skills/{name}/SKILL.md: mentions '{m.group(1)}' but the file is missing")

    checked = check_links(skill_md, text, anchor_cache)
    for r in refs:
        check_links(r, r.read_text(encoding="utf-8"), anchor_cache)
    info["links"] = checked

    info["files"] = len([p for p in skill_dir.rglob("*") if p.is_file()])
    return info


def check_readmes(skill_names: list[str], anchor_cache: dict[Path, set[str]]) -> None:
    for name in ("README.md", "README.ar.md"):
        path = ROOT / name
        if not path.exists():
            err(f"{name}: missing")
            continue
        text = path.read_text(encoding="utf-8")
        for skill in skill_names:
            if skill not in text:
                err(f"{name}: does not mention skill '{skill}'")
        check_links(path, text, anchor_cache)
        if PLACEHOLDER.search(text):
            err(f"{name}: contains a placeholder marker")

    en = (ROOT / "README.md").read_text(encoding="utf-8") if (ROOT / "README.md").exists() else ""
    ar = (ROOT / "README.ar.md").read_text(encoding="utf-8") if (ROOT / "README.ar.md").exists() else ""
    if en and "README.ar.md" not in en:
        err("README.md: must link to README.ar.md")
    if ar and "README.md" not in ar:
        err("README.ar.md: must link back to README.md")

    # Every install line must name the real repo so copy-paste works.
    for label, text in (("README.md", en), ("README.ar.md", ar)):
        if "OrcaTech-team/craftlab" not in text:
            err(f"{label}: install instructions must name OrcaTech-team/craftlab")


def check_manifest(skill_names: list[str]) -> None:
    manifest = ROOT / "plugin.json"
    if not manifest.exists():
        err("plugin.json: missing")
        return
    data = json.loads(manifest.read_text(encoding="utf-8"))
    listed = {Path(p).name for p in data.get("skills", [])}
    if listed != set(skill_names):
        err(f"plugin.json: skills {sorted(listed)} != skills/ directories {sorted(skill_names)}")
    for key in ("name", "displayName", "version", "description", "license", "author"):
        if key not in data:
            err(f"plugin.json: missing key '{key}'")


def check_size() -> None:
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        size = path.stat().st_size
        if size > 1_500_000 and path.suffix not in {".png", ".jpg", ".webp", ".gif"}:
            warn(f"{rel(path)}: {size // 1024} KB is large for a text file")


def check_examples() -> None:
    """Design skill must ship a rendered before/after, not just markup."""
    design = SKILLS_DIR / "arabic-rtl-design"
    for cond in ("before", "after"):
        page = design / "examples" / cond / "index.html"
        if not page.exists():
            err(f"skills/arabic-rtl-design: missing examples/{cond}/index.html")
        shot = ROOT / "assets" / "screenshots" / f"rtl-{cond}-desktop.png"
        if not shot.exists():
            err(f"assets/screenshots/rtl-{cond}-desktop.png: missing rendered screenshot")


def external_links() -> int:
    urls: set[str] = set()
    for path in ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        urls.update(re.findall(r"https?://[^\s)\]<>\"']+", path.read_text(encoding="utf-8")))
    print(f"checking {len(urls)} external links (report only)")
    bad = 0
    for url in sorted(urls):
        try:
            req = urllib.request.Request(url, method="GET", headers={"User-Agent": "craftlab-link-check"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                code = resp.status
        except urllib.error.HTTPError as exc:
            code = exc.code
        except Exception as exc:  # noqa: BLE001 - network errors are reported, not raised
            code = type(exc).__name__
        if code not in (200, 403, 429):
            bad += 1
            print(f"  {code} {url}")
    print(f"{bad} link(s) did not answer 200/403/429")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--strict", action="store_true", help="treat warnings as errors")
    ap.add_argument("--external-links", action="store_true", help="only check external links")
    args = ap.parse_args()

    if args.external_links:
        return external_links()

    if not SKILLS_DIR.exists():
        print("skills/ directory not found", file=sys.stderr)
        return 2

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not skill_dirs:
        err("skills/: no skill directories found")

    anchor_cache: dict[Path, set[str]] = {}
    rows = []
    for d in skill_dirs:
        rows.append(check_skill(d, anchor_cache))

    check_readmes([d.name for d in skill_dirs], anchor_cache)
    check_manifest([d.name for d in skill_dirs])
    check_examples()
    check_size()

    print(f"skills: {len(rows)}")
    for r in rows:
        print(f"  {r['name']:<20} files={r.get('files', 0):<3} SKILL.md lines={r.get('lines', 0)}")
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)")
    if errors:
        return 1
    if args.strict and warnings:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
