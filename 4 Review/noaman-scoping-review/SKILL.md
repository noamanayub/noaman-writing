---
name: noaman-scoping-review
description: Plan and write a scoping review that maps what has been studied on a broad topic, by PRISMA-ScR, with an evidence map that shows the empty areas. Use for scoping reviews, mapping reviews and "what is known about" questions.
argument-hint: "[broad topic]"
---

# Scoping review

Topic: $ARGUMENTS

Read `../noaman-research-writing/references/rules.md`, `../noaman-research-writing/references/REVIEW.md`, and `references/reviewer-rules.md` inside this skill folder first. Checklist: PRISMA-ScR, 20 items plus 2 optional ones.

## 1. Is it the right type?

A scoping review answers "what exists?": which people, methods and outcomes were studied, how terms are defined, where nothing was done. If the user wants to know whether something works or how strong a link is, use `/noaman-systematic-review`.

## 2. Question

People, concept, context (PCC). Then two to four sub-questions, such as "which designs were used?" and "which outcomes were measured?".

## 3. Protocol

Write `research/protocol.md` and register it on OSF before screening. PROSPERO does not accept scoping reviews.

## 4. Search

As wide as the question: at least two databases, preprints, reports, reference lists. No date limit without a reason from the topic, such as the year a technology appeared. Keep the full query, date and hits. Use `/noaman-search`.

## 5. Select

Two reviewers. Try the rules on 25 records first, compare, and fix unclear rules. For many records follow `${CLAUDE_SKILL_DIR}/../sr-screener/SKILL.md`. People confirm the final list.

## 6. Chart the data

One table: study, year, country, design, people, concept, method, outcomes, main point. Two people test it on 5 papers. The form may change as you learn. Report the change.

Judging study quality is optional. If you skip it, say so, and do not recommend a treatment or practice from the results.

## 7. Map

- Counts by year, country and design
- Groups by theme, with what each group covers
- **An evidence map:** rows are one idea, such as the population, columns another, such as the method, and each cell shows the number of studies. The empty cells are the finding.

Counting studies shows where work was done. It does not show what is true.

## 8. Write

Flow diagram, table of studies, map, then gaps that lead to a real next step: a question ready for a systematic review, or a study worth doing. Fill in the PRISMA-ScR checklist. Show the outline to the user, then `/noaman-writeup`.
