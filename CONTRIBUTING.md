# Contributing

## What a skill needs

1. A directory under `skills/<kebab-case-name>/`.
2. A `SKILL.md` with YAML frontmatter:

   ```yaml
   ---
   name: your-skill
   description: What it does and when to use it. Start the second sentence with "Use when".
   license: MIT
   metadata:
     author: OrcaTech
     origin: orcatech-original
     version: "1.0.0"
   ---
   ```

3. At least one file in `references/`. If the knowledge fits in the SKILL.md, it
   is not deep enough to be a skill.
4. A script in `scripts/` when a claim can be checked mechanically, and an
   evaluation in `evals/<skill>/` with the task, both outputs and the grader's
   JSON.
5. A row in the README table, in both `README.md` and `README.ar.md`.

## Rules

- Specific over general. Numbers, thresholds, file names, and what to avoid.
- No invented figures. If you did not measure it, do not print it.
- Every external link must open. Government portals that block bots are listed
  with that note.
- No copied content. If a rule comes from a published source, cite it; do not
  paste paragraphs.
- Arabic in examples must be real Arabic written for the context, not machine
  translation.

## Before opening a pull request

```bash
python scripts/validate.py --strict
python scripts/run_eval_checks.py
```

Both must pass. CI runs the same two commands.
