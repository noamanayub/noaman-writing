---
name: noaman-database-study
description: Plan, analyse and report a study of public health data such as CDC WONDER, NHANES, SEER or registries, including mortality trends, joinpoint and forecasting. Use for CDC WONDER papers, death-rate trends, age-adjusted rates, APC or AAPC, and ARIMA questions.
argument-hint: "[disease or question] [database]"
---

# Database study

Question: $ARGUMENTS

Read `${CLAUDE_SKILL_DIR}/../noaman-research-writing/references/rules.md` and `references/reviewer-rules.md` inside this skill folder first. Checklist: STROBE with RECORD.

## 1. Is it new?

Search `'"CDC WONDER" AND (<disease>)'` and the same with `mortality AND trends`, no date limit. List what others did: disease, years, age group, region, method. Papers that change only the disease name are now often rejected: a 2026 study listed CDC WONDER and NHANES among nine datasets with signs of paper-mill use (doi 10.1016/j.jclinepi.2026.112203), and Frontiers asks for outside validation when a paper rests on simple queries of public data.

So name at least one thing yours adds, and put it in the title or aim:
- A question and a reason, written down before looking at the data
- A second source that agrees, such as SEER, hospital data or another country
- A test of why the trend changed, such as a guideline, a drug or a coding change
- A forecast checked against real later years

## 2. Fix the data plan before looking at results

- Database, version, years, date of access, and every setting in the query. Save the query notes that come with the export.
- ICD-10 codes, each written out, taken from a published list that you cite.
- **Underlying or multiple cause?** Two conditions on one certificate need the Multiple Cause of Death data. The underlying-cause data has one cause per death.
- Groups to compare, and the main result, chosen now.

### CDC WONDER facts (read on the CDC help pages, December 2026; check again before you submit)

| | 1999-2020 data | 2018-2025 single-race data |
|---|---|---|
| Small counts | 1 to 9 deaths hidden | 1 to 9 deaths hidden |
| Unreliable rates | Flagged when deaths are under 20 | Not shown when the 95% CI is wider than 160% of the rate |
| Race | 4 bridged groups | 6, 15 or 31 single-race groups. Rates only for the 6. |
| No rates for | | Age-adjusted county or urban-rural rates by single race; any grouping with Connecticut counties from 2022 |

Do not quote the "under 20" rule for the newer data. Do not join the two race systems into one line: show race trends separately for each, and explain the break.

A hidden count is not zero. Never fill it in, and do not work it out by subtraction.

## 3. Analyse

- **Rates:** age-adjusted per 100,000, 2000 US standard population, with 95% CI. Crude rates only beside them.
- **Trend:** joinpoint regression. Report each segment's annual percent change (APC) and the whole-period average (AAPC), both with 95% CI, the program version, the way joinpoints were chosen and the maximum allowed.
- **Groups:** give the difference or ratio with its CI. Overlapping intervals are not a test.
- **Forecast (ARIMA):** a separate question from trend. Yearly data gives about 20 to 27 points, and the usual advice is at least 50, so a yearly ARIMA is weak. Use monthly deaths with a seasonal model, keep the last 12 to 24 months aside to test it, compare it with a simple repeat-last-year forecast, and show prediction intervals.
- **COVID years:** 2020 to 2022 can bend a trend or forecast. Show results with and without them, or model the break.
- **Surveys such as NHANES:** use the weights, strata and sampling units, and the right weight for combined cycles. Never analyse it as a simple sample.

Save the code or the exact program settings.

## 4. Check the numbers

Run `python "${CLAUDE_SKILL_DIR}/../noaman-research-writing/scripts/paperkit.py" numbers <manuscript>`. It finds estimates that sit outside their own confidence interval. Then compare every number in the text and abstract with the tables.

## 5. Say only what the data can show

- Death certificates show what was listed, not what caused what. Write "deaths with both conditions listed", not "deaths due to" or "risk factor".
- Group rates say nothing certain about single people.
- Limits to state: coding errors, no stage or treatment, race misclassification, hidden counts, the change in race categories, COVID.
- Public data without names usually needs no ethics approval, but the statement must match the user's institution.

## 6. Figures and tables

Overall trend with joinpoints; trends by sex, age, race and region; state map or table; a full table of rates with CI in the supplement. Show the outline to the user, then `/noaman-writeup`.
