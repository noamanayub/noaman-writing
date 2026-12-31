---
name: noaman-peer-review
description: Review the user's own manuscript like a journal reviewer, using a separate agent that has not seen it, or a panel of three. Also writes the reply to real reviewer comments. Use for peer review, manuscript feedback, revision, rebuttal or response to reviewers.
argument-hint: "[manuscript] [panel | respond COMMENTS]"
---

# Peer review

Manuscript: $ARGUMENTS

Read `../noaman-research-writing/references/rules.md` and `../noaman-research-writing/references/ai-prompt-engineering-and-philosophy.md` first. This is for the user's own papers. If the paper was sent to them to review for a journal, stop: it is confidential, and most journals do not allow it to be loaded into an AI tool.

## Review (default)

1. **Quick checks first**, so the reviewer can spend its effort on the science. From `${CLAUDE_SKILL_DIR}/../noaman-research-writing/scripts/`:
   - `python paperkit.py numbers <manuscript>`: estimates outside their own interval
   - `python paperkit.py cites <manuscript>`: citations and list agree
   - `python litkit.py verify <manuscript>`: references are real
2. **Start the agent `noaman-peer-reviewer`** with a fresh context (if your runtime does not auto-discover named agents, read `../noaman-research-writing/agents/noaman-peer-reviewer.md` and run a fresh subagent with its instructions). Give it the full path of the manuscript, the paper type, the target journal, the results of step 1, the path to the scripts folder, the matching checklist from `reporting-guidelines.md`, the paper type's `references/reviewer-rules.md`, and the full path of the references folder. Do not tell it what you think of the paper.
3. **Check its points** against the manuscript. Reviewers are sometimes wrong. Mark each point: right, partly right, or wrong with the reason.
4. **Save `research/review.md`:** the decision, the one problem that matters most, major problems, minor problems, and a fix list in order with the command for each.

## Panel

For an important paper, start three `noaman-peer-reviewer` agents in one message, each with a different seat, so they work at the same time and apart:

| Seat | Looks at |
|---|---|
| `methods` | Design, statistics, bias, whether it can be repeated |
| `field` | Is it new, is key work missing, do the conclusions fit the field |
| `critic` | The strongest honest case for rejecting it |

Then act as editor. Keep disagreements visible. One fatal flaw is not cancelled by praise elsewhere. Do not average.

## After fixing

Review again with a new agent, not the same one. Stop when no major problem is left, or after 3 rounds and say what remains.

## Respond to real reviewers

`respond <comments file>`:

1. Split the comments into single points and number them (R1.1, R1.2). Miss none, including the polite ones hidden in praise.
2. For each: agree, partly agree, or disagree with evidence. Do not agree with a wrong point only to please.
3. Make the change in a copy of the manuscript.
4. Write `research/response.md`:

   > **R1.3** *(the comment, copied exactly)*
   > **Reply:** what we did and why.
   > **Change:** page and line, with the new text.

5. Keep it polite, short and exact. Never claim a change or an analysis that was not done. If something cannot be done, say why and add it to the limits.
