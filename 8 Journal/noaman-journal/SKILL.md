---
name: noaman-journal
description: Choose a journal, check that it is trustworthy, format the paper to its rules, and prepare the cover letter, statements and submission checklist. Use when the user asks where to publish, about journal requirements or fees, or wants a paper ready to submit.
argument-hint: "[manuscript or topic] [journal name]"
---

# Journal choice and submission

Paper or journal: $ARGUMENTS

Read `${CLAUDE_SKILL_DIR}/../noaman-research-writing/references/rules.md`, `publisher-standards.md`, and `ethics-integrity-reproducibility.md` beside it first. Screen the manuscript against the 10 desk-rejection triggers before finalizing submission.

## 1. Find journals that already publish this

`python "${CLAUDE_SKILL_DIR}/../noaman-research-writing/scripts/litkit.py" journals '<topic query>' --years 3 --out research/journals.csv`

Add the journals that appear most in the paper's own reference list. If a journal is named already, go to step 3.

## 2. Compare five, recommend three

Open each journal's own site. For each: scope, does it take this paper type, a similar paper from the last 2 years, indexing (PubMed, Scopus, Web of Science: check in the index itself), fee and discounts, time to first decision, word and figure limits, preprint and AI rules.

Give the user one ambitious choice, one realistic, one safe, with the reason. Impact numbers must come from the source and year you name.

**Leave out a journal that shows warning signs:** promises acceptance or a decision in days, hides the fee, has fake or missing editors, claims an index it is not in, covers every subject, or sends flattering emails. Look it up in DOAJ, check COPE membership, and use thinkchecksubmit.org.

**Decision for the user:** which journal.

## 3. Read the guide for authors, today

Guides change, so work from the live page and note the date. Save in `research/journal.md`: article type, word limits for abstract and text, headings, reference style, table and figure rules and resolution, files wanted, statements, checklist.

If the page cannot be opened, ask the user to paste it. Do not fill it in from memory.

## 4. Fit the paper

Go through every rule: met, fixed, or needs the user. Cut words by removing repetition, not limits or methods. If the journal accepts or requires LaTeX, run `/noaman-latex-format` to generate the modular LaTeX package (`main.tex`, `sections/`, `tables/`, `figures/`, `references.bib`, `appendix.tex`, `supplementary.tex`, and separate anonymized `title_page.tex` / `highlights.tex`).

Statements most journals want. Fill in only what the user confirms, never guess:
- Ethics approval or exemption
- Funding, and the funder's role
- Conflicts of interest for every author
- Data and code availability
- Who did what (CRediT)
- AI use: tool, version, what for (from `project.md`)
- Reporting checklist with page numbers
- Trial or protocol registration

## 5. Cover letter

`research/cover_letter.md`, under one page: what was asked, the main finding in one sentence, why this journal's readers need it, that it is original and not under review elsewhere, that all authors agree, AI use. No flattery, and no "novel" or "groundbreaking".

## 6. Last check

- [ ] `/noaman-citations` run after the last edit, no fake or retracted reference
- [ ] Numbers match across abstract, text, tables and figures
- [ ] University or journal similarity check done by the user
- [ ] No `[CHECK]` left
- [ ] Figures at the asked size, permission for any reused figure
- [ ] Every author has read and approved the final version

The user submits. Never submit, sign or accept terms for them.

If it is rejected, read the reasons, fix what is fair, and go to the next journal on the list with its own formatting.
