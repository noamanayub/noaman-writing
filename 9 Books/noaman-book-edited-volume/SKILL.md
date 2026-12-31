---
name: noaman-book-edited-volume
description: Plan, structure, and audit an edited academic volume or scholarly handbook so it reads as a unified book rather than a loose collection of essays. Use when proposing or editing a multi-contributor academic book.
argument-hint: "[volume theme or proposal]"
---

# Edited volume or scholarly handbook

Volume: use the user's theme or proposal path.

Read `../noaman-research-writing/references/rules.md`, `publisher-standards.md`, `BOOKS.md`, and `references/reviewer-rules.md` inside this skill folder first.

## 1. Conceptual unity and architecture
Define the sharp overarching question or framework that binds every part and chapter together. Reject loose conference-proceedings structures. Verify zero glaring topical gaps and zero redundant chapters.

## 2. Competing titles and contributor tracker
- Create `research/competing_titles.csv` (`title, author, publisher, year, audience, strengths, gaps, how_this_book_differs`) covering 3 to 6 comparable handbooks or edited volumes.
- Create `research/contributors.csv` (`chapter_num, part, chapter_title, contributor_name, affiliation, country, status_confirmed_or_invited, original_or_reprint, target_words`). Flag if original content is under 80% or if contributors are overly concentrated in one institution.

## 3. Chapter outline and editorial framing
Write `research/chapter_outline.md` with:
- Substantive Editorial Introduction (intellectual agenda, shared terminology, how chapters speak to one another)
- Logical parts (e.g., Foundations, Methods, Applications, Future Directions) with 200 to 500 word chapter abstracts
- Substantive Editorial Conclusion synthesizing cross-cutting tensions and future trajectories
- Unified contributor style sheet (word budget, heading hierarchy, cross-referencing rules, peer-review plan).

## 4. Proposal, permissions, and audit
- Write `research/book_proposal.md` and `research/permissions_log.csv` (`item, chapter, source, rights_holder, status, cost_note`).
- Show `research/chapter_outline.md` to the user, then use `/noaman-writeup` for editorial chapters, `/noaman-citations` for reference consistency, `/noaman-humanize` for uniform editorial voice, `/noaman-latex-format` (using `biblatex` for per-chapter or volume bibliographies), and `/noaman-peer-review` against `references/reviewer-rules.md`.
