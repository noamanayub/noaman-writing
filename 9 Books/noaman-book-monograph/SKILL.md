---
name: noaman-book-monograph
description: Plan, draft, de-dissertationize, and audit an academic monograph for university presses and STM publishers (OUP, CUP, MIT Press, Springer, Routledge). Use when writing a scholarly monograph or turning a dissertation into a book.
argument-hint: "[book topic or manuscript]"
---

# Academic monograph

Book: use the user's topic or manuscript path.

Read `../noaman-research-writing/references/rules.md`, `publisher-standards.md`, `BOOKS.md`, and `references/reviewer-rules.md` inside this skill folder first.

## 1. Book-sized thesis test
Confirm the central argument genuinely requires a full monograph (60,000 to 100,000+ words) rather than 1 to 2 journal articles. State the core thesis in 2 sentences and the target press/series.

## 2. Competing titles and audience
Create `research/competing_titles.csv` with columns: `title, author, publisher, year, audience, strengths, gaps, how_this_book_differs` (3 to 6 recent comparable books). Define primary and secondary international readership clearly.

## 3. Chapter arc and de-dissertationizing
Write `research/chapter_outline.md`:
- Introduction chapter (central question, thesis, positioning against scholarship, chapter roadmap)
- Progressive body chapters (200 to 500 word abstract, core evidence/method, estimated word count, figures/tables per chapter)
- Conclusion chapter (cross-disciplinary synthesis and future directions)
- If converting a PhD thesis: explicitly list committee-facing sections to cut or rewrite for an international scholarly audience.

## 4. Proposal, permissions, and sample chapters
- Write `research/book_proposal.md` (elevator pitch, rationale, list fit, audience, competing titles, chapter abstracts, author credentials, word/figure specs, realistic delivery schedule).
- Track every third-party figure, table, or reused chapter in `research/permissions_log.csv` (`item, chapter, source, rights_holder, status, cost_note`).

## 5. Draft, audit, and format
Show `research/chapter_outline.md` to the user for approval, then draft sample chapters with `/noaman-writeup`, verify references with `/noaman-citations`, polish prose with `/noaman-humanize`, format with `/noaman-latex-format` (using `biblatex` for monographs/books), and audit against `references/reviewer-rules.md` via `/noaman-peer-review`.
