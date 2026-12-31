---
name: noaman-humanize
description: Remove AI-sounding writing from research text while keeping every fact, number, citation and hedge, with a before and after check. Use to humanize, de-slop or polish a manuscript, abstract or section, or to list AI patterns without changing the text.
argument-hint: "[file or pasted text] [check only]"
---

# Humanize research writing

Text: $ARGUMENTS

Read `${CLAUDE_SKILL_DIR}/../noaman-research-writing/references/WIKIPEDIA-AI-RULES.md` first. It is the pattern list. `AI-AND-PLAG.md` beside it explains Turnitin, AI detectors and the other skills.

This makes the writing clear and human. It does not hide that AI was used. Journals ask authors to say so, and AI detectors make mistakes in both directions, so do not promise a detector score. The real cure for AI-sounding text is a specific fact with a source.

## Never change

Numbers, units, confidence intervals, p-values, citations, names, dates, quotations, gene and drug names, statistical terms, and the strength of a claim. "May be associated with" must not become "causes" or "is linked to". Uncertainty in research is information.

Some words on the pattern list are correct in science. Keep "associated with" for a statistical result, "robust standard errors", "significant" for a test, and the passive voice in methods.

## Steps

1. **Clean hidden characters** if `../clean-user-facing-text/scripts/clean_text.py` exists in your agent's skills directory: `python clean_text.py INPUT -o OUTPUT --stats --no-normalize-spaces`. For a Word file, work on a text copy.

2. **Measure.** `python "${CLAUDE_SKILL_DIR}/../zero-slop/scripts/slopscore.py" --formal --explain <file>`
   It runs offline and marks phrases and rhythm. Lower is better. The number describes the writing, not who wrote it.

3. **Read the whole text.** Find the point of each paragraph. Mark every pattern, and mark every sentence that could sit unchanged in a paper on another topic. Those say nothing.

4. **Fix in this order:**
   1. Delete sentences that say nothing. If one carries a citation, do not move that citation to another claim: list it for the author, because the source may not support the new sentence.
   2. Swap a vague claim for the specific fact and its source. If the fact is missing, write `[CHECK: which study?]`. Never invent it.
   3. Fix patterns: importance claims, "-ing" endings, "not only but also", threes, "experts argue", closing summaries.
   4. Use plain verbs and repeat the correct term. Do not rotate synonyms.
   5. Vary sentence length where every sentence has the same shape.

   Leave good sentences alone and change as little as possible. Never write a whole section again from scratch, and never translate it to another language and back: both lose the author and the facts.

5. **Check the facts survived.** `python slopscore.py --fidelity <before> <after>` (same folder) lists every number, name, quote or link that was dropped or added. Explain each one or put it back. Then compare meaning yourself, above all negations, hedges, comparisons and which group a number belongs to.

6. **Read it once more as a stranger.** Fix anything that now sounds jumpy or too casual. Do not trade AI style for a chatty style.

## Return

The finished text in a new file, then a short list: score before and after, the main changes, every `[CHECK]`. If the text was already fine, say so and return it unchanged.

**Check only:** quote each problem line, name the pattern, suggest a fix in a few words. Change nothing, and do not guess whether AI wrote it.

## Example (made-up numbers)

Before: "Sepsis represents a pivotal challenge in the evolving landscape of oncology, underscoring the critical need for vigilant monitoring. Experts argue that early recognition plays a crucial role in improving outcomes [4]."

After: "In one cohort of 1,204 patients with cancer and sepsis, those given antibiotics within three hours died less often than those treated later (18% v 27%) [4]."

The second version is only possible because someone opened reference 4.
