<div align="center">

<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/noamans-writing-logo-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="assets/noamans-writing-logo.png" />
    <img src="assets/noamans-writing-logo.png" alt="Noaman's Writing" width="240" />
  </picture>
</h1>

### Cross-Agent Scientific Research, Writing, Peer-Review, and Book Publishing Skills

[![Agents](https://img.shields.io/badge/Agents-Claude%20%7C%20Gemini%20%7C%20Cursor%20%7C%20Codex-2180c3?style=for-the-badge)](#installation)
[![Python](https://img.shields.io/badge/Python-3.9%2B-2b556b?style=for-the-badge)](#prerequisites)
[![Standards](https://img.shields.io/badge/Standards-EQUATOR%20%7C%20COPE%20%7C%20ICMJE-2180c3?style=for-the-badge)](#built-in-journal-and-reviewer-standards)
[![Workflow](https://img.shields.io/badge/Workflow-Plan%20First%20%26%20Evidence%20Locked-2b556b?style=for-the-badge)](#why-noamans-writing)

**27 modular skills across 9 workflow stages** that teach AI coding agents to think like real journal editors, peer reviewers, and senior domain researchers. Take any research article, review paper, software paper, or academic book from initial topic to journal-ready submission.

[Quick Start](#quick-start) | [Installation](#installation) | [How to Use](#how-to-use-step-by-step) | [All Commands](#complete-command-and-folder-map) | [Standards](#built-in-journal-and-reviewer-standards) | [License](#license)

</div>

---

## Why Noaman's Writing?

Most AI writing assistants paraphrase numbers into shallow prose, invent citations, ignore reporting checklists, and rush ahead without asking what the researcher actually needs. **Noaman's Writing** fixes this with six core rules:

1. **Plan First and Confirm Between Stages:** Presents a clear plan, asks 3 to 5 focused questions before starting, and pauses between major stages for your approval.
2. **Quality Over Quantity:** Built for high-impact, methodologically sound work rather than thin or salami-sliced papers.
3. **Evidence-Locked Citations and Integrity Screening:** Every claim maps to a verified paper or table. Built-in tools verify DOIs and flag retractions, Expressions of Concern, corrigenda, preprints, and numbers outside their own confidence intervals.
4. **Deep Scientific Interpretation:** Replaces generic AI commentary with disciplined thinking frameworks (rival-explanation stress tests, base-rate and absolute-risk checks, anomaly interrogation, and causal-language discipline).
5. **Journal-Reviewer Mindset Built In:** Every research, review, and book skill includes its own `references/reviewer-rules.md` aligned with major publishers and EQUATOR checklists.
6. **EndNote, Mendeley, Zotero, and Modular LaTeX Ready:** Locks the existing reference style of drafts you are revising, exports clean `.ris` / `.bib` / `.enw` files, and splits LaTeX manuscripts into journal-ready modular files.

---

## Quick Start

### Windows (PowerShell)
```powershell
git clone https://github.com/noamanayub/noaman-writing.git
cd noaman-writing
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

### macOS / Linux (Bash)
```bash
git clone https://github.com/noamanayub/noaman-writing.git
cd noaman-writing
chmod +x install.sh && ./install.sh
```

Then open a new chat inside your paper's folder and type:

```text
/noaman-research-writing
```
*(In Gemini / Antigravity, Cursor, or Codex, you can also type: "Use the noaman-research-writing skill to start a new paper on [your topic].")*

---

## Installation

### Supported Agents

| Agent | Windows (PowerShell) | macOS / Linux (Bash) | Target Directory |
|---|---|---|---|
| **Claude Code** | `.\install.ps1 -Target claude` | `./install.sh --target claude` | `~/.claude/skills/`, `~/.claude/agents/`, `~/.claude/rules/` |
| **Gemini / Antigravity** | `.\install.ps1 -Target gemini` | `./install.sh --target gemini` | `~/.gemini/config/skills/` |
| **Cursor** | `.\install.ps1 -Target cursor` | `./install.sh --target cursor` | `~/.cursor/skills/` |
| **Codex** | `.\install.ps1 -Target codex` | `./install.sh --target codex` | `~/.codex/skills/` |
| **All four agents** | `.\install.ps1 -Target all` | `./install.sh --target all` | Installs cleanly into all four |

### Installer Options and Safety

- **Safe updates:** Both installers mark every folder they install with `.installed-by-noaman`. On re-runs, they only update folders they installed themselves and leave any custom skills with the same name untouched.
- **Keep Claude global rules clean (optional):** Pass `-SkipGlobalRules` (Windows) or `--skip-global-rules` (macOS/Linux) if you do not want `WIKIPEDIA-AI-RULES.md` copied into `~/.claude/rules/`.
- **Cross-agent multi-agent support:** Both installers bundle all folder guides into `noaman-research-writing/references/` and all 5 Noaman agent prompts into `noaman-research-writing/agents/` so non-Claude agents can run multi-agent gap checks and peer reviews seamlessly.

### Prerequisites

| Requirement | Purpose | Install / Note |
|---|---|---|
| **Python 3.9+** | Runs `litkit.py` (database search, citation map, DOI/retraction checks) and `paperkit.py` (offline number, citation, overlap, and taxonomy checks) | Required |
| **Word `.docx` files** | Reading `.docx` drafts in `paperkit.py` | Built-in via Python standard library (no extra package needed) |
| **`pypdf`** | Reading local PDF manuscripts | `python -m pip install pypdf` |
| **Graphviz** | Rendering taxonomy diagrams (`.svg` / `.png`) | Optional (for narrative reviews) |
| **R + `metafor`** | Running statistical meta-analyses and forest/funnel plots | Optional: `install.packages("metafor")` |
| **LaTeX (`TeX Live` / `MiKTeX`) or Overleaf** | Compiling modular `.tex` packages from `/noaman-latex-format` | Optional (for LaTeX journals) |

---

## How to Use (Step-by-Step)

Run the **full end-to-end pipeline** or call **any single skill alone** on an existing draft. Your original manuscript is never overwritten; all outputs are organized inside a `research/` folder in your project:

```text
your-paper-folder/
└── research/
    ├── project.md              # Status, decisions, KYP, AI disclosure log
    ├── library.csv / .ris      # Screened papers (opens in Excel / EndNote / Zotero)
    ├── gaps.md                 # Adversarial gap-check verdict
    ├── claims.csv              # Every claim mapped to its verified source
    ├── draft.md                # Evidence-locked manuscript draft
    ├── references.ris / .bib   # Verified reference exports
    ├── review.md / response.md # Pre-submission peer review and rebuttal letter
    └── journal.md / cover_letter.md
```

### Path 1: Start a Brand-New Paper (Full Pipeline)

```text
/noaman-research-writing full sepsis mortality in cutaneous melanoma
```

The agent plans first and pauses between major stages for your confirmation (with four major go/no-go decisions):

```text
Topic -> Search -> Gaps -> Paper-Type Plan -> Write -> Citations -> Plagiarism -> Humanize -> Peer Review -> (Optional LaTeX) -> Journal
```

1. **Topic & Community Map (`/noaman-topic`)** -> *Decision 1: Lock the topic and 3-sentence Know Your Paper (KYP) brief.*
2. **Database Search (`/noaman-search`)** -> Searches PubMed, Europe PMC, OpenAlex, and arXiv, flags retractions and preprints, and builds `library.csv`, `.json`, and `.ris`.
3. **Adversarial Gap Check (`/noaman-gaps`)** -> One finder agent proposes gaps; three independent checkers test whether each gap is already filled, matters, and is doable -> *Decision 2: Lock the gap.*
4. **Paper-Type Plan** -> Runs the matching research, review, or book skill to build the analysis plan, evidence table, taxonomy, and outline -> *Decision 3: Approve the outline.*
5. **Evidence-Locked Drafting (`/noaman-writeup`)** -> Builds `claims.csv` first, then drafts section by section using the 5-Step Deep Interpretation Protocol.
6. **Citations, Plagiarism, and Humanize (`/noaman-citations`, `/noaman-plagiarism`, `/noaman-humanize`)** -> Verifies DOIs/retractions/EoC/corrigenda/preprints, exports `.ris` and `.bib`, removes copied wording, and polishes prose while keeping every fact and hedge intact.
7. **Pre-Submission Peer Review (`/noaman-peer-review`)** -> Runs a fresh-context reviewer (or 3-seat panel: `methods`, `field`, `critic`) against publisher standards and reporting checklists.
8. **Optional LaTeX Packaging (`/noaman-latex-format`)** -> Splits the manuscript into `main.tex`, `sections/`, `tables/`, `figures/`, `references.bib`, `appendix.tex`, `supplementary.tex`, and anonymized `title_page.tex`.
9. **Journal Match & Submission (`/noaman-journal`)** -> Compares journals, screens out predatory venues, checks the live Guide for Authors, and drafts the cover letter and declarations -> *Decision 4: Choose the journal and submit.*

### Path 2: Single-Task Examples (On an Existing Paper)

| What you want to do | Example prompt |
|---|---|
| **Check and export references while keeping your existing style** | `/noaman-citations draft.docx` ("Verify all references, preserve the paper's existing Vancouver style, and export `references.ris` for EndNote and `references.bib` for LaTeX.") |
| **Audit your draft like a strict journal reviewer** | `/noaman-peer-review manuscript.md panel` ("Run a 3-reviewer panel targeting *The BMJ*.") |
| **Respond to real journal reviewer comments** | `/noaman-peer-review manuscript.md respond reviewer_comments.txt` |
| **Convert a draft into modular journal LaTeX + separate supplement** | `/noaman-latex-format draft.md Elsevier` |
| **Remove AI-sounding phrases without altering numbers or citations** | `/noaman-humanize discussion.md` |
| **Plan a book proposal or de-dissertationize a monograph** | `/noaman-book-monograph "Climate Epidemiology"` |

---

## Complete Command and Folder Map

Each numbered folder contains a clickable stage guide plus its modular skills and reviewer checklists:

| Folder | Guide | Commands Inside |
|---|---|---|
| **1 Start Here** | [START-HERE.md](1%20Start%20Here/START-HERE.md) | `/noaman-research-writing` (orchestrator, core rules, `litkit.py`, `paperkit.py`) |
| **2 Topic Selection** | [TOPIC-SELECTION.md](2%20Topic%20Selection/TOPIC-SELECTION.md) | `/noaman-topic` `/noaman-search` |
| **3 Research** | [RESEARCH.md](3%20Research/RESEARCH.md) | `/noaman-database-study` `/noaman-ai-study` `/noaman-clinical-study` `/noaman-case-report` `/noaman-software-article` |
| **4 Review** | [REVIEW.md](4%20Review/REVIEW.md) | `/noaman-narrative-review` `/noaman-scoping-review` `/noaman-systematic-review` `/noaman-meta-analysis` `/sr-screener` |
| **5 Writing** | [WRITING.md](5%20Writing/WRITING.md) | `/noaman-writeup` `/noaman-citations` `/noaman-latex-format` |
| **6 AI & Plag** | [AI-AND-PLAG.md](6%20AI%20%26%20Plag/AI-AND-PLAG.md), [WIKIPEDIA-AI-RULES.md](6%20AI%20%26%20Plag/WIKIPEDIA-AI-RULES.md) | `/noaman-humanize` `/noaman-plagiarism` `/humanizer` `/zero-slop` `/no-ai-slop` |
| **7 Multi Agents** | [MULTI-AGENTS.md](7%20Multi%20Agents/MULTI-AGENTS.md) | `/noaman-gaps` `/noaman-peer-review` and 5 specialized agent prompts |
| **8 Journal** | [JOURNAL.md](8%20Journal/JOURNAL.md) | `/noaman-journal` |
| **9 Books** | [BOOKS.md](9%20Books/BOOKS.md) | `/noaman-book-monograph` `/noaman-book-edited-volume` `/noaman-book-textbook-proposal` |

---

## Built-In Journal and Reviewer Standards

Shared standards live in `1 Start Here/noaman-research-writing/references/`, and every paper and book skill includes its own `references/reviewer-rules.md`:

- **Publisher Standards & Desk-Rejection Prevention:** Nature Portfolio, The Lancet, The BMJ, NEJM, JAMA, Elsevier, Springer Nature, Wiley, IEEE, ACM, JOSS, SoftwareX, Oxford University Press, and Cambridge University Press.
- **EQUATOR & Reporting Checklists:** CONSORT, STROBE, RECORD, TRIPOD+AI, CLAIM, CARE, ARRIVE 2.0, SRQR/COREQ, SANRA, PRISMA 2020, PRISMA-ScR, AMSTAR 2, Cochrane RoB 2 / ROBINS-I, and GRADE.
- **Ethics & Integrity:** COPE, ICMJE (including AI disclosure rules), CRediT authorship taxonomy, field-calibrated preprint rules, and automated + manual screening for retracted, withdrawn, Expression of Concern (`EOC`), corrigendum, predatory/hijacked, and paper-mill sources.
- **Citation Styles & Reference Managers:** Full formatting rules for APA 7th, MLA 9th, Harvard, Vancouver (ICMJE), AMA 11th, IEEE, Nature, Chicago, and ACS, Existing-Article Style-Lock, and import guides for EndNote, Mendeley, Zotero, JabRef, and Overleaf.

---

## License

Original files in **Noaman's Writing** are licensed under the **MIT License** (see [LICENSE](LICENSE)).

Bundled third-party skills retain their individual licenses in their respective subdirectories (note that `sr-screener` is licensed under **CC BY-NC 4.0**, non-commercial use only):

| Skill | Version | License |
|---|---|---|
| [humanizer](https://github.com/blader/humanizer) | 5.0.2 | MIT |
| [ZeroSlop](https://github.com/manavmishra/ZeroSlop) | 2.12.46 (offline scripts only) | MIT |
| [no-ai-slop](https://github.com/petergyang/no-ai-slop) | commit `000650b` | MIT |
| [sr-screener](https://github.com/Imbad0202/academic-research-skills) | 1.0.0 | CC BY-NC 4.0 (non-commercial) |

*(Third-party skills are configured not to auto-trigger on their own; invoke them explicitly by name when needed.)*
