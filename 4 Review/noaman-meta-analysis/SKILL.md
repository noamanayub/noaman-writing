---
name: noaman-meta-analysis
description: Pool the results of a systematic review with R. Checks whether pooling makes sense, runs a random-effects model, and makes the forest plot, heterogeneity, sensitivity and small-study checks. Use for meta-analysis, forest plots, pooled odds ratios, I2 or prevalence pooling.
argument-hint: "[question or data.csv]"
---

# Meta-analysis

Question or data: $ARGUMENTS

Read `../noaman-research-writing/references/rules.md`, `../noaman-research-writing/references/REVIEW.md`, and `references/reviewer-rules.md` inside this skill folder first.

## 1. Two gates

**Is there a systematic review?** Pooling a handful of papers someone happened to find gives a precise wrong answer. If there is no protocol, full search and list of excluded studies, run `/noaman-systematic-review` first.

**Can these studies be added together?** Same kind of people, exposure, comparison, outcome and time point. If a clinician would laugh at the average, do not make one. Describe the studies side by side instead.

## 2. The data sheet

One CSV, one row per study. Column `study` is always needed. Column `group` is optional and gives subgroups.

| Result type | Measure | Columns |
|---|---|---|
| Events in two groups | `RR`, `OR`, `RD` | events1, n1, events2, n2 |
| Averages in two groups | `MD`, or `SMD` when scales differ | mean1, sd1, n1, mean2, sd2, n2 |
| A ratio with its 95% CI (HR, adjusted OR) | `RATIO` | est, low, high |
| A difference with its 95% CI | `DIFF` | est, low, high |
| How common something is | `PROP` | events, n |

Group 1 is the exposed or treated group. Before running:
- One result per study. Two reports of one study, or one control group used twice, count people double.
- Check SD against SE. An SD that looks far too small is often an SE.
- Do not mix OR, RR and HR, or crude and adjusted results, in one pool.
- Compare every number with the paper a second time. This is where most errors are.

`${CLAUDE_SKILL_DIR}/example.csv` shows the layout (13 BCG vaccine trials, measure `RR`).

## 3. Run

`Rscript "${CLAUDE_SKILL_DIR}/scripts/meta.R" data.csv research/meta RR`

On Windows Rscript is often at `C:\Program Files\R\R-<version>\bin\Rscript.exe`. It needs the package metafor: `install.packages("metafor")`.

It stops on missing or impossible numbers and says which row. It writes `results.txt`, the forest plot, study weights, leave-one-out results, and a funnel plot when there are at least 10 studies.

Method, from the Cochrane Handbook (chapter 10, 2026): random effects, REML for tau², Hartung-Knapp interval when tau² is above zero and there are more than two studies.

## 4. Read it properly

- **Pooled effect and CI:** the average effect across studies.
- **Prediction interval:** where the next study may fall. If it crosses no effect, the result does not hold everywhere. With few studies it is unstable.
- **tau²:** how much true effects differ. **I²** is the share of the scatter that is not chance. It grows with study size, so it is not a grade of "high" or "low" by itself.
- **Leave-one-out:** if one study changes the conclusion, say so in the abstract.
- **Funnel plot and Egger test:** only with 10 or more studies. Asymmetry means small studies differ. Publication bias is one reason of several.
- **Subgroups:** only those planned in the protocol, judged by the test between groups. Meta-regression needs about 10 studies for each variable.
- **Rare events** with many zeros need another method, such as Mantel-Haenszel or a binomial model. Ask a statistician.

Never pick fixed or random effects by looking at I² or the p-value. Choose before you run.

## 5. Report

Effect, 95% CI, prediction interval, number of studies and people, tau², I², model, software version, sensitivity results, GRADE certainty. Put absolute numbers beside ratios, for example "12 fewer deaths per 1,000". Fill in PRISMA 2020. Then `/noaman-writeup`.
