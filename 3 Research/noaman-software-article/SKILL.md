---
name: noaman-software-article
description: Prepare a software paper for JOSS, SoftwareX or a similar journal. Checks the repository, picks the venue, compares with other tools and drafts the required sections. Use when the user wants to publish a tool, package, app or code as a paper.
argument-hint: "[repository path or link]"
---

# Software article

Software: $ARGUMENTS

Read `${CLAUDE_SKILL_DIR}/../noaman-research-writing/references/rules.md` and `references/reviewer-rules.md` inside this skill folder first.

A software paper is about a tool other researchers can use. If the main point is a scientific result, write a research paper and cite the code. If it is one script for one analysis, archive it with a DOI instead.

## 1. Is the repository ready?

Check the real files, not the README's claims:

- [ ] Open licence file
- [ ] Installs from its own instructions on a clean machine (try it)
- [ ] Tests that run and pass (run them)
- [ ] Documentation with a worked example
- [ ] Tagged release, changelog, contribution guide
- [ ] Public history of real development, not one big upload

Report what is missing before writing anything.

## 2. Choose the venue

**JOSS** (its documentation, read December 2026):
- Public repository for **more than six months**, with active work across that time. Newer projects are turned away with "not yet".
- Open-source licence. Clear use in research. Single-function helpers and thin wrappers are not accepted.
- Paper of **750 to 1750 words** in Markdown, stored with the code.
- Required sections: Summary, Statement of need, State of the field, Software design, Research impact statement, AI usage disclosure, Acknowledgements, References.
- The AI statement must name the tools, what they were used for, and how people checked the result. Leaving it out can mean rejection.

**SoftwareX:** open its current Guide for Authors and download the template. Take the word limit, figure limit and code metadata table from there, because these change and are not recorded here.

**Others:** Journal of Open Research Software, or a software or application note in a journal of the field.

Read the venue's page again on the day you start.

## 3. Find the other tools

Search papers, GitHub, PyPI and CRAN. Make one table: tool, what it does, what it lacks for this use, licence, last update. Then answer the question reviewers ask: why build this instead of adding to an existing one?

## 4. Collect proof

- Who uses it: papers, downloads, outside issues and pull requests. Only what can be shown.
- Speed or accuracy against another tool, with a script anyone can run.
- One real example from input to result.

## 5. Write

- Say what it does in words a non-programmer understands.
- Name the user and the problem, then the design choices and why they were made.
- One figure of the design, one of a result.
- Limits: sizes, platforms, cases it does not handle.
- No long function lists. Those belong in the documentation.

## 6. Before submitting

Archive the release on Zenodo and use that DOI. Add `CITATION.cff`. Cite the main packages it is built on. Then `/noaman-citations`, `/noaman-humanize` and `/noaman-peer-review`.
