# Reference Managers Import, Export, and Single-Source-of-Truth Guide

Use this guide whenever preparing a reference file for **EndNote**, **Mendeley**, **Zotero**, **JabRef**, or **LaTeX / BibTeX**. Maintain ONE verified master reference file (`research/references.ris` or `research/references.bib`) as the single source of truth so citation metadata never drifts.

## 1. Which File Format to Generate

| Reference Manager | Best Import Format | Alternative Formats | Notes |
|---|---|---|---|
| **EndNote** | `.ris` (RefMan) or `.enw` (EndNote Tagged) | `.nbib` (PubMed), `.xml` | `.ris` imports cleanly into every version of EndNote Desktop and EndNote Web |
| **Mendeley** | `.ris` or `.bib` (BibTeX) | `.xml` (EndNote XML) | `.ris` preserves journal abbreviations, DOIs, and abstract fields reliably |
| **Zotero** | `.ris` or `.bib` (BibTeX) | CSL-JSON (`.json`), `.nbib` | Pair with the **Better BibTeX** plugin for live `.bib` syncing with LaTeX/Overleaf |
| **JabRef / LaTeX / Overleaf** | `.bib` (BibTeX / BibLaTeX) | `.ris` (imported via JabRef) | Single source of truth for `\cite{}` in LaTeX |
| **Microsoft Word (Native / CSL)** | Import `.ris` into Zotero, EndNote, or Mendeley, then use Word plugin | CSL-JSON | Never paste plain-text unlinked references if the user uses a citation plugin |

Always generate BOTH `research/references.ris` (for EndNote, Mendeley, Zotero) AND `research/references.bib` (for LaTeX, Overleaf, JabRef) when delivering a final reference package.

## 2. Step-by-Step Import Instructions to Give the User

### EndNote (Desktop & Cite While You Write)
1. Save the generated file as `references.ris` (or `references.enw`).
2. In EndNote Desktop: `File` -> `Import` -> `File...` -> select `references.ris`.
3. Set **Import Option** to `Reference Manager (RIS)` (or `EndNote Import` for `.enw`), **Duplicates** to `Discard Duplicates`, and **Text Translation** to `Unicode (UTF-8)`.
4. Click **Import**. Verify author names, years, and DOIs in the imported group.
5. In Microsoft Word, open the **EndNote** tab -> select the journal's Output Style (e.g., APA 7th, Vancouver, Nature, IEEE) -> click **Insert Citation** (`Cite While You Write`).

### Mendeley Reference Manager (& Mendeley Cite)
1. Save the generated file as `references.ris` or `references.bib`.
2. In Mendeley Reference Manager: click **+ Add new** -> **Import library** -> choose `RIS (*.ris)` or `BibTeX (*.bib)`.
3. Verify the imported entries in **Recently Added** and move them into a dedicated project collection.
4. In Microsoft Word: open **References** -> **Mendeley Cite** -> choose your **Citation Style** under **Citation Settings** -> insert citations and click **Insert Bibliography**.

### Zotero (& Better BibTeX)
1. Save the generated file as `references.ris` or `references.bib`.
2. In Zotero: `File` -> `Import...` -> **A file (BibTeX, RIS, Zotero RDF, etc.)** -> select the file -> check "Place imported collections and items into new collection".
3. In Microsoft Word or Google Docs: use the **Zotero** toolbar -> **Document Preferences** -> choose the exact journal CSL style (download extra journal styles from `zotero.org/styles`).
4. For LaTeX/Overleaf: install **Better BibTeX**, right-click the collection -> `Export Collection` -> `Better BibTeX` with **Keep updated** checked.

## 3. Valid File Templates (Follow Exact Tag Syntax)

### Valid `.ris` Entry (EndNote / Mendeley / Zotero)
```text
TY  - JOUR
AU  - Smith, Jane A.
AU  - Patel, Raj K.
TI  - Sepsis-associated mortality trends in cutaneous melanoma, 1999-2023
JF  - Journal of Clinical Oncology
JO  - J Clin Oncol
T2  - Journal of Clinical Oncology
PY  - 2024
VL  - 42
IS  - 14
SP  - 1620
EP  - 1629
DO  - 10.1200/JCO.23.01234
ER  -
```
*Rules for `.ris`:* Every tag has TWO spaces before `-` and ONE space after `-` (`TY  - JOUR`). One author per `AU` line (`Last, First M.`). Every record MUST end with `ER  -` followed by a blank line. Save as UTF-8 without BOM.

### Valid `.enw` Entry (EndNote Tagged)
```text
%0 Journal Article
%A Smith, Jane A.
%A Patel, Raj K.
%T Sepsis-associated mortality trends in cutaneous melanoma, 1999-2023
%J Journal of Clinical Oncology
%D 2024
%V 42
%N 14
%P 1620-1629
%R 10.1200/JCO.23.01234
```

### Valid `.bib` Entry (BibTeX / BibLaTeX Best Practices from Top Community Skills)
```bibtex
@article{Smith2024sepsis,
  author  = {Smith, Jane A. and Patel, Raj K.},
  title   = {Sepsis-associated mortality trends in cutaneous melanoma, 1999--2023},
  journal = {Journal of Clinical Oncology},
  year    = {2024},
  volume  = {42},
  number  = {14},
  pages   = {1620--1629},
  doi     = {10.1200/JCO.23.01234}
}
```
*BibTeX Hygiene Rules:*
- **Normalized Citation Keys:** Use consistent `FirstAuthorYearKeyword` format (e.g., `Smith2024sepsis`), ASCII only, no spaces or special characters.
- **Protect Capitalization:** Wrap acronyms, proper nouns, and gene/chemical symbols in braces inside `title` (e.g., `{COVID-19}`, `{CDC WONDER}`, `{DNA}`, `{US}`) so styles that convert titles to sentence case do not lowercase them.
- **Escape LaTeX Special Characters:** Escape `&` as `\&`, `%` as `\%`, `_` as `\_` in titles and journal names (never inside `doi` or `url` fields).
- **Deduplicate & Verify:** Never allow duplicate keys or duplicate DOIs. Every entry must be verified against CrossRef, PubMed, or arXiv before adding.
- **Page Ranges:** Use double hyphen `--` in BibTeX (`1620--1629`) or `eid` for electronic article numbers.
