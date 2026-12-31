---
name: noaman-latex-format
description: Convert any manuscript (Markdown, Word, or draft) into clean, modular, submission-ready LaTeX split into separate files (main, sections, tables, figures, references.bib, appendix, supplementary material, anonymized title page, highlights, cover letter) matching major journal styles (Elsevier, Springer Nature, IEEE, ACM, Nature, Lancet, BMJ, arXiv). Use when converting a paper to LaTeX, splitting appendix/supplementary files, or preparing a journal LaTeX package.
argument-hint: "[manuscript file] [journal or publisher style]"
---

# LaTeX conversion and modular journal files

Manuscript and target venue: $ARGUMENTS

Read `${CLAUDE_SKILL_DIR}/../noaman-research-writing/references/rules.md`, `references/journal-latex-templates.md`, and `references/appendix-and-supplementary.md` inside this skill folder first. For bibliography hygiene, also read `${CLAUDE_SKILL_DIR}/../noaman-citations/references/reference-managers.md`.

## 1. Choose the Journal Class and Modular Folder Layout

Never dump an entire manuscript, 10 tables, and a 20-page appendix into one giant unmaintainable `.tex` file unless the journal explicitly demands a single flattened file at final upload (in which case you build modularly first and flatten with `latexpand` at the end).

Create this standard modular structure inside `latex/`:

```text
latex/
├── main.tex                  # Master file: documentclass, preamble, \input{sections/...}, bibliography
├── title_page.tex            # Separate title page (authors, affiliations, ORCID, CRediT, funding, COI) for double-blind journals
├── highlights.tex            # Separate Highlights file (3-5 bullets, <= 85 chars each, required by Elsevier)
├── cover_letter.tex          # Separate Cover Letter
├── references.bib            # Single-source-of-truth verified BibTeX file
├── sections/
│   ├── 00_abstract.tex
│   ├── 01_introduction.tex
│   ├── 02_methods.tex
│   ├── 03_results.tex
│   ├── 04_discussion.tex
│   └── 05_conclusion.tex
├── tables/
│   ├── table1_baseline.tex   # Publication-ready booktabs tables
│   └── table2_main_results.tex
├── figures/                  # Vector PDF/EPS or >= 300 DPI PNG/TIFF
├── appendix.tex              # In-manuscript Appendix (\appendix -> Appendix A, Table A1)
└── supplementary.tex         # Standalone Supplementary Material (S1, Table S1, Figure S1, separate PDF)
```

## 2. Convert Content Cleanly (Zero Broken LaTeX)

- **Preserve Exact Numbers and Citations:** Never alter data values or drop citations during conversion. Map every in-text citation to its verified key in `references.bib` using `\cite{}` (numbered styles) or `\citep{}` / `\citet{}` (author-date styles via `natbib` or `biblatex`).
- **Maintain Existing Reference Style:** If converting an existing article without changing venues, match its exact citation system (numbered vs author-date, bracket vs superscript) via the appropriate `natbib` / `biblatex` option and `.bst` file.
- **Tables:** Always use `booktabs` (`\toprule`, `\midrule`, `\bottomrule`), NEVER vertical lines (`|`) or ugly double horizontal rules (`\hline\hline`). Align decimals with `siunitx` (`S` column) where helpful.
- **Math and Units:** Use `$...$` for inline math, `equation`/`align` for numbered formulas, and `\text{}` for units/subscripts.
- **Escape Special Characters:** Escape `%`, `&`, `_`, `#`, `$` in prose (never inside `\url{}` or `doi` fields). Replace raw straight quotes with proper LaTeX quotes (`` ``text'' ``) and avoid raw Unicode dashes or invisible characters.
- **Pandoc Shortcut (When Starting from Markdown or Word):**
  `pandoc draft.md -o latex/body.tex --natbib --top-level-division=section`
  Always audit and split the Pandoc output into the modular structure above rather than submitting raw Pandoc output unedited.

## 3. Separate Appendix vs Supplementary Material

Follow `references/appendix-and-supplementary.md`:
- **Appendix (`appendix.tex`):** Short mathematical proofs, code lists, or definitions that belong at the end of the main PDF (`\appendix`, `Appendix A`, `Table A1`).
- **Supplementary Material (`supplementary.tex`):** Standalone compilable `.tex` file producing a separate PDF (`Table S1`, `Figure S1`, `Appendix S1`, reporting checklists like CONSORT/STROBE/PRISMA, full search strings, extra sensitivity tables).

## 4. Pre-Submission LaTeX Compile and Hygiene Checklist

- [ ] Compiles cleanly with `pdflatex` -> `bibtex` (or `biber`) -> `pdflatex` -> `pdflatex` (or `latexmk -pdf`) with zero errors and zero `??` undefined references or citations.
- [ ] Every `\cite{}` key exists in `references.bib`, and every entry in `references.bib` is verified (no unused or duplicate entries).
- [ ] All figure paths are relative (`figures/fig1.pdf`) and high resolution (vector PDF/EPS or >= 300 DPI).
- [ ] If double-blind review is required: author names, affiliations, grant numbers, acknowledgments, and self-identifying repository URLs are isolated in `title_page.tex` and anonymized in `main.tex` and `supplementary.tex`.
- [ ] If the journal's submission portal requires a single `.tex` file at upload (e.g., Editorial Manager), provide a flattened copy (`main_flattened.tex`) plus `.bbl` file if required.
