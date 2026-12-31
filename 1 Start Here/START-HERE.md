# Start here

Open your AI coding agent (Claude Code, Gemini / Antigravity, Cursor, or Codex) in the folder of your paper and type one of these.

| You type | What happens |
|---|---|
| `/noaman-research-writing help` | Shows every command and where this paper stands |
| `/noaman-research-writing new sepsis in melanoma` | Starts a new paper on that topic |
| `/noaman-research-writing full sepsis in melanoma` | Plans first, pauses between stages for confirmation, with four major go/no-go decisions (topic, gap, outline, journal) |
| `/noaman-research-writing next` | Carries on from the last finished step |

## The path

topic -> search -> gaps -> plan for your paper type -> write -> citations -> plagiarism -> humanize -> peer review -> (optional latex) -> journal

The agent plans first and pauses between major stages for your confirmation, with four major go/no-go decisions: the topic, the gap, the outline, and the journal. Every command also works alone, so you can use only `/noaman-humanize` on an old paper if that is all you need.

## Where your work is saved

Each paper gets its own `research` folder. It holds the paper list (opens in Excel), the gaps, the draft, the review and the cover letter. Your own manuscript is never overwritten.

## What is in this folder

| File | What it is |
|---|---|
| `noaman-research-writing/SKILL.md` | The main skill, Noaman's Writing |
| `noaman-research-writing/references/rules.md` | Rules that every command follows: planning, honest sources, age of papers, AI statement |
| `noaman-research-writing/references/reporting-guidelines.md` | Which checklist goes with which paper |
| `noaman-research-writing/references/publisher-standards.md` | What Nature, Lancet, BMJ, NEJM, Elsevier, Springer, Wiley, IEEE, and ACM editors screen for, plus 10 desk-rejection triggers |
| `noaman-research-writing/references/writing-quality-and-mistakes.md` | Reverse outlining, claim-evidence lock, statistical traps, Frame-Lock Check, Concession Threshold, 6-Mode AI Failure Gate, and anti-slop rules |
| `noaman-research-writing/references/ethics-integrity-reproducibility.md` | COPE, ICMJE AI disclosure, CRediT, IRB/registration, citation integrity, and data/code sharing |
| `noaman-research-writing/references/scientific-interpretation-and-thinking.md` | Nobel-caliber and field-specific scientific thinking, deep interpretation protocol (Feynman, Kahneman, McClintock, Bradford Hill, Whitesides, Medawar, Duflo/Ostrom) |
| `noaman-research-writing/references/ai-prompt-engineering-and-philosophy.md` | AI prompt engineering rules (P-R-C-T-E-O-V), Quality over Quantity, Know Your Paper (KYP), and Know Your Community |
| `noaman-research-writing/scripts/litkit.py` | Searches the free paper databases, finds trends, checks references |
| `noaman-research-writing/scripts/paperkit.py` | Checks citations, numbers and copied wording, draws the taxonomy. Works without internet. |

## Installing in Any Agent (Claude, Gemini / Antigravity, Cursor, Codex)

Run `install.ps1` (Windows) or `./install.sh` (macOS / Linux) from the repository root folder:
- **Claude Code:** `powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target claude`
- **Gemini / Antigravity:** `powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target gemini`
- **Cursor:** `powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target cursor`
- **Codex:** `powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target codex`
- **All agents:** `powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target all`

The installer places all skills as siblings, copies every folder guide into `noaman-research-writing/references/`, and bundles the 5 agent prompts into `noaman-research-writing/agents/` (plus `~/.claude/agents/` for Claude Code).
