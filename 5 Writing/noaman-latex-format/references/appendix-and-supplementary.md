# Separating Appendix, Supplementary Material, and Journal Auxiliary Files

Most peer-reviewed journals require authors to separate core manuscript text from supplementary material, anonymized title pages, and auxiliary files. Mixing them into one unorganized file causes technical desk-returns.

## 1. Appendix vs Supplementary Material (Know the Difference)

| Feature | Appendix (`appendix.tex`) | Supplementary Material (`supplementary.tex`) |
|---|---|---|
| **Where it lives** | Included at the end of `main.tex` via `\appendix` and `\input{appendix}` | Standalone `.tex` file compiled into a separate `Supplementary_Material.pdf` |
| **Counts toward page/word limit?** | Often YES (check journal Guide for Authors) | NO (published online only) |
| **Numbering convention** | `Appendix A`, `Table A1`, `Figure A1`, `Equation (A.1)` | `Appendix S1`, `Table S1`, `Figure S1`, `Equation (S1)` |
| **Best content to put here** | Short mathematical proofs, brief variable definitions, key algorithm pseudocode | Full database Boolean search strings, PRISMA/STROBE/CONSORT checklists, ICD-10 code tables, sensitivity analyses, subgroup tables, extra figures, full model prompts |

## 2. Standard `appendix.tex` Setup (Inside `main.tex`)

Place at the end of `main.tex` (after References, or before References depending on journal):

```latex
\clearpage
\appendix
\renewcommand{\thetable}{A\arabic{table}}
\renewcommand{\thefigure}{A\arabic{figure}}
\setcounter{table}{0}
\setcounter{figure}{0}
\input{appendix}
```

## 3. Standalone `supplementary.tex` Setup (Separate PDF)

Create `latex/supplementary.tex` so it compiles independently AND prefixes all tables, figures, and sections with `S`:

```latex
\documentclass[12pt,a4paper]{article}
\usepackage[margin=1in]{geometry}
\usepackage{graphicx,booktabs,amsmath,amssymb}
\usepackage{xr-hyper} % Must be loaded BEFORE hyperref for cross-document links
\usepackage{hyperref}
\externaldocument[main-]{main} % Allows referencing \ref{main-sec:methods} from main.tex

\renewcommand{\thesection}{S\arabic{section}}
\renewcommand{\thetable}{S\arabic{table}}
\renewcommand{\thefigure}{S\arabic{figure}}
\renewcommand{\theequation}{S\arabic{equation}}

\begin{document}
\begin{center}
  {\Large \textbf{Supplementary Material}}\\[0.5em]
  {\large Title of the Manuscript}\\[0.5em]
  % Omit author names here if submitting to a double-blind journal
\end{center}

\tableofcontents
\clearpage

\section{Full Search Strategy / Code Lists}
\section{Reporting Guideline Checklist}
\section{Supplementary Tables}
\section{Supplementary Figures}
\end{document}
```

## 4. Other Separate Files Commonly Required by Journals

1. **`title_page.tex` (Double-Blind Journals):** Contains full title, running head, author names, affiliations, ORCID IDs, corresponding author email, word count, funding statement, conflicts of interest, CRediT roles, ethics approval number, and AI disclosure. Kept strictly out of `main.tex` during blind review.
2. **`highlights.tex` (Elsevier & Select Journals):** 3 to 5 concise bullet points summarizing core findings (strictly <= 85 characters including spaces per bullet).
3. **`cover_letter.tex`:** Strictly under 1 page, addressed to the Editor-in-Chief, following `publisher-standards.md`.
4. **Separate Tables & Figures:** Many medical and society journals ask for tables in a separate file (or at the end of `main.tex`, one table per page) and figures uploaded individually as 300+ DPI TIFF/PNG or vector PDF/EPS files, with only figure captions listed inside `main.tex`.
