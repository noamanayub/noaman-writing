# Writing

## Which skill for which job

| Job | Use |
|---|---|
| Write one section or the whole paper | `/noaman-writeup` |
| Check references, keep existing style, export EndNote/Mendeley/Zotero/BibTeX | `/noaman-citations` |
| Convert manuscript to modular journal LaTeX (main, sections, appendix, supplement) | `/noaman-latex-format` |
| Draw the citation map and find missing landmark papers | `/noaman-citations` |
| Make a Word file | The `docx` skill that is already in your Claude |
| Polish the language | `/noaman-humanize`, in the AI & Plag folder |

## Order of writing

Methods, results, introduction, discussion, conclusion, abstract, title. The paper is read in another order, but this one stops you from promising things the results do not show.

## Rules

1. List the claims first, each with its source. Then write the sentences.
2. Cite only papers you opened. Say in your notes if you read just the abstract.
3. Put the citation beside the claim, and cite the original study.
4. Recent evidence comes from the last 3 years, up to 5. Landmark papers, methods, guidelines and official data can be older.
5. The words must fit the design. A survey cannot "prove" and a death certificate cannot show "caused by".
6. Mark what is missing with `[CHECK]`. Never fill it with a guess.
7. Say how AI helped, in the paper and in the cover letter. AI is not an author ([ICMJE](https://www.icmje.org/recommendations/)).
8. Never paraphrase numbers into hollow AI commentary. Apply the 5-Step Deep Interpretation Protocol in `scientific-interpretation-and-thinking.md` (magnitude and base rates, rival explanations/artifacts, anomalies, literature discrepancies, and bounded implications).

## Tools

| Tool | For |
|---|---|
| [Zotero](https://www.zotero.org/) | Free reference manager. Import `research/library.ris`, then insert citations in Word in any journal's style. |
| `litkit.py verify` | Checks every reference against Crossref: real, matching, retracted |
| `paperkit.py cites` | Finds references never cited and numbers with no reference |
| `paperkit.py numbers` | Finds estimates outside their own confidence interval |
