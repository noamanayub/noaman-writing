# Meta-Analysis Statistical & Methodological Reviewer Rules

Applies to quantitative evidence pooling (pairwise, prevalence/proportion, and continuous/ratio meta-analyses) under **Cochrane Handbook (Chapter 10)**, **PRISMA 2020**, and **GRADE** standards. (For search, screening, protocol, and Risk of Bias rules, see `../noaman-systematic-review/references/reviewer-rules.md`.)

## 1. Pre-Pooling Gates (Fatal If Skipped)
- **Systematic Review Foundation:** Pooling a convenience set of papers without a registered protocol, systematic search, and excluded-study log produces a precise wrong answer.
- **Clinical & Methodological Combinability:** Do NOT pool radically different populations, interventions, comparators, outcomes, or time points just to draw a forest plot. When clinical heterogeneity is extreme, use structured synthesis without meta-analysis (SWiM) instead.

## 2. Data Extraction & Effect-Size Integrity
- **SE vs SD Trap (Classic Fatal Error):** Check continuous outcomes carefully. Confusing standard error (SE) with standard deviation (SD) produces impossibly narrow spreads and wildly inflated standardized mean differences (SMD).
- **No Effect-Measure Mixing:** Never pool odds ratios (OR), risk ratios (RR), and hazard ratios (HR) together, and never mix unadjusted (crude) estimates with multivariable-adjusted estimates in the same pooled estimate.
- **Unit-of-Analysis & Double-Counting Traps:**
  - Never include overlapping patient cohorts from duplicate publications of the same registry or hospital.
  - For multi-arm trials sharing one control group, split the shared control group N (or use network meta-analysis) so control participants are not counted twice.
  - For cluster-randomized trials, verify adjustment for intracluster correlation (ICC).
- **Median/IQR Conversions:** State the exact validated formula used (e.g., Wan et al. / Luo et al.) when converting medians and IQRs to means and SDs, and run a sensitivity analysis excluding skewed/converted studies.

## 3. Statistical Modeling & Heterogeneity
- **A Priori Model Choice:** Select random-effects vs fixed-effect a priori based on expected clinical/methodological diversity, NEVER by inspecting `I^2` or the Q-test p-value after running the model.
- **Recommended Estimator:** Random-effects with **REML** for `tau^2` and **Hartung-Knapp-Sidik-Jonkman (HKSJ)** confidence interval adjustment (when `tau^2 > 0` and k > 2). For rare events with many zero cells, use Mantel-Haenszel, Peto OR, or generalized linear mixed models (GLMM / binomial-normal) rather than naive continuity corrections.
- **Complete Heterogeneity Reporting:** Report `I^2`, `tau^2`, Cochrane's `Q` p-value, AND the **95% Prediction Interval** (which shows where the true effect in a new study is likely to fall). Note that `I^2` increases mechanically with study sample size and is not a standalone measure of absolute heterogeneity.
- **Exploring Heterogeneity:** Pre-specified subgroup analyses (judged by the formal test for subgroup differences, NOT by checking whether one subgroup is `p < 0.05` and the other is `p > 0.05`) and meta-regression (only when >= 10 studies per covariate).

## 4. Sensitivity, Small-Study Effects, and Presentation
- **Sensitivity Analyses:** Leave-one-out influence analysis (flag in Abstract if one study flips the conclusion), excluding high-risk-of-bias studies, and alternative effect measures or estimators.
- **Publication Bias / Small-Study Effects:** Funnel plot and Egger's / Peters' / Harbord's test ONLY when **k >= 10** studies are pooled. Running Egger's test on < 10 studies is underpowered and invalid. Remember funnel asymmetry reflects small-study effects broadly, not solely publication bias.
- **Forest Plot Quality:** Clearly display study labels, raw counts (`events/N`) or `mean/SD/N`, weights, individual and pooled estimates with 95% CIs, prediction interval, line of no effect, and explicit axis labels ("Favors Intervention" vs "Favors Control").
- **GRADE & Absolute Effects:** Pair pooled relative ratios with absolute risk differences (e.g., "12 fewer deaths per 1,000, 95% CI ...") in a Summary of Findings (SoF) table, and calibrate conclusions to GRADE certainty.
