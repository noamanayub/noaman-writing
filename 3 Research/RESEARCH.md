# Research papers

A research paper reports what you found from data. Each type has its own folder and command.

## Which skill for which paper

| You have | Use | Checklist |
|---|---|---|
| Public health data: CDC WONDER, NHANES, SEER, a registry | `/noaman-database-study` | STROBE and RECORD |
| A model you trained or tested, or ChatGPT-style models compared | `/noaman-ai-study` | TRIPOD+AI, TRIPOD-LLM, CLAIM |
| Your own patients, hospital records or a questionnaire | `/noaman-clinical-study` | STROBE |
| One unusual patient, or a few | `/noaman-case-report` | CARE |
| A tool or package other researchers can use | `/noaman-software-article` | The journal's own list |

All checklists are free at the [EQUATOR Network](https://www.equator-network.org/).

## Data sources

| Source | What it has | Access |
|---|---|---|
| [CDC WONDER](https://wonder.cdc.gov/) | US deaths, births, cancer | Open |
| [data.cdc.gov](https://data.cdc.gov/) | Hundreds of CDC tables, with an API | Open |
| [NHANES](https://wwwn.cdc.gov/nchs/nhanes/) | US survey with exams and blood tests | Open. Read the [2026 quality note](https://wwwn.cdc.gov/nchs/nhanes/QualityAnalysesGuidelines.aspx) first. |
| [SEER](https://seer.cancer.gov/data/) | US cancer registry | Free, after an agreement |
| [GBD Results](https://vizhub.healthdata.org/gbd-results/) | Disease burden by country | Free account |
| [WHO data](https://www.who.int/data/gho/info/gho-odata-api) | Health numbers by country, with an API | Open |
| [PhysioNet](https://physionet.org/) | MIMIC and other hospital data | Training course and agreement |
| [ISIC Archive](https://www.isic-archive.com/) | Skin lesion images | Open |
| [openFDA](https://open.fda.gov/) | Side-effect reports, drug labels | Open |
| [GDC](https://portal.gdc.cancer.gov/) | Cancer genomics, including TCGA | Partly open |

## Tools

| Tool | For |
|---|---|
| [Joinpoint](https://surveillance.cancer.gov/joinpoint/) | Trends: APC and AAPC |
| [nhanesA](https://github.com/cjendres1/nhanes) | NHANES in R |
| `paperkit.py numbers` | Finds estimates that sit outside their own confidence interval |
| `litkit.py` | Finds earlier studies on the same data |

## Rules for every research paper

1. Write the question, the main outcome and the analysis plan before you see any result.
2. One main question per paper.
3. Sort out ethics before you touch the data: approval, exemption, or a reason why none is needed.
4. Give the size of the effect with its 95% CI. A p-value alone says little.
5. Report everything you planned, also what showed nothing.
6. Observational data shows "associated with". It does not show "caused".
7. Keep the raw data untouched, and save the code or program settings.
8. Numbers in the abstract, text, tables and figures must agree.
9. No names, dates of birth or photos of patients in any AI tool.
10. A paper on public data needs more than one simple query. See the warning in `TOPIC-SELECTION.md`.
