---
name: noaman-writeup
description: Draft or rewrite sections of a research paper from the collected evidence, with every claim tied to a source. Use when the user wants to write an abstract, introduction, methods, results, discussion, conclusion or a full manuscript.
argument-hint: "[section or 'full'] [file]"
---

# Write the paper

Section: $ARGUMENTS

Read `rules.md`, `WIKIPEDIA-AI-RULES.md`, `WRITING.md`, `ethics-integrity-reproducibility.md`, `writing-quality-and-mistakes.md`, and `scientific-interpretation-and-thinking.md` in `../noaman-research-writing/references/` (`${CLAUDE_SKILL_DIR}/../noaman-research-writing/references/` in Claude Code) first. If the paper type is known, follow that skill's outline and `references/reviewer-rules.md`.

## Before writing

Needed: the question, the outline, the library, and results or an evidence table. If one is missing, say so and name the command that makes it. Do not fill holes with general knowledge.

## Claims first, sentences second

For each section list the claims in order in `research/claims.csv` using the unified 6-column schema shared with `/noaman-citations`:

`claim_or_sentence, reference_id, source_quote, supports, read_level, section`

Leave `source_quote` and `supports` blank while drafting if not yet quoted; `/noaman-citations` fills and audits them. A claim with no source is cut, or marked `[CHECK]`. Then write one paragraph per main claim: the point, the evidence with numbers, what it means.

## Order and content

1. **Methods.** Enough detail to repeat the work. Past tense. Name versions, dates, codes, tests, and what was decided in advance.
2. **Results.** What was found, in the order of the methods. Numbers with 95% CI. No explanations here. Do not repeat the table in words: point to what matters in it.
3. **Introduction.** Three moves: what is known, what is missing (from `gaps.md`), what this paper does. End with the aim. Usually under 600 words.
4. **Discussion.** Run the **5-Step Deep Interpretation Protocol** from `scientific-interpretation-and-thinking.md` before drafting any Discussion paragraph (1. Exact magnitude & base rate; 2. Artifact & rival-explanation stress test; 3. Anomaly & subgroup interrogation; 4. Contextual literature discrepancy explanation; 5. Calibrated implication). Never write generic AI filler ("underscores the need for future interventions").
   - Main finding in plain words with exact magnitude, no new results
   - Rival explanations and artifacts explicitly tested (Feynman check)
   - Agreement and disagreement with earlier work, and *why* (population, method, definition, or period differences)
   - Anomalies, subgroups, and plausible mechanisms marked clearly as hypotheses
   - Strengths and limits, with the likely direction and size each limit could shift the answer
   - What it means for practice, theory, or research, strictly sized to the evidence
5. **Conclusion.** Answers the aim. Nothing that was not shown.
6. **Abstract.** Last. Every number matches the text. Stands alone.
7. **Title.** What was studied, in whom, and the design. No jokes, no claim bigger than the result.

## Strength of words

| Design | You may write |
|---|---|
| Randomised trial | caused, reduced, increased |
| Cohort, case-control | was associated with |
| Survey, death certificates | was more common in, rate rose |
| One small study | in this study |

"Significant" means statistically significant. For size, give the number.

## Citations

- Put the citation beside the claim it supports, not at the end of a long paragraph.
- Cite the original study, not a review that mentions it.
- Two or three good sources are better than eight in a row.
- Use library ids such as `[P012]` in the draft. `/noaman-citations` turns them into the journal's style at the end, so numbers never drift.

## Save

Write to `research/draft.md`. For a Word file, use the docx skill if it is available. End with: word count for each section, every `[CHECK]` left, and what to run next.
