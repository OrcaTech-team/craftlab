# Evaluations

Four small evaluations, one per skill. They are here to be inspected and
re-run, not to impress anyone. Read the limits before the numbers.

## Method

For each skill:

1. **One task**, written before either output existed, in `evals/<skill>/task.md`.
2. **Two outputs** of that task: one produced with no skill loaded (the model's
   default behaviour, committed as `baseline/`), one produced following the
   skill (`with-skill/`).
3. **One deterministic grader**, shipped inside the skill's `scripts/`, that
   scores both outputs and writes `results.json`.

Everything is committed: the task, both outputs, the grader, the raw JSON, and
the report. Anyone can re-run the grader and get the same numbers, and
`scripts/run_eval_checks.py` does exactly that in CI.

## What these numbers are

- The graders count rule violations and coverage. They are mechanical: they do
  not judge taste, structure or whether the answer is useful.
- The grader was written by the same author as the with-skill output. That
  creates a bias toward rules the author had in mind. The rules come from the
  SKILL.md files, which are public, so a reader can judge whether they are the
  right rules.
- n = 1 per condition. There is no repetition, no second model, no blind rater,
  and no statistical claim. A difference of one or two findings means nothing;
  the gaps here are large enough to be structural.
- No number in this repository was estimated, averaged or rounded up to look
  better. If a grader reports 27 findings, the file has 27 findings.

## What these numbers are not

- Not a benchmark against other skill libraries.
- Not evidence that a model using the skill produces better *writing*.
- Not a measure of Arabic fluency. A native review of the with-skill outputs
  would still find things to change; the graders check mechanics, not style.

## Results

| Skill | Grader | Baseline | With skill |
| --- | --- | --- | --- |
| [arabic-rtl-design](arabic-rtl-design/report.md) | `rtl-audit.mjs` | 27 errors, 14 warnings | 0 errors, 0 warnings |
| [arabic-data-viz](arabic-data-viz/report.md) | `viz-audit.mjs` | 5 errors, 6 warnings | 0 errors, 0 warnings |
| [arabic-research](arabic-research/report.md) | `cite_check.py` | score 0/100 | score 100/100 |
| [mena-market-brief](mena-market-brief/report.md) | `brief_lint.py` | score 35/100 | score 100/100 |

Re-run everything:

```bash
python scripts/run_eval_checks.py
```
