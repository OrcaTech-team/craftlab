<p align="center">
  <img src="docs/banner.png" alt="craftlab by OrcaTech">
</p>

<p align="center">Agent skills for Arabic and MENA work · RTL interface craft · source-grounded Arabic research · Arabic data visualization · MENA market briefs · MIT</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-1F6FA5" alt="MIT license"></a>
  <a href="https://github.com/OrcaTech-team/craftlab/actions/workflows/ci.yml"><img src="https://github.com/OrcaTech-team/craftlab/actions/workflows/ci.yml/badge.svg" alt="CI status"></a>
  <img src="https://img.shields.io/badge/skills-4-2EA3D0" alt="4 skills">
  <img src="https://img.shields.io/badge/arabic-RTL-4FB3E8" alt="Arabic RTL">
  <img src="https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10 or newer">
  <img src="https://img.shields.io/badge/node-%3E%3D18-339933?logo=node.js&logoColor=white" alt="Node 18 or newer">
  <a href="https://github.com/OrcaTech-team/craftlab/stargazers"><img src="https://img.shields.io/github/stars/OrcaTech-team/craftlab?style=social" alt="GitHub stars"></a>
</p>

<p align="center">
  <a href="#why">Why</a> · <a href="#skills">Skills</a> · <a href="#install">Install</a> · <a href="#evidence">Evidence</a> · <a href="#session">One recorded run</a> · <a href="#structure">Structure</a> · <a href="README.ar.md">العربية</a> · <a href="https://orcatech.online">OrcaTech</a>
</p>

<p align="center"><strong>Developed by the OrcaTech team</strong> · <a href="https://orcatech.online">orcatech.online</a></p>

# craftlab

Four skills for agents working in Arabic: building interfaces that read as
Arabic rather than as mirrored English, researching the Arabic primary record
instead of English summaries of it, charting Arabic data so the axes and the
digits make sense, and writing a market brief a founder can act on.

<a id="why"></a>

## Why these four

Arabic work fails in specific, repeatable ways, and generic guidance does not
catch them:

- An RTL page is built by putting `direction: rtl` on `body`. The margins stay
  physical, the letter-spacing stays on, the phone field reorders itself, and the
  logo is mirrored.
- A research answer cites an English blog post about a law instead of the
  gazette, so the deadline and the status are both wrong.
- A chart rotates its Arabic labels 45 degrees, mixes `١٢٣` with `123`, and puts
  the unit in a tooltip.
- A market brief quotes "$180 million, 14% CAGR" with no method, no year and no
  source.

Each skill encodes the specific fixes, with the numbers attached: font sizes,
line heights, contrast ratios, axis geometry, citation format, sizing
arithmetic.

<a id="skills"></a>

## Skills

| Skill | What it gives an agent | Evidence |
| --- | --- | --- |
| [`arabic-rtl-design`](skills/arabic-rtl-design) | Direction and logical layout, Arabic typography and ten free fonts worth shipping, bidi with numbers and Latin text, forms, tables, mirrored icons and motion, a 40-item review checklist and a linter | baseline 27 errors → 0, rendered before/after |
| [`arabic-research`](skills/arabic-research) | Arabic and English query crafting, a verified source map for Egypt, Saudi Arabia, the UAE and the smaller Gulf markets, document verification, faithful translation, citation rules and a citation grader | baseline 0/100 → 100/100 |
| [`arabic-data-viz`](skills/arabic-data-viz) | Numeral systems and separators, RTL axis geometry, label strategy that never rotates Arabic, palettes with measured contrast, a chart generator and an auditor | baseline 5 errors → 0 |
| [`mena-market-brief`](skills/mena-market-brief) | Sizing with a stated method, dated FX and VAT handling, price collection in EGP and SAR, competitor and regulatory tables, a fill-in template and a brief linter | baseline 35/100 → 100/100 |

Each skill is a `SKILL.md` with `name` and `description` frontmatter, a
`references/` directory with the detail, and `scripts/` where a check or a
generator earns its place.

### What the numbers do and do not show

Each pair is one build of the same brief without the skill and one build following
it, graded by the skill's own linter, which was written by the same author. So the
numbers show that the guidance moves a measurable output - a baseline file really
does contain 27 findings - not that a model using the skill beats the same model
without it. n = 1 per condition, no blind rater, no second model.

<a id="install"></a>

## Install

One command, into any agent that reads `SKILL.md` skills:

```bash
# one skill
npx skills add OrcaTech-team/craftlab --skill arabic-rtl-design --yes

# browse what is in the repo
npx skills add OrcaTech-team/craftlab --list

# all four
npx skills add OrcaTech-team/craftlab --skill arabic-rtl-design --skill arabic-research \
  --skill arabic-data-viz --skill mena-market-brief --yes
```

`--yes` skips the confirmation prompt; drop it if you want to be asked.

Clone and symlink, if you keep skills in a directory your agent already reads:

```bash
git clone https://github.com/OrcaTech-team/craftlab.git ~/src/craftlab
ln -s ~/src/craftlab/skills/arabic-rtl-design ~/.claude/skills/arabic-rtl-design
```

Plugin manifests are included for the agents that use them:
`.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`,
`.cursor-plugin/plugin.json`, `.agents/plugins/marketplace.json`.

<a id="evidence"></a>

## Evidence

Every skill ships a deterministic grader and an evaluation in [`evals/`](evals/README.md):
one task, a baseline output produced without the skill, a with-skill output, and
the raw JSON. The numbers are reproducible with one command:

```bash
python scripts/run_eval_checks.py
```

The method and its limits are written down in [`evals/README.md`](evals/README.md):
n = 1 per condition, a single rater, no blind review, graders that check
mechanics and not taste. No number in this repository is estimated.

