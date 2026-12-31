# Writing Quality, Argument Architecture, and Common Paper Mistakes

Synthesized from top peer-review rubrics and leading open-source academic writing skills (including reverse outlining, evidence-locked auditing, claim-evidence alignment, and anti-slop scientific prose).

## 1. Argument Architecture & Structural Checks

### One Paragraph, One Message (Reverse Outlining)
- Extract the first (topic) sentence of every paragraph in the Introduction and Discussion.
- Read ONLY those topic sentences in sequence. They must form a coherent, complete mini-essay of the paper's argument.
- **Red flags:**
  - A paragraph that tries to make two or three unrelated points (split it).
  - A paragraph whose core point is buried in the last sentence instead of the opening sentence (front-load it).
  - A paragraph that merely lists "Author A did X. Author B did Y. Author C did Z." without synthesizing a pattern, contrast, or gap.

### The Introduction Funnel (4-Move Structure)
1. **Context & Importance:** What is the problem and why does it matter broadly?
2. **Knowns:** What has the field already established (synthesized thematically, not chronologically)?
3. **Specific Gap / Tension:** What exact limitation, contradiction, or unanswered question remains?
4. **Objective / Contribution:** What this study specifically does to close that gap (and, in CS/engineering/high-impact journals, a brief preview of the core methodological approach and main finding).

### Term & Symbol Self-Containment
- Every abbreviation, acronym, dataset name, and technical symbol must be defined at its first appearance in the Abstract AND again at its first appearance in the main text.
- Never use two different names for the same variable, cohort, metric, or model across sections (for example, calling a group "high-risk cohort" in Methods and "severe group" in Table 2).

## 2. Claim-Evidence Alignment (The #1 Substantive Audit)

Map every major claim in the Title, Abstract, Introduction, and Discussion to its exact supporting artifact:

| Claim Type | Required Evidence | Common Violation to Flag |
|---|---|---|
| Causal claim ("X causes Y", "X reduces Y") | Randomized experiment or rigorous causal inference design with sensitivity checks | Using causal verbs for cross-sectional, ecological, or observational associations |
| Comparative claim ("outperforms", "superior to") | Direct head-to-head comparison on same data/protocol with statistical significance or uncertainty intervals | Comparing numbers copied from other papers under different setups, or ignoring overlapping CIs |
| Generalizability claim ("broadly applicable", "globally") | Multi-center, multi-population, or external validation data | Extrapolating from a single center, single country, or narrow convenience sample |
| Literature gap claim ("first study to...", "no prior work...") | Systematic or thorough search confirming absence | Claiming priority without checking recent 3 to 5 years of literature |
| Clinical/policy recommendation ("clinicians should...") | Strong direct clinical evidence with benefit-harm assessment | Jumping from an in-vitro, animal, or small retrospective study to clinical directives |

## 3. High-Frequency Paper Mistakes to Catch Automatically

### Statistical & Numerical Mistakes
- **Abstract vs Text vs Table Mismatch:** Numbers, N values, percentages, p-values, or CIs disagree across sections.
- **Impossible Confidence Intervals:** Point estimate falls outside its own 95% CI, or lower bound exceeds upper bound.
- **Percentages Without Denominators:** Reporting "42% improved" without stating `n/N` (e.g., `21/50`).
- **P-Value Misinterpretation:** Treating `p = 0.06` as "no effect" or "proves equivalence", or claiming `p < 0.001` means a large clinical effect without reporting effect size.
- **Spin (Reporting Bias):** Highlighting a non-significant primary outcome as "trending toward significance" or pivoting the Abstract to a secondary/subgroup finding while burying the null primary outcome.
- **Missing Multiple-Testing Correction:** Running dozens of subgroup tests or correlations and highlighting `p < 0.05` hits without adjustment or exploratory labeling.
- **Table/Figure Redundancy:** Repeating every single number from a table verbatim in the Results prose instead of highlighting key patterns and referencing the table.

### Structural & Presentation Mistakes
- **Methods Leaking into Results (or Discussion):** Describing how a test was run inside Results, or introducing brand-new results/numbers for the first time inside Discussion.
- **Non-Standalone Figures and Tables:** A reader should understand every figure and table without hunting through the main text. Legends must specify sample size (n), units, error bar definitions (SD vs SEM vs 95% CI), statistical tests, and all abbreviations.
- **Weak Limitations Section:** Listing generic excuses ("small sample size, future studies needed") instead of analyzing the specific direction and magnitude of potential bias (e.g., selection bias, residual confounding, measurement error) and how it could affect the conclusions.

## 4. Natural Academic Prose (Anti-Slop Rules)

Reviewers immediately lose trust when a paper reads like generic AI output or promotional marketing. Enforce these prose rules:
- **Cut Hype & Filler Words:** Flag and replace empty superlatives and AI clichés: "delve into", "tapestry", "testament to", "pivotal", "groundbreaking", "revolutionary", "game-changer", "realm of", "it is worth noting that", "in today's fast-paced world", "serves as a beacon", "underscore the importance of" (when overused).
- **Prefer Concrete Verbs and Short Clauses:** Replace bloated nominalizations ("conducted an investigation into the determination of") with direct verbs ("investigated", "measured", "tested").
- **Calibrated Hedging:** Match certainty to evidence strength ("suggests", "is associated with", "indicates" for observational data; "demonstrates", "shows" for direct experimental results). Avoid double-hedging ("may potentially possibly suggest").
- **Consistent Tense:**
  - Established facts and general truths: present tense ("Sepsis causes organ dysfunction").
  - Your study's methods and results: past tense ("We analyzed 12,450 records; mortality declined by 4.2%").
  - Referring to tables, figures, and current paper structure: present tense ("Table 2 summarizes baseline characteristics").

## 5. Advanced Diagnostic Gates (From Top Community Peer-Review Skills)

Apply these four extra quality gates during any thorough manuscript audit:

1. **Frame-Lock Check:** Compare the research question and framing in the Title/Abstract/Introduction against the actual analysis in Methods/Results and claims in Discussion. Flag any silent "frame drift" (for example, introducing a causal mechanism question in the Intro, running a descriptive correlation in Results, and concluding with policy prescriptions).
2. **Concession Threshold Check:** Inspect the Limitations section. If a limitation admitted by the authors fundamentally invalidates their primary claim (rather than merely bounding its scope), flag it as a `MAJOR` or `FATAL` defect instead of letting a brief caveat excuse a broken design.
3. **6-Mode AI Reviewer Failure Gate (Self-Check Before Outputting Review):**
   - Do not give sycophantic praise that softens a fatal flaw.
   - Do not hallucinate missing citations, statistics, or venue rules.
   - Do not give generic advice ("improve clarity", "expand discussion") without exact paragraph locations and concrete fixes.
   - Do not invent fake numerical precision or fake scores without criteria.
   - Do not silently rewrite the author's entire manuscript when asked only for an audit (report defects first; edit only when requested).
   - Do not confuse cosmetic grammar edits with scientific verification.
4. **Revision Verification Gate (For Second-Round Audits):** When auditing a revised manuscript alongside a prior review, verify whether each previously raised `FATAL` or `MAJOR` defect was *actually resolved in the manuscript text and data*, not merely acknowledged politely in the rebuttal letter.
