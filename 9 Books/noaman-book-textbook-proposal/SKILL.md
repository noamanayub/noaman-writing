---
name: noaman-book-textbook-proposal
description: Plan, structure, and audit an academic textbook, practical reference guide, or formal book proposal for major publishers (Springer, Elsevier, Wiley, OUP, CUP, CRC Press). Use when drafting a book proposal, sample chapter, or textbook curriculum.
argument-hint: "[book title or proposal]"
---

# Textbook, reference guide, or book proposal

Book: use the user's book title, course, or proposal path.

Read `../noaman-research-writing/references/rules.md`, `publisher-standards.md`, `BOOKS.md`, and `references/reviewer-rules.md` inside this skill folder first.

## 1. Audience, course adoption, and competing titles
- Define exact primary/secondary audience (never write "for everyone"). For textbooks, list specific course titles, degree levels, semester length (1 vs 2 semesters), and prerequisites.
- Create `research/competing_titles.csv` (`title, author, publisher, year, audience, strengths, gaps, how_this_book_differs`) with 3 to 6 competing textbooks or reference guides.

## 2. Pedagogical architecture and chapter outline
Write `research/chapter_outline.md`:
- Progressive scaffolding from foundational concepts to advanced applications (no unexplained difficulty jumps).
- Per-chapter 200 to 500 word abstract, learning objectives, worked examples, case studies, summary boxes, graded end-of-chapter exercises, estimated words, and figure/table counts.
- Companion ancillaries plan (datasets, reproducible code notebooks, lecture slides, instructor solutions manual).

## 3. Seven-pillar publisher proposal and permissions
- Write `research/book_proposal.md` covering all 7 publisher pillars (Title/Pitch, Aims/List Fit, Audience & Course Adoption, Competing Titles, Detailed TOC & Chapter Abstracts, Sample Chapters plan, Author Credentials / Technical Specs / Realistic Schedule).
- Track all third-party figures/tables in `research/permissions_log.csv` (`item, chapter, source, rights_holder, status, cost_note`).

## 4. Draft sample chapters, verify, and audit
Show `research/chapter_outline.md` to the user, then draft 1 to 2 polished sample chapters with `/noaman-writeup`, verify references with `/noaman-citations`, polish clarity with `/noaman-humanize`, format with `/noaman-latex-format` (if LaTeX/STM textbook), and audit against `references/reviewer-rules.md` via `/noaman-peer-review`.
