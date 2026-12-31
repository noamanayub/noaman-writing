# Systematic Review and Meta-Analysis Reviewer Rules

Applies to systematic reviews and meta-analyses targeting top medical, public health, psychology, and scientific journals under **PRISMA 2020**, **Cochrane Handbook**, **AMSTAR 2**, and **GRADE** standards.

## 1. Mandatory Protocol & Methodological Foundations
- **Prospective Registration:** Registered a priori in PROSPERO, OSF, Cochrane, or INPLASY. All post-hoc protocol deviations (added outcomes, changed eligibility, unplanned subgroups) must be transparently disclosed.
- **Structured Research Question:** Explicit PICO / PECO / PIRD framework matching inclusion/exclusion criteria 1-to-1.
- **Comprehensive Multi-Database Search:** At least 2 to 3 major bibliographic databases (e.g., PubMed/MEDLINE, Embase, Cochrane CENTRAL, Web of Science, Scopus, PsycINFO) plus reference list hand-searching and trial registries where appropriate. Full exact Boolean search strings for EVERY database must be provided (typically in Supplement).
- **No Arbitrary Date Limits:** Per Cochrane Handbook (4.4.5), do not impose arbitrary date cutoffs unless justified by a real substantive reason (e.g., year a drug/device was approved or diagnostic criteria changed).
- **Search Currency:** Last search date must be recent (many top journals require search within 6 to 12 months of submission).

## 2. Screening, Extraction, and Risk of Bias (AMSTAR 2 Critical Domains)
AMSTAR 2 has seven critical items: protocol before the review, thorough search, list of excluded studies with reasons, risk of bias, suitable pooling method, risk of bias used in the interpretation, and publication bias. One critical flaw makes confidence "Low", more than one "Critically low". Check these too:
1. **Dual Independent Screening:** At least two reviewers independently screen titles/abstracts AND full texts, with documented conflict resolution (inter-rater reliability such as Cohen's kappa reported where helpful).
2. **List of Excluded Full-Text Studies:** Provide reasons for excluding studies at full-text review and give the full list of those articles in a supplement (critical item).
3. **Dual Data Extraction:** Independent extraction (or verified extraction) with clear rules for handling missing data (e.g., contacting authors, validated conversions from median/IQR to mean/SD).
4. **Validated Risk of Bias (RoB) Tool Matched to Study Design:**
   - RCTs: **Cochrane RoB 2** (domain-level, outcome-specific).
   - Non-randomized interventions: **ROBINS-I**.
   - Observational cohort/case-control: **Newcastle-Ottawa Scale (NOS)** or **JBI** checklists.
   - Diagnostic accuracy: **QUADAS-2**.
   - Prediction models: **PROBAST / PROBAST+AI**.
   - Never apply a single mismatched checklist to mixed designs.

## 3. Meta-Analysis Statistical Rigor
- **Clinical & Methodological Combinability:** Do NOT pool apples and oranges (radically different populations, interventions, or outcomes) just to produce a forest plot. When clinical heterogeneity is extreme, perform structured synthesis without meta-analysis (SWiM guideline).
- **Model Choice:** Justify random-effects (e.g., DerSimonian-Laird, REML with Hartung-Knapp-Sidik-Jonkman adjustment) vs fixed-effect model a priori, NOT based purely on an I-squared cutoff.
- **Heterogeneity Quantification & Exploration:** Report `I^2`, `tau^2`, Cochrane's `Q` p-value, and **95% Prediction Interval** (increasingly expected by BMJ, Lancet, Cochrane). Explore high heterogeneity (`I^2 > 50%`) via pre-specified subgroup analyses, meta-regression, or sensitivity analyses.
- **Unit-of-Analysis & Double-Counting Errors:** Check for shared control arms in multi-arm trials (must split control N or use network meta-analysis), overlapping cohorts from the same registry/hospital, and cluster-RCT adjustments.
- **Sensitivity Analyses:** Leave-one-out analysis, excluding high-risk-of-bias studies, and comparing effect measures.
- **Small-Study Effects / Publication Bias:** Funnel plot and Egger's/Begg's/Peters' test ONLY when >= 10 studies are pooled (running Egger's test on 4 studies is a classic statistical mistake).
- **Forest Plot Quality:** Clear study labels, raw events/N (or mean/SD/N), study weights, individual and pooled effect sizes with 95% CIs, line of no effect, and axis labels indicating which side favors intervention vs control.

## 4. Certainty of Evidence (GRADE)
- Assess certainty of evidence per outcome (High, Moderate, Low, Very Low) across the 5 GRADE domains: Risk of Bias, Inconsistency, Indirectness, Imprecision, and Publication Bias (plus upgrading criteria for observational studies).
- Present a **Summary of Findings (SoF) table** showing both relative and absolute effects.
- Conclusions must reflect GRADE certainty (e.g., "Low-certainty evidence suggests..." rather than definitive causal claims).

## 5. Fatal Flaws Specific to Systematic Reviews & Meta-Analyses
- Pooling overlapping patient cohorts from duplicate publications (inflates precision and distorts effect size).
- Mixing odds ratios, risk ratios, and hazard ratios in the same pooled estimate without valid conversion.
- Confusing standard error (SE) with standard deviation (SD) when extracting continuous outcomes (causes wildly inflated standardized mean differences).
- Omitting Risk of Bias assessment or failing to integrate RoB into the interpretation of results.
- Reporting PRISMA flow numbers that do not add up mathematically (`identified - duplicates = screened`; `screened - excluded = sought`; `sought - not retrieved = assessed`; `assessed - excluded = included reports`; studies are counted separately, because one study can have several reports).
