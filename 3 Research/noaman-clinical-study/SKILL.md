---
name: noaman-clinical-study
description: Plan, analyse and report a study of the user's own patients, hospital records or questionnaire. Covers cohort, case-control, cross-sectional and survey designs. Use for retrospective chart reviews, KAP surveys, risk factor studies and sample size questions.
argument-hint: "[question] [data you have]"
---

# Clinical study

Question: $ARGUMENTS

Read `../noaman-research-writing/references/rules.md`, `../noaman-research-writing/references/RESEARCH.md`, and `references/reviewer-rules.md` inside this skill folder first. Checklist: STROBE. For an online survey add CHERRIES.

## 1. Pick the design

| Question | Design | Main weakness |
|---|---|---|
| How common is it now? | Cross-sectional | Cannot show which came first |
| Who gets it over time? | Cohort | People drop out |
| What came before a rare disease? | Case-control | Choosing fair controls, memory errors |
| What do people know or think? | Survey | Who did not answer |
| Does the treatment work? | Randomised trial | Needs registration before the first patient, SPIRIT and CONSORT. This skill does not cover it. |

Search for earlier studies with `/noaman-search` and say what this one adds.

## 2. Ethics first

Approval or a written exemption comes before data collection. Consent, or a waiver from the board. Note the board's name, number and date. No names, record numbers, dates of birth or photos go into any AI tool: work on a de-identified copy.

## 3. Plan before looking

Write `research/analysis_plan.md`:
- One main outcome, defined so two people would record it the same way
- Exposure, other outcomes, who is included and excluded, period
- **Sample size** for the main outcome, with its assumptions and their source. For a fixed set of records, say what difference it can detect.
- **Confounders** chosen from knowledge of the disease, drawn as a simple diagram. Do not pick them by p-value.
- How missing data will be handled
- Subgroups, few and named now

## 4. Collect

One codebook, one row per patient, units in the column names. A second person re-enters a sample of at least 10%, and you report agreement. For a survey, use a questionnaire already tested in similar people, say who could have answered and how many did.

## 5. Analyse

- First table: describe the groups. No p-values there; STROBE advises against them.
- Main result: size of effect with 95% CI, crude and adjusted side by side.
- Model: check its assumptions, and do not use more variables than the number of events can carry.
- Missing data: say how much. Use multiple imputation when it matters.
- One or two sensitivity checks that could really change the answer.
- Anything not in the plan is labelled exploratory.

Traps: time counted before treatment could start, disease that changed the exposure, controls from a different source, many tests with one shown.

## 6. Report

A flow of patients from eligible to analysed. Every number adds up. Limits, with the direction each one could push the result. "Associated with", never "caused".

Show the outline to the user, then `/noaman-writeup`.
