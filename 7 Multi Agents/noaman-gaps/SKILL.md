---
name: noaman-gaps
description: Find research gaps with several agents. One agent finds the gaps, then three independent agents check whether each was already filled, whether it matters and whether it can be done. Use when the user asks for research gaps, novelty, what is missing, or whether an idea is new.
argument-hint: "[topic, or leave empty to use the current library]"
---

# Research gaps: one finder, three checkers

Topic: $ARGUMENTS

Read `../noaman-research-writing/references/rules.md` and `../noaman-research-writing/references/ai-prompt-engineering-and-philosophy.md` first.

Three agents that all answer "is this gap good?" tend to agree with each other, because they think alike. So each checker here has a different job, and each tries to prove the gap wrong.

## Steps

1. **Library.** Use `research/library.json`. If it is missing or older than 30 days, run `/noaman-search` first. Gaps found from memory are usually already filled.

2. **Find.** Start the agent `noaman-gap-finder` (if your runtime does not auto-discover named agents, read `../noaman-research-writing/agents/noaman-gap-finder.md` and run a fresh subagent with its instructions). Give it the topic, the full paths of `library.json` and `library.csv` (the CSV holds the keep and drop decisions), the full path of `../noaman-research-writing/scripts/litkit.py`, and what the user can realistically do (data, skills, time). It returns up to 8 candidate gaps with evidence.

3. **Check.** Start these three agents in one message so they run at the same time and cannot see each other's answers (or load their prompts from `../noaman-research-writing/agents/`). Give each the same list of gaps, the same paths and the same limits. Do not add your own opinion.

   | Agent | Tries to show that |
   |---|---|
   | `noaman-gap-check-done` | someone already filled it, or has registered a study that will |
   | `noaman-gap-check-matters` | nobody would act on the answer |
   | `noaman-gap-check-doable` | this user cannot finish it with the data, method and time they have |

4. **Decide.** This is not a vote.

   | Finding | Result |
   |---|---|
   | A real paper already answers it | **Rejected**, even if the other two like it. Open the paper yourself first to confirm. |
   | Partly answered | **Narrow it** to the part still open, then check the narrower gap once more |
   | Open, matters, doable | **Accepted** |
   | Open, matters, too hard now | **Later**: name what would make it possible |
   | Open, does not matter | **Rejected**: some gaps are empty because nobody needs them |

   If a checker gives no evidence for its answer, its answer does not count. Ask it again or check it yourself.

5. **Save `research/gaps.md`:**
   - The table: gap, type, evidence (paper and DOI), done before?, matters?, doable?, result.
   - For each accepted gap: one sentence of the form "No study has ___ in ___, so we cannot tell ___", the study that would fill it, and the searches that found nothing, with their date.
   - The paper-by-paper table: paper, years of data, technique, key finding, stated limits.

6. Recommend one gap and say why. The user decides.

## What counts as a gap

- Evidence: a question nobody studied, or only in small or weak studies
- People: results from one country, sex, age group or skin tone only
- Method: everyone used one design or one measure that has a known flaw
- Disagreement: good studies say opposite things and nobody explained why
- Practice: works in studies, never tested in routine use

"More research is needed" is not a gap. "No study used method X" is a gap only when X would change the answer. Write "we found no study that..." with the databases and date. Do not write "this is the first study ever".
