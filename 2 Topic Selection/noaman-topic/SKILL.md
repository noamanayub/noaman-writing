---
name: noaman-topic
description: Find and rank research topics from the last 30 days of papers, trials and GitHub repos, weighed against real importance and how much room is left. Use when the user needs a research topic or idea, asks what is trending in a field, or wants an idea checked before starting.
argument-hint: "[field or rough idea]"
---

# Topic selection

Field or idea: $ARGUMENTS

Read `${CLAUDE_SKILL_DIR}/../noaman-research-writing/references/rules.md` and `TOPIC-SELECTION.md` beside it first. The guide has the seven rules a topic must pass, what each paper type needs, and every tool with its link.
Tool: `python "${CLAUDE_SKILL_DIR}/../noaman-research-writing/scripts/litkit.py"` (called `litkit` below).

A hot topic is not always a good topic. Growth shows interest. A good topic also matters to someone, still has room, and can be finished with the data and time the user has.

## Steps

1. **Know the limits.** Field, paper type, data or tools the user can reach, time, skills. Take these from the conversation and `research/project.md`. If one is missing and would change the ranking, ask once.

2. **See what is moving.**
   - `litkit rising '"skin cancer"' --days 30` lists keywords growing fastest. With fewer than about 200 papers in the window, use `--days 90`.
   - Search the web for the last 30 days: new guidelines, calls for papers, funding calls, big trials, approvals, new public datasets.
   - For AI and software topics, look at new GitHub repositories and trending papers.
   - If the `last30days` skill is installed, use it for public discussion. Count that as interest, not evidence.

3. **Write 6 to 10 candidate questions.** Each names the people or data, the exposure or method, and the outcome. "AI in dermatology" is a field. "Do melanoma classifiers lose accuracy on darker skin when tested on outside data?" is a topic. Include at least two that are not obvious.

4. **Measure them together.** `litkit trend '"sepsis" AND "skin cancer"' '"melanoma" AND "large language model"' ...`
   Under 10 papers in a window is too few to call a trend.

5. **Judge each one by the seven rules in the guide.** Mark pass, weak or fail with a reason and a number beside it. Drop a topic that fails "there is room" or "we can finish it", however hot it is. For CDC WONDER, NHANES and similar data, read the warning in the guide and say what the paper adds beyond one simple query.

6. **Check the top 3 for real.** Search for the closest existing papers and open them. If one already answers the question, change the question or drop it.

7. **Save `research/topic.md`:** the ranked table with the date, then for each of the top 3: working title, question, why now (with numbers), the three closest papers with DOIs and what would be different, paper type, first data step, biggest risk.

8. Recommend one and let the user choose. Then `/noaman-search`.
