---
name: noaman-systematic-review
description: Run a systematic review by PRISMA 2020. Protocol, registration, full search, two-reviewer screening, extraction, risk of bias, certainty and flow diagram. Use for a systematic review, PRISMA or PROSPERO work, and before any meta-analysis.
argument-hint: "[question]"
---

# Systematic review

Question: $ARGUMENTS

Read `${CLAUDE_SKILL_DIR}/../noaman-research-writing/references/rules.md`, `reporting-guidelines.md` beside it, and `references/reviewer-rules.md` inside this skill folder first.

The value of a systematic review is that another team could repeat it and get the same studies. So every rule is fixed before results are seen, and every number can be traced.

## 1. Question

- Treatment: people, intervention, comparison, outcome (PICO)
- Exposure: people, exposure, comparison, outcome (PECO)

If the question is "what has been studied?", use `/noaman-scoping-review`.

## 2. Has it been done?

Look for reviews and registered protocols on the same question: PubMed, Cochrane, PROSPERO, OSF. If a good recent one exists, narrow the question or plan an update and say why.

## 3. Protocol before searching

Write `research/protocol.md`: question, who and what counts, outcomes, study designs, databases, screening, extraction, risk-of-bias tool, how results will be combined, subgroups, certainty. Register it on PROSPERO before screening starts. The user submits the registration. Any later change is reported as a change.

## 4. Search

- At least two databases, better three. `/noaman-search` covers PubMed, Europe PMC, OpenAlex and arXiv. Ask the user to export Embase, Scopus or Web of Science as RIS.
- Add trial registers and the reference lists of included studies.
- **No date or language limit** unless the protocol gives a reason that comes from the question. The usual 3 to 5 year window does not apply here, because an arbitrary cut can change the result.
- Keep the full query, date and hits for every database.

## 5. Screen with two independent reviewers

Read `${CLAUDE_SKILL_DIR}/../sr-screener/SKILL.md` and follow it. It turns the protocol into rules, runs two blinded AI reviewers with a third for conflicts, removes duplicates, and keeps the PRISMA counts. Start with its `protocol` and `pilot` modes.

The AI reviewers help. People confirm the final list, and every full-text exclusion has one reason.

## 6. Extract

One table, columns fixed in advance: study, country, design, people, numbers in each group, exposure or treatment, comparison, outcome, time point, effect with 95% CI, funding. Extract the main outcome twice and compare. Several reports of one study count as one study.

## 7. Risk of bias

Use the tool for the design. Judge each domain and quote the text behind it. Do not add the domains into a score.

## 8. Combine

- Comparable studies with usable numbers: `/noaman-meta-analysis`
- Otherwise: a structured summary by outcome (SWiM). Show direction and size of effect. Do not count how many studies were significant, because that ignores their size.

Rate certainty for each main outcome with GRADE.

## 9. Report

- PRISMA 2020 flow diagram. The numbers must add up: found, minus duplicates, minus excluded, minus reports you could not get, equals included reports. Count studies separately, because one study can have several reports.
- Table of studies, risk-of-bias figure, list of excluded full texts with reasons.
- If AI helped screen or extract, name the tool, version, stage, and how people checked it.
- Fill in the PRISMA 2020 checklist.

Show the outline to the user, then `/noaman-writeup`.
