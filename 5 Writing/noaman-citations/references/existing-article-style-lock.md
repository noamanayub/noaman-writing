# Existing Article Reference Style-Lock Protocol

When the user gives you an **already existing manuscript, draft, thesis chapter, or published-style article** to edit, expand, or revise, NEVER silently change its reference style. Preserve its exact style and produce a clean, importable reference file alongside the edited document.

## Step 1: Fingerprint the Existing Manuscript's Reference Style

Before adding, removing, or editing a single citation, inspect at least 5 in-text citations and 5 reference list entries and record this Style Fingerprint:

1. **Citation System:** Numbered (`[1]`, `(1)`, superscript `1`) OR Author-Date (`(Smith et al., 2024)`, `(Smith & Patel 2024)`) OR Footnote/Endnote.
2. **Bracket & Punctuation Placement:** Inside period (`text [1].`) vs outside period (`text.1`); comma vs semicolon between multiple citations (`[1,2]` vs `[1, 2]` vs `(Smith, 2022; Lee, 2023)`).
3. **Author Name Format:** `Last FM` (Vancouver/AMA) vs `Last, F. M.` (APA/Nature) vs `F. M. Last` (IEEE) vs `Last, First` (MLA/Chicago).
4. **Author Cutoff (`et al.`):** After 1, 3, 5, 6, or 20 authors? Italicized or plain `et al.`?
5. **Title Case & Quotes:** Sentence case vs Title Case; plain vs double quotes vs single quotes.
6. **Journal Name Format:** Full name vs NLM/ISO abbreviation (with or without periods); italicized or plain.
7. **Year / Volume / Issue / Pages / DOI Pattern:** Exact punctuation (`2024;42(14):1620-1629.` vs `42(14), 1620-1629.` vs `vol. 42, no. 14, pp. 1620-1629`).

## Step 2: Enforce Style-Lock During Editing

- **Adding New References:** Format every newly added reference to match the exact Style Fingerprint above (100% character-level consistency in punctuation, italics, journal abbreviations, and DOI prefix).
- **Numbered Manuscripts (Critical):** If inserting or deleting citations in a numbered paper, renumber BOTH the in-text citations (including tables and figure captions in order of first appearance) AND the bibliography consecutively so there are zero skipped numbers, zero duplicate entries, and zero orphaned citations.
- **Author-Date Manuscripts:** Maintain strict alphabetical sorting (and `2024a`, `2024b` disambiguation when the same author publishes multiple papers in the same year).
- **Never Mix Styles:** Never leave half the bibliography in APA and new additions in Vancouver.

## Step 3: Always Deliver a Synchronized Reference File

Whenever you update or audit references in an existing article, ALWAYS output a matching machine-readable reference file so the user can import it directly into EndNote, Mendeley, Zotero, or LaTeX:
- `research/references.ris` (for EndNote, Mendeley, Zotero)
- `research/references.bib` (for LaTeX, Overleaf, JabRef)
- Optional `research/references.enw` (if the user specifically requests EndNote Tagged format)

Confirm 1-to-1 parity: the count and order of entries in the manuscript bibliography must match the exported `.ris` / `.bib` file (and run `paperkit.py cites` + `litkit.py verify` to confirm zero mismatches).
