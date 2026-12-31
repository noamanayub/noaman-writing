---
name: noaman-ai-study
description: Plan, check and report a machine learning, deep learning or LLM study, including data leakage, baselines, outside testing and fairness. Use for AI model papers, medical image classification, prediction models, and evaluations of ChatGPT-style models.
argument-hint: "[task and data]"
---

# AI study

Task: $ARGUMENTS

Read `${CLAUDE_SKILL_DIR}/../noaman-research-writing/references/rules.md` and `references/reviewer-rules.md` inside this skill folder first. Checklist: TRIPOD+AI for prediction, TRIPOD-LLM for language models, CLAIM for medical images.

Reviewers reject AI papers mostly for one reason: the test result is not believable. Everything below protects that number.

## 1. The question

Who would use this, at what moment, instead of what? Search for the best published result on the same data, and note how that study split it.

## 2. The data

- Source, version, licence, dates, how people were chosen, who made the labels and how well they agreed.
- Count patients, lesions and images separately.
- Class balance, missing data, and skin tone, sex and age where they matter.

## 3. Leakage check, before training

- Split by **patient** (or lesion), never by image. Several photos of one lesion on both sides makes a model look brilliant.
- Split first. Then fit scaling, feature selection, oversampling and augmentation on the training part only.
- Public image sets share pictures. Look for duplicates across sets.
- Choose the model and threshold on validation data. Open the test set once.

## 4. Fair comparison

- A simple baseline, such as logistic regression or a standard pretrained network, and the strongest published method, all on the same split with the same tuning effort.
- An ablation that removes each new part, to show it earns its place.

## 5. Results that hold up

- AUROC, plus precision-recall when classes are unbalanced. Sensitivity and specificity at a threshold set in advance. Accuracy alone misleads.
- 95% CI from resampling patients, and several random seeds.
- Calibration: do 80% predictions come true 80% of the time?
- **Outside test data** from another hospital, camera or country. Without it, say the result is internal only.
- Results for each subgroup, with its size.
- Look at the errors. Heat maps are illustrations, not proof of reasoning.

## 6. For language models

Exact model name and date, full prompts, settings, number of runs and how much answers varied, whether test questions could be in the training data, and human raters who did not know which answer came from the model, with their agreement.

## 7. Claims

Write "scored higher on this test set". Do not write "outperforms doctors" unless doctors did the same task on the same cases. Never write "ready for clinical use" from past data alone.

## 8. Share

Code, split files, weights if allowed, package versions, seeds, hardware. If data cannot be shared, say who can ask for it and how.

Show the outline to the user, then `/noaman-writeup`.
