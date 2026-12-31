---
name: noaman-case-report
description: Plan and write a case report or small case series by the CARE checklist, with consent, timeline, removal of patient identity and a table of earlier cases. Use when the user wants to publish an unusual patient.
argument-hint: "[short description without patient identity]"
---

# Case report

Case: $ARGUMENTS

Read `${CLAUDE_SKILL_DIR}/../noaman-research-writing/references/rules.md` and `references/reviewer-rules.md` inside this skill folder first. Checklist: CARE.

## 1. Consent and identity first

- Written consent from the patient, or the family if the patient died or cannot consent. Many journals have their own form. Without consent, stop.
- Work only with details that cannot identify the person. No name, initials, record number, exact dates, small town or rare job. Write "day 0, day 3" for dates.
- Photos: only what is needed, no face or tattoo, and remove the hidden data in the file. Do not load patient photos into an AI tool.

If the user pastes something that identifies the patient, say so and ask for a clean version.

## 2. Is it worth reporting?

Search with no date limit: `'("case report" OR "case series") AND <condition> AND <the unusual part>'`. Count the earlier cases.

Good reasons: a new link or side effect, an unusual form of a common disease, a mistake others can avoid, a treatment that worked or failed in an unexpected way. "Rare" alone is weak. Write the lesson in one sentence. If that sentence is not useful to another doctor, tell the user.

## 3. Build the facts

1. Timeline: day, event, finding, decision
2. Test results with units and normal ranges
3. What else it could have been, and why each was ruled out
4. Treatment: drug, dose, route, length, changes
5. Follow-up: how long, outcome, side effects
6. The patient's own view, if they agree

Mark each gap with `[CHECK]`. Never fill in a result.

## 4. Table of earlier cases

From the search: author and year, age and sex, presentation, diagnosis, treatment, outcome, DOI. Then say what is the same and different in this case.

## 5. Write

1. Title with the words "case report"
2. Abstract: why it matters, findings, treatment, outcome, lesson
3. Introduction: one or two paragraphs
4. The case, in time order, facts only
5. Discussion: how it fits earlier cases, other explanations, limits
6. The lesson, sized to one patient
7. Consent statement, patient's view

One patient cannot prove a cause or show that a treatment works. For a suspected drug reaction, give the Naranjo score and how it was reached.

Then run `/noaman-citations` and `/noaman-journal`. Many journals do not take case reports, so choose the journal early.
