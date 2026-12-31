# Topic selection

## Which skill for which job

| Job | Use |
|---|---|
| Find and rank topics | `/noaman-topic` |
| Collect the papers | `/noaman-search` |
| Test that the gap is real, with four agents | `/noaman-gaps` |
| See what people talk about this month | `/last30days` (add it first, see below) |

## What kind of topic we need

A topic goes forward only when all seven are true.

1. **One clear question.** It names the people or data, the exposure or method, and the outcome.
2. **It matters.** Someone would act on the answer, and a sourced number shows the size of the problem.
3. **It is moving.** More papers than a year ago, or a new guideline, drug, dataset or call for papers.
4. **There is room.** Nobody answered the same question in the last 2 years.
5. **We can finish it.** The data is open to us now and we know the method.
6. **It adds something.** Putting a new disease name into a common template adds nothing.
7. **It fits a paper type:**

| Paper | The topic also needs |
|---|---|
| Narrative review | About 30 or more primary papers, at least 3 approaches to compare, no good review from the last 2 years |
| Systematic review | One narrow question with no finished or registered review on it |
| Scoping review | A broad question that nobody has mapped |
| Meta-analysis | Studies that measured the same outcome the same way. Two is the minimum, five or more is useful. |
| Database study | Codes that exist in the data, enough cases in every group, and more than one simple query |
| AI study | Open data with patient IDs, a second dataset from another place for testing, a baseline to beat |
| Clinical study | Ethics approval that is realistic, and enough patients |
| Case report | Something rare or useful to learn from, and the patient's written consent |
| Software article | Working public code that people use. JOSS wants more than six months of public history. |

### Quality over quantity and Know Your Community (before committing)

Follow `ai-prompt-engineering-and-philosophy.md` before locking a topic: prioritize **quality over quantity** (10 strong diverse papers beat 100 thin ones), map the **5 parts of your community** (journals, conferences, theories, key researchers, centers), match your method (Theoretical, Experimental, Computational), sort papers into **Essential** vs **Related**, and write your 3-sentence **Know Your Paper (KYP)** brief before drafting.

### Say no to

- "A review of X" when two reviews came out in the last 2 years
- Growth that comes from one viral post or one paper
- Data that nobody will share with you
- "First study ever" as the only selling point
- A topic chosen only because it is trending

### Warning for papers on public data

