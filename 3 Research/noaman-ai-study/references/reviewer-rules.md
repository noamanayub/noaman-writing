# AI, Machine Learning, Deep Learning, and LLM Study Reviewer Rules

Applies to ML/DL/LLM methodology papers (NeurIPS, ICML, ICLR, CVPR, ACL, IEEE TPAMI, Nature Machine Intelligence) and clinical/applied AI papers (Nature Medicine, Lancet Digital Health, JAMIA, Radiology: AI).

## 1. Mandatory Reporting Standards
- **Clinical Prediction / AI Models:** TRIPOD+AI (2024) and PROBAST+AI.
- **Medical Imaging AI:** CLAIM (Checklist for Artificial Intelligence in Medical Imaging).
- **Clinical Trials of AI Interventions:** CONSORT-AI / SPIRIT-AI.
- **ML Conference / Technical Papers:** NeurIPS / ICML / ICLR Reproducibility Checklist and Model Cards / Datasheets for Datasets.

## 2. The Data Leakage & Split Integrity Audit (Highest Priority)
Reviewers reject more AI papers for data leakage than almost any other defect. Check every one:
- **Patient / Group-Level Splitting:** Are splits strictly grouped by patient, subject, hospital, or document ID? Splitting at the image/slice/row level when one patient has multiple records causes catastrophic leakage.
- **Preprocessing Inside Fold:** Were normalization, scaling, imputation, feature selection, SMOTE/oversampling, and hyperparameter tuning fit ONLY on the training fold and then applied to validation/test folds? Fitting scalers or SMOTE before splitting is a FATAL flaw.
- **Temporal Leakage:** For time-series or longitudinal data, is the test set strictly from a later time period than training? Are future features (e.g., discharge diagnosis predicting admission risk) excluded?
- **Test Set Contamination:** Was the test set touched during model selection or prompt engineering? For LLMs, address benchmark contamination risk.
- **External Validation:** For clinical/applied AI, internal cross-validation alone is rarely sufficient for top journals; check for temporal or external multi-site validation (or explicitly downgrade generalizability claims).

## 3. Baselines, Ablations, and Fair Comparison
- **Strong, Modern Baselines:** Compare against current state-of-the-art methods AND simple strong baselines (e.g., regularized logistic regression / XGBoost for tabular data; standard zero-shot/few-shot frontier models for LLM tasks). Do not beat strawman or outdated baselines.
- **Fair Compute & Tuning Budget:** Give baselines comparable hyperparameter tuning, prompt optimization, and preprocessing. Copying baseline scores from other papers with different splits or hardware is a MAJOR flaw unless explicitly flagged and verified.
- **Ablation Studies:** Every proposed architectural module, loss term, or prompt component must be ablated (removed or replaced one at a time) to prove it actually contributes to the gain.
- **Statistical Uncertainty:** Report mean and standard deviation (or 95% CI via bootstrap / multiple random seeds, typically 3 to 5+ seeds) and formal significance tests (e.g., DeLong test for AUROC, McNemar test, paired bootstrap) rather than single-run point estimates.

## 4. Evaluation Metrics & Clinical/Practical Utility
- **Class Imbalance Traps:** Never rely on Accuracy alone for imbalanced data. Report AUROC, AUPRC (PR-AUC), F1, sensitivity/specificity at clinically justified thresholds, and confusion matrices.
- **Calibration (Mandatory for Clinical AI):** Discrimination (AUROC) is not enough. Report calibration curves, Brier score, or Expected Calibration Error (ECE).
- **Clinical Utility:** Where relevant, include Decision Curve Analysis (DCA) to show net benefit over "treat all" and "treat none".
- **Subgroup Fairness & Error Analysis:** Evaluate performance across age, sex, race/ethnicity, site, or edge-case subgroups. Include qualitative error analysis showing *when and why* the model fails.
- **LLM-Specific Checks:** State exact model version/checkpoint, temperature, decoding parameters, exact system/user prompts (in appendix), evaluation rubric, judge bias mitigation (if using LLM-as-a-judge, validate against human annotators with Cohen's kappa or ICC), latency, and token/compute cost.

## 5. Reproducibility & Artifacts
- Exact software stack (Python, PyTorch/TensorFlow/scikit-learn versions), hardware (GPU type, training hours), random seeds, and hyperparameter search spaces reported.
- Public code repository and trained weights (or clear explanation of access restrictions for clinical models).
- Dataset provenance, licensing, consent, and exclusion counts fully documented.
