# Secondary Database, Registry, and Epidemiology Study Reviewer Rules

Applies to studies using administrative, surveillance, mortality, or survey databases such as CDC WONDER, NHANES, SEER, NIS (National Inpatient Sample), BRFSS, UK Biobank, FAERS, GBD, MIMIC, TriNetX, or EHR cohorts.

## 1. Mandatory Reporting Guidelines
- **RECORD** (REporting of studies Conducted using Observational Routinely-collected health Data, extension of STROBE).
- **STROBE** (for all observational designs).
- **GATHER** (for global health estimates).

## 2. Database-Specific Validity Checks (What Epidemiology Reviewers Hunt For)

### Code Lists & Case Ascertainment
- **Exact Codes Provided:** Complete ICD-9-CM / ICD-10 / ICD-10-CM / CPT / RxNorm / ATC code lists must be reported in Methods or Supplement, including whether primary/underlying cause only vs multiple-cause-of-death / any-listed diagnosis was used.
- **Coding Transitions:** For longitudinal studies spanning 2015 (US ICD-9 to ICD-10 transition) or 1999 (ICD-9 to ICD-10 mortality), explicitly address comparability ratios or structural breaks.
- **Validation & Misclassification:** Discuss known sensitivity/specificity of administrative codes and potential misclassification bias (e.g., death certificate coding inaccuracies in CDC WONDER, billing upcoding in NIS).

### Complex Survey Design & Standardization
- **Survey Weights (NHANES, NIS, BRFSS, MEPS):** Failing to apply sample weights, strata, and primary sampling units (clusters) using proper survey procedures (e.g., `survey` in R, `svy` in Stata, `PROC SURVEY` in SAS) is a **FATAL flaw**. Never run naive unweighted regressions on complex survey data and claim national representativeness.
- **Age-Adjustment (CDC WONDER, SEER):** Mortality and incidence trends over time or across groups MUST be age-adjusted to a named standard population (e.g., 2000 US Standard Population) alongside crude rates and raw counts.
- **Data Suppression & Reliability:** Respect database suppression rules (e.g., CDC WONDER hides counts of 1 to 9; the 1999-2020 data flags rates based on under 20 deaths, while the 2018-2025 data does not show a rate whose 95% CI is wider than 160% of the rate). Never back-calculate suppressed cells.

### Temporal Trends & Joinpoint Regression
- When analyzing multi-year trends (e.g., NCI Joinpoint Regression Program), specify:
  - Model type (log-linear vs linear), maximum number of joinpoints allowed, model selection method (permutation test vs WBIC/BIC), and autocorrelation handling.
  - Report both **APC** (Annual Percent Change) for each segment and **AAPC** (Average Annual Percent Change) for the full period, each with 95% CIs and exact inflection years.
  - Explicitly address structural shocks (e.g., COVID-19 pandemic years 2020 to 2022) with sensitivity analyses rather than letting a single shock distort the entire trend.

### Ecological Fallacy & Database Limitations
- **Aggregate vs Individual Data:** Databases like CDC WONDER provide aggregate ecological counts, not individual patient records. Flag any claim that infers individual-level causality, clinical severity, treatment exposure, or laboratory values that do not exist in the database.
- **Multiple-Cause-of-Death (MCOD) Nuance:** When analyzing two co-occurring conditions on death certificates (e.g., Condition A and Condition B), clearly distinguish underlying cause of death from contributing cause, and avoid claiming Condition A "caused" Condition B unless supported by clinical/mechanistic evidence.
- **Duplicate / Readmission Trap (NIS, FAERS):** NIS tracks discharges (not unique patients), and FAERS is spontaneous reporting (cannot calculate true incidence or prevalence). Flag any study that treats discharges as unique patients or spontaneous reports as population incidence.

## 3. Fatal Flaws Specific to Database Studies
- Unweighted analysis of a complex probability survey (NHANES/NIS/BRFSS).
- Comparing crude mortality rates across decades or racial/ethnic groups with different age structures without age-adjustment.
- Missing ICD/CPT code definitions or inconsistent code ranges between text and supplement.
- Overinterpreting small statistically significant differences in massive datasets (N > 100,000) as clinically important without evaluating effect size magnitude.
- Failing to state ethics/IRB exemption clearly (e.g., publicly available, de-identified aggregate data).
