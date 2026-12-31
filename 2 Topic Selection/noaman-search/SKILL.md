---
name: noaman-search
description: Search PubMed, Europe PMC, OpenAlex and arXiv for research papers from the last 3 to 5 years plus landmark papers, and save a clean library for Excel, Zotero and EndNote. Use when the user wants papers, literature, references or evidence on a topic.
argument-hint: "[topic or question]"
---

# Literature search

Topic: $ARGUMENTS

Read `${CLAUDE_SKILL_DIR}/../noaman-research-writing/references/rules.md` first.
Tool: `python "${CLAUDE_SKILL_DIR}/../noaman-research-writing/scripts/litkit.py"` (called `litkit` below).

## Steps

1. **Break the question into 2 or 3 ideas.** For each, list the words authors really use: synonyms, abbreviations, old names, British and American spelling. Join words for one idea with OR, join ideas with AND:
   `'("skin cancer" OR melanoma OR "cutaneous malignancy") AND (sepsis OR septicemia OR septicaemia)'`
   Use plain words, quotes, AND, OR, NOT and brackets. These work in all four databases.

2. **Search the last 3 years.** `litkit search '<query>' --years 3 --max 50 --out research`
   Ten most-cited older papers come along, marked `landmark?`.

3. **Test the query.** Name two or three papers that must be there. If one is missing, find out which word it uses and add that word. If most results are off topic, drop the loosest word. Two or three rounds are normal, and the library keeps adding without duplicates.

4. **Too few papers?** Run again with `--years 5`. For a systematic review or meta-analysis use `--from 1900-01-01 --max 9000`, make sure the tool does not print NOT ALL FETCHED, and `--sources pubmed` when a query uses PubMed-only tags such as `[MeSH]` or `[pt]`.

5. **Screen.** Read title and abstract in `library.json`. Fill `decision` in `library.csv` with `keep`, `maybe` or `drop`, and give the reason for each drop in `notes`. Judge on the question asked, not on whether the result is convenient. Keep papers that disagree.

6. **Find the real landmarks.** `litkit map research` counts which older papers your kept papers cite most and draws the citation map. Add the ones your argument needs, by searching their title with `--from`.

7. **Get full text** for every paper the argument will rest on. `oa_url` holds the free copy when one exists. If only the abstract is reachable, say so in `notes`, and ask the user for the PDF when the paper matters.

8. **Report:** how many found, kept and dropped, by year; the landmarks; what is thin or missing; which papers were read in full.

## Know the limits

- These databases are free. Embase, Scopus and Web of Science need a login. For a systematic review, ask the user to export from at least one of them as RIS.
- `search_log.csv` holds the exact query, date and number of hits for each database. The methods section needs it.
- If the tool says a database failed, run it again before reporting numbers.
- `TOPIC-SELECTION.md` in the same folder as `rules.md` lists other databases and scraping tools, with the rules for using them. Reach for those only when these four miss something.
- The tool marks retracted papers and counts preprints. Drop retracted papers immediately. For preprints, check whether a peer-reviewed journal or conference version exists and replace the preprint with it (for scoping reviews or grey-literature arms, keep preprints only if explicitly tagged as non-peer-reviewed and separated in synthesis).
