---
name: noaman-citations
description: Check that every reference is real, matches its DOI, is not retracted and supports the sentence that cites it. Also makes the citation map, finds missing landmark papers and formats the list. Use for checking references, citations, a bibliography or fake references.
argument-hint: "[manuscript, .bib or .ris file]"
---

# Citations

File: $ARGUMENTS

Read `rules.md`, `WRITING.md`, and `ethics-integrity-reproducibility.md` in `../noaman-research-writing/references/` (`${CLAUDE_SKILL_DIR}/../noaman-research-writing/references/` in Claude Code) and the three guides inside `references/` of this skill (`reference-managers.md`, `citation-styles.md`, `existing-article-style-lock.md`) first.
Tools in `../noaman-research-writing/scripts/`: `litkit.py` and `paperkit.py`.

## 0. Turn library ids into citations

If the draft cites as `[P012]`, first make a copy with numbers in order of first use (or author and year, if the journal wants that) and a `References` list built from `library.json`. Keep the version with ids: it is easier to edit.

## 1. Are the references real and clean?

### 1A. Automated check (`litkit.py verify`)
`python litkit.py verify <file> --out research/references_check.csv`

| Verdict from `litkit.py` | Do |
|---|---|
| `OK` | Go to step 1B and step 3 |
| `FIX` | Correct the author, year or DOI as the note says |
| `WRONG PAPER` | The DOI opens another paper. Typical of an invented reference. Find the real one or delete it and its claim. |
| `DOI NOT FOUND`, `NOT FOUND` | Search for it by hand. Books, reports and websites are often not listed, so this alone does not prove it is fake. |
| `RETRACTED` | Remove immediately, and rethink or re-support the sentence it backed. |
| `EOC` | Expression of Concern. Do not cite as settled evidence; remove or explicitly note the concern. |
| `CORRIGENDUM` | Paper was corrected later. Open the erratum/corrigendum and verify the numbers and conclusion still hold. |
| `PREPRINT` | Check if a peer-reviewed journal or conference version exists and replace the preprint with it. Follow the field-specific preprint rules in `rules.md`. |
| `NOT CHECKED` | The service failed. Run it again. |

### 1B. Manual / Agent integrity screen (not covered by Crossref alone)
`litkit.py` queries Crossref and DataCite only. Also check manually for:
- **Predatory or hijacked journals:** Verify unfamiliar venues against PubMed/NLM Catalog, DOAJ, Scopus, Web of Science, and the Retraction Watch Hijacked Journal Checker. Exclude predatory/hijacked venues.
- **Paper-mill red flags:** Flag tortured phrases, implausible sample sizes, or duplicated figures.
- **Unflagged preprints:** Catch preprints without standard DOI prefixes and resolve them to their published versions where available.

## 2. Do the numbers in the text match the list?

`python paperkit.py cites <manuscript>` finds references never cited, numbers with no reference, and wrong order. For author-year papers, compare by reading.

## 3. Does each source support its sentence?

This matters most, and no tool can do it. For every citation, open the abstract, or the full text for key claims, and complete `research/claims.csv` (unified 6-column schema shared with `/noaman-writeup`):

`claim_or_sentence, reference_id, source_quote, supports, read_level, section`
(where `supports` is `yes`, `partly`, or `no`, and `read_level` is `full text` or `abstract only`)

Look for these:
- The source says "associated" and the sentence says "causes"
- A different group, country, year or outcome
- A number that is not in the source
- A review cited for someone else's finding: cite the original
- One small study written as "studies show"

Fix the sentence to match the source. Never go looking for a source to fit a sentence you already like.

Then read the paper once for sentences with a fact or number and **no** citation.

## 4. Citation map and landmark papers

`python litkit.py map research` counts which older papers your library cites most and draws `citation_map.svg`. For each one marked NO, ask whether the argument uses it. If yes, read it and add it. If no, leave it out. Adding famous papers only to look complete is padding, and reviewers notice.

## 5. Balance

- Main evidence from the last 3 to 5 years. Each older reference is a landmark, a method, a guideline or a data source.
- Papers that disagree are included.
- Self-citation only where it is needed.
- No group of references that all say the same thing.

## 6. Format and Export Reference Files

- **Existing article:** Follow `references/existing-article-style-lock.md` strictly. Fingerprint and preserve the manuscript's exact existing citation style without silently switching styles.
- **New article:** Follow `references/citation-styles.md` and the target journal's rules in `research/journal.md` (APA 7th, MLA 9th, Harvard, Vancouver/Numbered, AMA 11th, IEEE, Nature, Chicago, ACS).
- **Always export importable files:** Follow `references/reference-managers.md` to generate clean, verified `research/references.ris` (for EndNote, Mendeley, Zotero) and `research/references.bib` (for LaTeX/Overleaf/JabRef), plus `research/references.enw` if EndNote Tagged is requested. Give the user the exact import steps for their tool. If formatting by hand, copy details strictly from checked records, never from memory.

## Report

Counts for each verdict, every problem with its fix, claims changed, and references checked only by abstract. Do not say "all citations verified" unless step 3 was done for all of them.
