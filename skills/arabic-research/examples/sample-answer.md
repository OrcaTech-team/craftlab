# Worked example: a sourced answer in Arabic and English

One recorded answer to the question in `evals/arabic-research/task.md`, written
following `SKILL.md`. It is here as an example of the shape the skill asks for:
the claim first, then what it rests on with numbered sources, then the
uncertainty. The citation grader reports 100/100 with 0 uncited numeric blocks;
the same task without the skill scored 0/100 with 3 uncited numeric blocks.

This is one run, not a benchmark. Sources are cited as [S1] and [S2] and resolved
at the end, which is what `scripts/cite_check.py` checks.

---

# Mobile connectivity in Egypt and the Gulf, 2019-2024

**Answer.** Mobile subscriptions per 100 inhabitants rose in all three markets
between 2019 and 2024, but from very different bases: Egypt 88.6 to 97.1, Saudi
Arabia 135.5 to 159.5, the UAE 209.0 to 203.2 [S1]. Egypt's number is a
single-SIM market approaching one subscription per person; the Gulf numbers
above 100 reflect multiple SIMs per person, not more people. For a B2C app
launching in Cairo first, reach is therefore not the constraint, and the Gulf
figures are not a benchmark for Egyptian adoption.

## What it rests on

- Egypt grew 9.6 percent over the period, with a dip in 2021 (84.1) and a
  recovery to 97.1 in 2024 [S1].
- Saudi Arabia grew steadily every year, 135.5 to 159.5, the fastest sustained
  growth of the three [S1].
- The UAE fell from 209.0 in 2019 to 186.3 in 2021 and recovered to 203.2 in
  2024, so its 2024 level is still below 2019 [S1].
- The indicator counts subscriptions, not unique users; a value above 100 means
  multiple SIMs per inhabitant, which is normal in the Gulf [S2].

## Uncertainty

- The 2024 values are the latest in the series at the time of writing and may be
  revised [S1].
- Subscriptions are not users. Nothing here measures smartphone penetration,
  data usage or willingness to pay, which are the numbers that matter for an app
  launch.
- Egypt's population growth means subscriptions per 100 can fall while the
  absolute number of subscriptions rises.

## What would change the answer

A newer release of the same indicator, or a national regulator series (NTRA in
Egypt, CST in Saudi Arabia, TDRA in the UAE) that contradicts it. A regulator
figure would outrank the international series.

## Sources

- [S1]: World Bank Open Data، مؤشر IT.CEL.SETS.P2 (اشتراكات الهاتف المحمول لكل 100 نسمة، بيانات ITU)، 2019-2024، https://api.worldbank.org/v2/country/EGY;SAU;ARE/indicator/IT.CEL.SETS.P2?format=json&date=2019:2024، اطُّلع عليه 2026-12-28.
- [S2]: ITU، تعريف مؤشر اشتراكات الهاتف المحمول (اشتراكات نشطة لكل 100 نسمة)، https://www.itu.int، اطُّلع عليه 2026-12-28.
