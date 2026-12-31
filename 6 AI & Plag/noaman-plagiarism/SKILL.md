---
name: noaman-plagiarism
description: Find wording that is too close to source papers or to the author's own earlier papers, and fix it by quoting, citing or rewriting from understanding. Use to check plagiarism, similarity, Turnitin or iThenticate problems, or to paraphrase properly.
argument-hint: "[manuscript] [folder of source papers]"
---

# Plagiarism check and repair

Manuscript and sources: $ARGUMENTS

Read `${CLAUDE_SKILL_DIR}/../noaman-research-writing/references/rules.md` first, and `AI-AND-PLAG.md` beside it for Turnitin, its settings and the tools to avoid.

Swapping words does not remove plagiarism. A copied idea with new words and no citation is still plagiarism, and so is a source's sentence with synonyms. What works: cite it, quote it, or understand it and write your own sentence.

## 1. Compare with the sources

`python "${CLAUDE_SKILL_DIR}/../noaman-research-writing/scripts/paperkit.py" overlap <manuscript> <folder or files> research/library.json`

Give it the PDFs that were used and the author's own earlier papers. `library.json` adds all abstracts. It lists every run of 8 or more words that is the same.

It sees only those files. It is not Turnitin or iThenticate, which hold millions of papers. Tell the user to run the university's or journal's tool before submitting.

## 2. Look for what matching cannot see

Read passages beside their sources for:
- The same sentence shape with swapped words
- The same order of points or examples
- An idea, table layout or figure taken without credit
- Text translated from another language

## 3. Fix each passage

| Passage | Fix |
|---|---|
| Your own point in a source's words | Close the source, write it from memory in your own order, open the source to check facts, add the citation |
| Exact wording matters, such as a definition | Quotation marks, citation, page number |
| Fixed names and standard phrases, such as a database's name or a scale's items | Leave it |
| Standard methods | Shorten and cite: "as described earlier [12]". Keep what is needed to repeat the work. |
| The author's own earlier paper | Rewrite and cite it. Reusing results or discussion is self-plagiarism. |
| Nothing new in it | Delete it |

After rewriting, compare again. Check that numbers and meaning are unchanged and the citation is there.

## 4. Similarity scores

There is no pass mark that all journals use. Editors look at where the match is. One copied paragraph in the discussion is worse than many small matches in methods and references. Check that the report left out the reference list and quotations. Never chase a number by damaging clear sentences.

## Report

Each passage: where, which source, what was done. Then what was not checked: sources that were not available, and that no web-wide check was run.