Quick papers from CDC WONDER, NHANES and similar data are now watched closely. A 2026 study of 36 health datasets named nine with signs of paper-mill use, and both CDC WONDER and NHANES are on the list ([J Clin Epidemiol 2026](https://doi.org/10.1016/j.jclinepi.2026.112203)). Frontiers now asks for outside validation when a paper rests on simple queries of public data, and reported 1,382 NHANES papers rejected between May and September 2025 ([Frontiers](https://www.frontiersin.org/news/2025/09/15/cutting-through-fast-churn-science-how-frontiers-raised-the-bar)).

So "trends in deaths from X" needs more: a question written down before looking, a second data source that agrees, a test of why the trend changed, or a forecast checked against later real years.

## Tools for trends

| Tool | Good for | Note |
|---|---|---|
| `litkit.py rising` and `trend` | Fastest-growing keywords and topics in papers, trials and GitHub | Already here. Start with it. |
| [last30days](https://github.com/mvanhorn/last30days-skill) | Reddit, X, YouTube, Hacker News, GitHub and more, last 30 days | Shows interest, not evidence |
| [PubMed trending](https://pubmed.ncbi.nlm.nih.gov/trending/) | Medical papers people suddenly read | |
| [Hugging Face papers](https://huggingface.co/papers/trending) | AI papers | |
| [GitHub trending](https://github.com/trending) | New software | |
| [Google Trends](https://trends.google.com/trends/) | What the public searches for | Download the CSV by hand. Its old Python tool, pytrends, is archived. |

To add last30days, type these in Claude Code:

```
/plugin marketplace add mvanhorn/last30days-skill
/plugin install last30days
```

It is not installed for you, because it sends your topic words to many sites and its setup can ask to use your own Reddit or X login. You can say no to that: Reddit, Hacker News and GitHub work without it.

## Paper databases (free and official)

| Database | Good for | Used by `/noaman-search` |
|---|---|---|
| [PubMed](https://pubmed.ncbi.nlm.nih.gov/) | Medicine. Look here first. | yes |
| [Europe PMC](https://europepmc.org/) | PubMed plus preprints and free full text | yes |
| [OpenAlex](https://openalex.org/) | All fields, citation counts, journals | yes |
| [arXiv](https://info.arxiv.org/help/api/index.html) | AI, maths, physics | yes |
| [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) | Checking DOIs and retractions | yes, in `/noaman-citations` |
| [ClinicalTrials.gov](https://clinicaltrials.gov/data-api/api) | Trials that are running now | yes, in `/noaman-topic` |
| [Semantic Scholar](https://www.semanticscholar.org/product/api) | Similar papers | no |
| [bioRxiv and medRxiv](https://api.biorxiv.org/) | New preprints | through Europe PMC |
| [CORE](https://core.ac.uk/services/api), [Unpaywall](https://unpaywall.org/products/api) | Free full text | no |
| Embase, Scopus, Web of Science | Needed for systematic reviews | Export as RIS with your university login |

## Other tools for PubMed and papers

You do not need these to start. Add one only when the tools above are not enough.

| Tool | Use it when | Licence |
|---|---|---|
| [pubmed-mcp-server](https://github.com/cyanheads/pubmed-mcp-server) | You want PubMed with MeSH terms inside Claude: `claude mcp add pubmed-mcp-server -- npx -y @cyanheads/pubmed-mcp-server` | Apache-2.0 |
| [paper-search-mcp](https://github.com/openags/paper-search-mcp) | You want one tool for many sources with PDF download. Needs `uv`. Leave its Sci-Hub option off. | MIT |
| [arxiv-mcp-server](https://github.com/blazickjp/arxiv-mcp-server) | You read many arXiv papers | Apache-2.0 |
| [paperscraper](https://github.com/jannisborn/paperscraper) | You collect thousands of records in Python from PubMed, arXiv, bioRxiv, medRxiv, chemRxiv | MIT |
| [pyalex](https://github.com/J535D165/pyalex) | You use OpenAlex in Python | MIT |
| [rentrez](https://github.com/ropensci/rentrez) | You use PubMed in R | see repository |
| [Google DeepMind science-skills](https://github.com/google-deepmind/science-skills) | Science databases in Gemini | Apache-2.0 |
| [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | Lab and bioinformatics work | MIT |
| [academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | A second opinion. Already in your Codex and Gemini. | CC BY-NC 4.0 |

## Tools for web scraping

| Tool | Use it for |
|---|---|
| [Obscura](https://github.com/h4ckf0r0day/obscura) | Reading web pages. Already on your computer, so try it first: `obscura fetch <address> --dump text` |
| [Trafilatura](https://github.com/adbar/trafilatura) | Clean article text without menus and adverts |
| [Crawl4AI](https://github.com/unclecode/crawl4ai) | Many pages of one site as Markdown |
| [Scrapling](https://github.com/D4Vinci/Scrapling) | Sites that change their layout often |
| [Firecrawl](https://github.com/firecrawl/firecrawl) | A hosted service when you do not want to run anything. Needs an account. |
| [Playwright](https://github.com/microsoft/playwright) | Pages where you must click or fill in a form |
| [PRAW](https://github.com/praw-dev/praw) | Reddit through its official API |

## Rules for collecting data

1. **API or download button first.** Scrape only when there is neither.
2. **Read the site's terms and robots.txt.** Stop at a login, paywall or captcha. Do not go around it.
3. **Google Scholar** has no official API and blocks robots. Use OpenAlex or Semantic Scholar.
4. **Go slowly.** PubMed allows 3 requests a second without a key and 10 with a free key. arXiv asks for one every 3 seconds. Our tool keeps to this.
5. **Write down** the address, the date and the exact search. The methods section needs them.
6. **People's posts are data about people.** Ask your ethics board before studying them, and do not publish names.
7. **Never put patient data or an unpublished paper into an online tool.**
8. **Trending is not proof.** Posts and likes help you choose a topic. Only papers and official data go in the paper.
