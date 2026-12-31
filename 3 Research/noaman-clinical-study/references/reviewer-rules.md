# Original Research Article Reviewer Rules

Applies to empirical, experimental, clinical, laboratory, survey, and observational research articles across medicine, life sciences, public health, social sciences, and physical sciences.

## 1. Mandatory Reporting Guideline Routing (EQUATOR Network)

Before auditing methods, identify the study design and enforce its official reporting checklist:

| Study Design | Mandatory Standard | Key Items Reviewers Always Check |
|---|---|---|
| Randomized Controlled Trial (RCT) | CONSORT 2010 / 2025 | Prospective registration ID, sequence generation, allocation concealment, blinding, CONSORT flow diagram, intention-to-treat (ITT) analysis, harms/adverse events |
| Observational Study (Cohort, Case-Control, Cross-Sectional) | STROBE | Eligibility & setting, exposure/outcome definitions, bias mitigation, missing data handling, unadjusted AND adjusted estimates, sensitivity analyses |
| Diagnostic / Prognostic Accuracy | STARD 2015 | Reference standard, blinding of index test vs reference, 2x2 table or cross-tabulation, sensitivity/specificity/PPV/NPV with 95% CIs, indeterminate results |
| Animal / Preclinical Study | ARRIVE 2.0 | Sample size calculation, randomization, blinding of outcome assessment, species/strain/sex/age, housing/husbandry, IACUC approval, exclusions |
| Clinical Case Report | CARE | De-identified timeline, diagnostic reasoning, therapeutic intervention, follow-up outcomes, patient perspective, signed written consent |
| Qualitative Research | SRQR / COREQ | Researcher reflexivity, sampling saturation, coding protocol, audit trail, participant quotes linked to themes |

## 2. Section-by-Section Reviewer Checklist

### Title & Abstract
- Does the title state the study design (required by CONSORT, STROBE, STARD) and key population/exposure/outcome without overclaiming causality?
- Does the Abstract follow the journal's structured headings (Background, Methods, Findings/Results, Interpretation/Conclusion)?
- Are exact primary outcome numbers (effect size, 95% CI, p-value, sample size N) reported in the Abstract, not just "significantly improved"?
- Is the conclusion in the Abstract strictly bounded by the primary outcome?

### Introduction
- Concise (typically 3 to 5 paragraphs for biomedical/science journals).
- Clearly defines what is known, the exact knowledge gap or clinical uncertainty, and the pre-specified primary research question or hypothesis.
- Does not turn into an unfocused mini-review or prematurely report results.

### Methods (Reproducibility Test)
- **Study Design & Setting:** Exact dates, sites, inclusion/exclusion criteria, and recruitment mechanism.
- **Outcomes & Exposures:** Primary outcome clearly distinguished from secondary and exploratory outcomes. Exact measurement instruments, thresholds, and operational definitions provided.
- **Sample Size & Power:** A priori power calculation (or explicit precision/feasibility justification for observational studies) stating alpha, power, expected effect size, and attrition allowance.
- **Statistical Analysis:** Every statistical test matches data distribution and pairing/clustering structure. Assumptions checked (normality, proportional hazards, collinearity, independence). Missing data mechanism and handling (multiple imputation, complete-case sensitivity) stated. Software and exact version cited.
- **Confounding & Bias:** Confounders selected via domain knowledge / DAGs (not blind univariate p-value screening alone). Sensitivity analyses included to test robustness.

### Results
- **Participant / Sample Flow:** Exact numbers screened, excluded (with reasons), enrolled, lost to follow-up, and analyzed (flow diagram where appropriate).
- **Baseline Table (Table 1):** Clear demographic/baseline characteristics by group. Note: for RCTs, major journals (Lancet, BMJ, NEJM) discourage p-values in Table 1 because baseline differences are by definition due to chance.
- **Primary Outcome First:** Report primary outcome before secondary/subgroup analyses. Always pair relative measures (RR, OR, HR) with absolute measures (risk difference, NNT, incidence rates).
- **Precision Over P-Values Alone:** Report point estimates with 95% CIs and exact p-values (e.g., `p = 0.023`, not `p < 0.05` or `NS`, except `p < 0.001`).
- **No Interpretation in Results:** Keep speculation and literature comparison for the Discussion.

### Discussion & Conclusion
- **Paragraph 1:** Direct answer to the primary research question summarizing the main finding (without repeating every number).
- **Comparison with Literature:** Explain agreements and discrepancies with prior studies (differences in population, methods, definitions, or sample size).
- **Mechanisms / Implications:** Plausible biological, clinical, or theoretical interpretation proportional to the evidence.
- **Honest Limitations:** Address specific threats to internal validity (selection bias, information bias, residual confounding) and external validity (generalizability), including likely direction of bias.
- **Conclusion:** Tight, evidence-locked take-home message. No unwarranted policy directives or hype.

## 3. Fatal Flaws Specific to Original Research
- Outcome switching (primary outcome in paper differs from registered protocol without disclosure).
- Causal language ("proves", "causes", "reduces risk") used on cross-sectional or unadjusted observational data.
- Severe immortal time bias, collider bias, or reverse causality left unaddressed.
- Pseudoreplication (treating repeated measures or clustered observations as independent).
- Undisclosed missing data (tables sum to fewer observations than stated N without explanation).
