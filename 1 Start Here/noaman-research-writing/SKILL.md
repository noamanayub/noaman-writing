---
name: noaman-research-writing
description: Noaman's Writing. Start here for any research paper. Picks the paper type, lists the /noaman- commands, runs the whole path from topic to journal, or says what to do next. Use when the user wants to write or continue a paper or asks which research command to use.
argument-hint: "[help | new TOPIC | full TOPIC | next]"
---

# Noaman's Writing

Request: $ARGUMENTS

Read `references/rules.md` inside this skill folder (`${CLAUDE_SKILL_DIR}/references/rules.md` in Claude Code) before anything else. Load the other reference files (`publisher-standards.md`, `writing-quality-and-mistakes.md`, `ethics-integrity-reproducibility.md`, `scientific-interpretation-and-thinking.md`, `ai-prompt-engineering-and-philosophy.md`, `WIKIPEDIA-AI-RULES.md`) on demand when their stage runs, not for `help`.

## What to do

**Always plan first and ask at every step (from `rules.md` §0):** Before executing any command (`new`, `full`, `next`, or any individual `/noaman-*` skill), present a short step-by-step plan, ask clarifying questions to lock down the user's exact goals/inputs, and wait for their answers. After completing EACH step, report the result and ask targeted questions before starting the next step.

| Request | Action |
|---|---|
| empty or `help` | Show the command table below. If `research/project.md` exists, add where the paper stands and ask which step the user wants next. |
| `new TOPIC` | Present the plan, ask clarifying questions (paper type, target journal, KYP, available data/files, citation/LaTeX needs), create `research/project.md` once confirmed, and start Step 1. |
| `full TOPIC` | Present the full-run plan, ask initial setup questions, then run one stage at a time, pausing after EVERY step to show results and ask the user's questions/approval before advancing. |
| `next` | Read `research/project.md`, check which files really exist, say what is done, propose the plan for the next stage, ask any needed questions, and wait for confirmation. |

Each command also works alone, on any paper, in any order. If a stage needs a file that is missing, say which command makes it and offer to run it.

To run a stage, call that skill. If it cannot be called, read `${CLAUDE_SKILL_DIR}/../<name>/SKILL.md` and follow it.

## Commands

| Step | Command | What it does |
|---|---|---|
| Find | `/noaman-topic` | Trending and important topics, last 30 days, ranked |
| | `/noaman-search` | Papers from four databases, last 3 to 5 years, plus landmark papers |
| | `/noaman-gaps` | One agent finds gaps, three agents try to knock them down |
| Plan by type | `/noaman-narrative-review` | Review that groups, compares and draws a taxonomy (SANRA) |
| | `/noaman-scoping-review` | Scoping review and evidence map (PRISMA-ScR) |
| | `/noaman-systematic-review` | Systematic review (PRISMA 2020, AMSTAR 2, PROSPERO) |
| | `/noaman-meta-analysis` | Pooled statistics, forest plot, GRADE |
| | `/noaman-clinical-study` | Own patients, hospital records, cohort/case-control/survey (STROBE) |
| | `/noaman-case-report` | Unusual patient or small case series (CARE) |
| | `/noaman-database-study` | CDC WONDER, NHANES, SEER and similar data (RECORD/STROBE) |
| | `/noaman-ai-study` | Machine learning, deep learning and LLM studies (TRIPOD+AI/CLAIM) |
| | `/noaman-software-article` | JOSS, SoftwareX and similar software papers |
| Books | `/noaman-book-monograph` | Scholarly monograph (OUP, CUP, Springer, MIT Press) |
| | `/noaman-book-edited-volume` | Edited volume or scholarly handbook |
| | `/noaman-book-textbook-proposal` | Textbook, reference guide, or book proposal |
| Write | `/noaman-writeup` | Drafts sections from the evidence |
| | `/noaman-latex-format` | Converts manuscript to modular journal LaTeX (main, sections, appendix, supplement, .bib) |
| Check | `/noaman-citations` | Verifies references, locks existing style, formats APA/MLA/Harvard/Vancouver/IEEE, exports EndNote/Mendeley/Zotero `.ris`/`.bib` |
| | `/noaman-plagiarism` | Finds copied wording and fixes it properly |
| | `/noaman-humanize` | Removes AI-sounding writing, keeps every fact |
| | `/noaman-peer-review` | Review before you submit, and replies to real reviewers |
| Submit | `/noaman-journal` | Picks a journal, formats, cover letter, checklist |

## Which paper type

| You have | Use |
|---|---|
| Many papers and you want to explain a field | narrative review |
| One narrow question, all studies on it wanted | systematic review |
| A finished systematic search and studies with comparable numbers | meta-analysis |
| A broad question: what has been studied at all | scoping review |
| Public health data such as death certificates or surveys | database study |
| A model trained or tested on data, or an LLM evaluated | AI study |
| Your own patients, hospital records or questionnaire | clinical study |
| One unusual patient, or a few | case report |
| A tool or package other researchers can use | software article |
| A book | one of the three book commands |

A meta-analysis is the statistics part of a systematic review, so it always starts there.

## Full run

1. `/noaman-topic` -> **Decision 1: the topic**
2. `/noaman-search`
3. `/noaman-gaps` -> **Decision 2: the gap**
4. The paper-type skill: plan, groups, analysis, tables, figures -> **Decision 3: the outline**
5. `/noaman-writeup`
6. `/noaman-citations`, then `/noaman-plagiarism`, then `/noaman-humanize`
7. `/noaman-peer-review`, fix what holds up, review again. Stop when no major problem is left, or after 3 rounds and report what remains.
8. Optional: `/noaman-latex-format` if the target journal accepts or requires LaTeX (splits main, sections, tables, figures, `references.bib`, appendix, and supplement).
9. `/noaman-journal` -> **Decision 4: the journal and submission**

At EVERY major stage checkpoint (and especially at the four major go/no-go decisions), summarize what was completed, give your recommendation with reasons in a few lines, ask up to 3 to 5 brief questions if needed, and wait for the user's reply before continuing (unless the user explicitly told you to proceed straight to a later stage).

If wording changed after the citation check, run `/noaman-citations` once more before submission.

## project.md

```
# <working title>
Type:            Question:
Target journal:  Citation style:   Word limit:
Done: [ ] topic [ ] search [ ] gaps [ ] plan [ ] draft [ ] citations [ ] plagiarism [ ] humanize [ ] review [ ] latex [ ] journal
Decisions: <date> <what was decided and why>
AI use so far: <tool, what for>
```
