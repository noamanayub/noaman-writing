# Review papers

A review answers a question from studies that other people did. The biggest mistake is a summary: "Smith did this, Lee did that". Reviewers want studies put in groups and the groups compared.

## Which skill for which review

| Your question | Use | Checklist | Register at |
|---|---|---|---|
| Explain and compare the approaches in a field | `/noaman-narrative-review` | SANRA | Not needed |
| One narrow question, every study wanted | `/noaman-systematic-review` | PRISMA 2020 | PROSPERO |
| What has been studied on a broad topic | `/noaman-scoping-review` | PRISMA-ScR | OSF. PROSPERO does not take scoping reviews. |
| One number from many similar studies | `/noaman-meta-analysis` | PRISMA 2020 | With the systematic review |
| Hundreds or thousands of titles to screen | `/sr-screener` | | |

A meta-analysis is the statistics step of a systematic review. It cannot stand alone.

## Six steps that make a review strong

1. **Check for earlier reviews.** Two recent papers and no review is not enough to start: with two papers there is nothing to compare. You need about 30 primary papers and either no review, an old review with many papers after it, or a clearly different angle.
2. **Group the studies by approach.** Group 1 uses approach A, group 2 uses approach B. Year or country is not an approach.
3. **Give strengths and weaknesses of each group,** with the evidence behind each one.
4. **Draw a taxonomy figure.** One picture of the groups and sub-groups.
5. **Compare the groups in one main table.** A long table with every single study goes in the supplement.
6. **Map the citations.** `litkit.py map` counts which older papers your own papers cite most. Cite the ones your argument uses. Citing every famous paper is padding.

These numbers are working guides, not official limits.

## How old may the papers be

| Review | Age |
|---|---|
| Narrative | Main evidence from the last 3 years, up to 5 if needed. Landmark papers of any age. |
| Systematic, scoping, meta-analysis | No limit, unless the protocol gives a real reason. Cochrane advises against arbitrary date limits, because a cut can change the answer. |

## Tools

| Tool | For |
|---|---|
| [PROSPERO](https://www.crd.york.ac.uk/prospero/) | Registering a systematic review before you screen |
| [OSF Registries](https://osf.io/registries) | Registering a scoping review |
| [PRISMA](https://www.prisma-statement.org/) and its [flow diagram maker](https://estech.shinyapps.io/prisma_flowdiagram/) | Checklist and the flow figure |
| [Rayyan](https://www.rayyan.ai/) | Two people screening the same list |
| [ASReview](https://github.com/asreview/asreview) | Shows likely papers first. Free, runs on your computer. |
| [SR-Accelerator](https://sr-accelerator.com/) | Turns a PubMed search into one for other databases, removes duplicates |
| [Risk of bias tools](https://www.riskofbias.info/) | RoB 2, ROBINS-I |
| [robvis](https://github.com/mcguinlu/robvis) | Risk-of-bias figures |
| [metafor](https://www.metafor-project.org/) | The statistics behind `/noaman-meta-analysis` |
| [GRADEpro](https://www.gradepro.org/) | How certain the evidence is |
| [Connected Papers](https://www.connectedpapers.com/), [Litmaps](https://www.litmaps.com/) | Finding papers you missed |
| [bibliometrix](https://www.bibliometrix.org/) | Maps of thousands of papers |
| [Cochrane Handbook](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current) | The rule book |
