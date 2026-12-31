---
name: noaman-narrative-review
description: Plan and build a narrative or literature review that groups studies by approach, compares the groups, and includes a taxonomy figure and one comparison table. Use for a review article, survey paper or literature review that is not systematic.
argument-hint: "[topic]"
---

# Narrative review

Topic: $ARGUMENTS

Read `${CLAUDE_SKILL_DIR}/../noaman-research-writing/references/rules.md` and `references/reviewer-rules.md` inside this skill folder first.
Tools: `litkit.py` and `paperkit.py` in `${CLAUDE_SKILL_DIR}/../noaman-research-writing/scripts/`.

The biggest mistake: a summary is not a review. A list of "Smith did this, Lee did that" gets rejected. Reviewers want studies grouped by approach, the groups compared, and a judgement about what works, when, and what is still unknown.

## 1. Does this review need to exist?

Search for reviews on the same question:
`litkit search '(<topic>) AND (review[pt] OR systematic[sb])' --sources pubmed --years 5 --landmarks 0 --out research/earlier_reviews`
Also search the web for "review" or "survey" plus the topic, because computer science surveys are often not in PubMed.

| What you find | Decision |
|---|---|
| No review, and about 30 or more primary papers | Write it |
| No review, only a few papers | Too early. Two recent papers cannot carry a review. Write a short perspective or do a study. |
| The last review is 3 or more years old and many papers came after it | Write it, and say what changed since then |
| One recent review, but it has a different scope or only lists papers | Write it only if you add a new grouping, comparison or population. Say so in the introduction. |
| Two or more reviews in the last 2 years on the same question | Do not. Change the question, or do a systematic review of a narrower one. |

The numbers are working guides, not official limits. Table and decision go in `research/outline.md`.

## 2. Collect

Run `/noaman-search`. Then `litkit map research` for the landmark papers. Cite the ones the argument uses. A paper that is famous but not used stays out.

## 3. Read into a table

`research/evidence.csv`, one row per kept paper: id, approach, data or sample, what was measured, main result with numbers, limits the authors admit, problems you see, full text or abstract only.

## 4. Group by approach

Make 3 to 6 groups by **how** studies tackle the problem. Year, country and author are not approaches. Write each group's name in the `group` column of `library.csv`. Each paper has one main group. Merge a group with fewer than 3 papers, and split one that holds nearly half of them.

For each group write: the idea in two sentences, what data it uses, the range of results with sources, strengths, weaknesses, when it fails, and what separates its good studies from its weak ones.

## 5. Compare the groups in one table

Rows are the groups. Columns: idea, number of papers, usual data, results, strengths, weaknesses, best used when, key references. This one table is the heart of the review. If readers also need every study listed, put that table in the supplement.

Results from different datasets or measures cannot be ranked against each other. Say so in the table.

## 6. Taxonomy figure

Write `research/taxonomy.txt` as an indented outline: the topic, then groups, then sub-groups, with paper counts. Then:
`paperkit taxonomy research/taxonomy.txt research/taxonomy.svg research/taxonomy.png`
Look at the picture. Fix long labels and crowded branches.

## 7. Judge

- Where do groups or papers disagree, and what could explain it: people, measure, design, bias?
- Which claims rest on one study?
- What is still open? Run `/noaman-gaps`.

## 8. Outline, then write

1. Introduction: the problem, what earlier reviews covered, what this one adds
2. How we searched: databases, dates, words, how papers were chosen (one honest paragraph)
3. Taxonomy, with the figure
4. One section per group
5. Comparison, with the table
6. Disagreements
7. Open problems, each tied to evidence
8. Conclusion

Show the outline to the user, then run `/noaman-writeup`.

**Test every paragraph.** If its subject is one paper, rewrite it so the subject is a question or an approach. (Example with made-up numbers.)

- Summary: "Smith used a CNN and got 91%. Lee used a transformer and got 94%."
- Review: "Transformers scored higher than CNNs in the three studies that tested both on the same images, but none of the three included darker skin, so the gain may not hold there."

## 9. SANRA check

Score each 0 to 2 and fix anything below 2: why the review matters, clear aims, how the search was done, references for key statements, sound reasoning about strength of evidence, results shown with real numbers.
