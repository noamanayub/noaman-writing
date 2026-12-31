# Major Journal LaTeX Templates, Classes, and Bibliography Styles

Use the official publisher template whenever submitting LaTeX. Check the journal's live Guide for Authors for any recent class updates before uploading.

## 1. Publisher LaTeX Matrix

| Publisher / Venue | Official Document Class | Typical Bibliography Package & Style | Key Submission Requirements |
|---|---|---|---|
| **Elsevier** | `elsarticle` (`\documentclass[preprint,12pt]{elsarticle}` or `review`) | `natbib` + `elsarticle-num` (numbered), `elsarticle-harv` (Harvard), or `elsarticle-num-names` | Separate Highlights file (3-5 bullets, <= 85 chars each); separate Title Page if double-blind; CRediT statement; Graphical Abstract optional |
| **Springer Nature** | `sn-jnl` (`\documentclass[sn-vancouver]{sn-jnl}` or `sn-apa`, `sn-mathphys-num`, `sn-basic`) | Built-in `sn-*.bst` styles via class option | Single template covers Springer, BMC, and Nature Portfolio journals; include Statements and Declarations block |
| **IEEE Transactions / Journals** | `IEEEtran` (`\documentclass[journal]{IEEEtran}`) | `cite` + `IEEEtran.bst` | Two-column layout; `\IEEEPARstart`; vector PDF/EPS figures; IEEE biography block at end for full Transactions papers |
| **ACM** | `acmart` (`\documentclass[sigconf]{acmart}` or `manuscript`) | `natbib` + `ACM-Reference-Format` | Mandatory CCS Concepts XML, Keywords, and ACM Rights/Permission block; accessibility alt-text (`\Description{}`) on every figure |
| **Nature / Lancet / BMJ / NEJM** | `article` (clean single-column, double-spaced, line numbers via `lineno`) or `sn-jnl` | `natbib` (`super,comma,sort&compress`) + `naturemag` / `vancouver` / `ama` | Most clinical journals prefer Word (`.docx`) or clean single-column LaTeX with separate Title Page, Tables at end or separate files, and separate Supplementary PDF |
| **PLOS / Frontiers / MDPI** | `article` (PLOS official template) / `frontiersinSCNS` / `mdpi` class | `plos2015.bst` / `frontiersinHLTH` / `mdpi` | Line numbers (`lineno`) required for review; exact margin and font rules enforced by official template |
| **arXiv / NeurIPS / ICML / ICLR** | Official conference `.sty` (`neurips_2025`, `icml2025`, `iclr2025`) or `article` | `natbib` + `plainnat` / `abbrvnat` / `icml2025` | Anonymized review mode (`\usepackage{neurips_2025}`) vs camera-ready (`[final]`) vs preprint (`[preprint]`); include `.bbl` for arXiv uploads |

## 2. `natbib` vs `biblatex` Guidance (From Top Community LaTeX Skills)

- **For Journal Submissions (Elsevier, Springer, IEEE, ACM, arXiv):** Prefer **`natbib` + BibTeX (`.bst`)**. Most journal production systems (Editorial Manager, ScholarOne, arXiv) compile cleanly with BibTeX and reject custom `biblatex`/`biber` setups unless the journal explicitly supports them.
- **For Books, Monographs, and Theses:** **`biblatex` + `biber`** gives superior Unicode handling, multi-bibliography support (per-chapter bibliographies), and exact APA 7th (`style=apa`), Chicago (`biblatex-chicago`), or MLA (`biblatex-mla`) compliance.

## 3. Clean Starter Preamble for Universal Journal Submission

```latex
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{geometry}
\geometry{margin=1in}
\usepackage{setspace}
\doublespacing
\usepackage{lineno}
\linenumbers
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{amsmath,amssymb}
\usepackage{siunitx}
\usepackage[numbers,sort&compress]{natbib} % Switch to [authoryear,round] for APA/Harvard
\usepackage[hidelinks]{hyperref}
```