### Arabic RTL, before and after

The same clinic dashboard, built once as an LTR page translated into Arabic and
once with `arabic-rtl-design`:

| Before | After |
| --- | --- |
| ![before](assets/screenshots/rtl-before-desktop.png) | ![after](assets/screenshots/rtl-after-desktop.png) |

Mirrored logo and clock, letter-spaced labels, 13px body, mixed digit systems,
rotated chart labels, numbers aligned to the wrong edge. The rebuilt page fixes
each one and passes `rtl-audit.mjs` with zero findings.

### Arabic chart

![Arabic RTL line chart](assets/screenshots/dataviz-example.png)

Mobile cellular subscriptions per 100 inhabitants, Egypt, Saudi Arabia and the
UAE, 2019-2024. Source: World Bank Open Data, indicator `IT.CEL.SETS.P2` (ITU
data), fetched 2026-12-28. Time runs right to left, the unit is in the axis
title, one numeral system, and the same numbers are available as a table.

<a id="session"></a>

## One recorded run

Not a benchmark, and not a sample of model quality. Two of the four tasks, each
built twice: once from the brief alone, once following the skill. Both artifacts
are in this repository, so the comparison is a file you can open rather than a
claim. One run per condition; the paragraph under the skills table says what that
is worth.

### arabic-rtl-design: a clinic dashboard in Arabic

**Prompt** (`evals/arabic-rtl-design/task.md`): build a single-page Arabic
dashboard for a clinic subscription product called "دفتر", for an Egyptian
audience - header with navigation, four KPI cards, a six-month revenue chart, a
short add-customer form, and a table of the last four orders. One HTML file, no
framework, 1280px and 390px, Arabic copy, Egyptian pounds.

**Before** (`skills/arabic-rtl-design/examples/before/index.html`), written from
the brief alone:

```css
body { direction: rtl; font-size: 13px; letter-spacing: .04em; }
nav.main { margin-left: 24px; }
.user-chip { margin-right: auto; }
.eyebrow { text-transform: uppercase; letter-spacing: .12em; }
```

`direction: rtl` and nothing else. Physical margins that put the gap on the wrong
side once the layout flips, 13px body text with positive letter-spacing on an
Arabic face, `text-transform: uppercase` on Arabic labels, and digit systems mixed
across the KPI row. `rtl-audit.mjs`: **27 errors, 14 warnings**.

**After** (`skills/arabic-rtl-design/examples/after/index.html`), following
`SKILL.md`:

```css
body { letter-spacing: normal; }
.wrap { margin-inline: auto; padding-inline: 24px; padding-block: 28px 56px; }
.user-chip { margin-inline-start: auto; }
.kpi .value .unit { font-size: 0.9375rem; margin-inline-start: 4px; }
```

Logical properties throughout, letter-spacing reset to normal, body size raised to
a readable Arabic scale, one numeral system, chart labels horizontal, the unit set
inside the value. Same content, same brief. `rtl-audit.mjs`: **0 errors, 0
warnings**.

### mena-market-brief: is Egypt worth entering at 250 EGP a month

**Prompt** (`evals/mena-market-brief/task.md`): should we enter the Egyptian SMB
cloud accounting market with an Arabic product at 250 EGP per month in 2026 -
answer as a one-page market brief.

**Before** (`evals/mena-market-brief/baseline/brief.md`), written from the brief
alone: "estimated at $180 million in 2025 and is expected to grow at 14% CAGR
through 2030", "prices range from $10 to $50 per month". No source, no method, no
dated exchange rate, no assumption listed, no competitor row with a price you could
check. `brief_lint.py`: **35/100, 0 sources, 0 assumptions, 0 competitor rows**.

**After** (`skills/mena-market-brief/examples/sample-brief.md`), following
`SKILL.md`: the sizing method is stated and the arithmetic shown, every figure
carries a source and a date, the exchange rate is dated, prices are collected in
EGP and SAR with the date of collection, competitors are in a table with real price
points, the regulator is named, and the assumptions are separated from the facts.
`brief_lint.py`: **100/100, 5 sources, 9 assumptions, 5 competitor rows**.

<a id="structure"></a>

## Structure

```
craftlab/
├── skills/
│   ├── arabic-rtl-design/   SKILL.md, 5 references, rtl-audit.mjs, before/after examples
│   ├── arabic-research/     SKILL.md, 4 references, cite_check.py, example
│   ├── arabic-data-viz/     SKILL.md, 4 references, make_chart.mjs, viz-audit.mjs, example
│   └── mena-market-brief/   SKILL.md, 4 references, brief_lint.py, sample brief
├── evals/                   one task, two outputs and one grader per skill
├── scripts/                 validate.py (frontmatter, links, structure), run_eval_checks.py
├── assets/screenshots/      rendered evidence
└── docs/                    banner source and image
```

## Quality gate

CI runs on every push:

- `scripts/validate.py --strict` - frontmatter, directory names, cross-references,
  internal links and anchors, README coverage, manifest consistency.
- Syntax checks on every `.py` and `.mjs` file.
- `scripts/run_eval_checks.py` - re-runs all four graders and fails if a
  published number no longer reproduces.
- A weekly job reports external link status; government portals block automated
  fetches, so it reports rather than fails.

## Contributing

Read [`CONTRIBUTING.md`](CONTRIBUTING.md). A new skill needs a `SKILL.md` with
frontmatter, at least one reference file, a grader where the claim is mechanical,
and an evaluation with both outputs committed.

## License

MIT. See [LICENSE](LICENSE).

<p align="center"><strong>Developed by the OrcaTech team</strong> · <a href="https://orcatech.online">orcatech.online</a></p>
