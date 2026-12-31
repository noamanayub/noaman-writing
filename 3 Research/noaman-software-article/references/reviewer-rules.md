# Research Software Article Reviewer Rules

Applies to software papers targeting Journal of Open Source Software (JOSS), SoftwareX (Elsevier), Journal of Statistical Software (JSS), GigaScience, Bioinformatics (Application Notes), and Software Impacts.

## 1. Dual Evaluation Mandate: Paper AND Repository
Unlike ordinary research papers, software journals review BOTH the manuscript AND the actual software repository. A polished paper cannot rescue broken, undocumented, or trivial software.

## 2. Repository & Software Quality Checklist (JOSS / SoftwareX Standard)

### Licensing, Governance, and Openness
- **OSI-Approved License:** Plain-text `LICENSE` file in repository root (MIT, Apache-2.0, BSD-3-Clause, GPL-3.0, etc.) with accurate copyright holder and year. No custom or ambiguous license.
- **Open Development History:** Public version-controlled repository (GitHub/GitLab) with transparent commit history, issue tracker, and contribution guidelines (`CONTRIBUTING.md`, Code of Conduct).
- **Substantial Scholarly Effort:** Software must solve a meaningful research problem (not a trivial 50-line wrapper script or one-off analysis notebook).
- **Archival Persistence:** Release tagged (semantic versioning) and archivable with a persistent DOI (e.g., Zenodo integration).

### Installation, Functionality, and Automated Testing
- **Clean Install:** Clear, copy-pasteable installation instructions (`pip`, `conda`, `npm`, `cargo`, Docker) with pinned or bounded dependencies. Must install cleanly on a fresh environment without undocumented manual hacks.
- **Automated Test Suite:** Unit and/or integration tests executable via a single command (`pytest`, `R CMD check`, `cargo test`, etc.), ideally wired into CI (GitHub Actions). Tests must verify core scientific/numerical correctness, not just trivial imports.
- **Reproducible Examples:** Minimal working examples (MWE) or tutorials using bundled or openly downloadable sample data so reviewers can verify functionality in minutes.
- **Documentation:** Complete user guide, API reference, input/output schemas, edge-case behavior, and troubleshooting notes.

## 3. Manuscript Content Checklist

### Statement of Need (Critical for JOSS & SoftwareX)
- Clearly articulates the research problem, target user community, and why existing tools are insufficient.
- Explicitly compares the software against existing open-source and commercial alternatives (feature matrix or structured comparison) with fair, cited references.

### Software Architecture & Implementation
- High-level architecture diagram or clear modular breakdown of core components, data flow, and algorithmic choices.
- Explains key design trade-offs, performance characteristics, and scalability limits (memory, runtime, dataset size).

### Illustrative Examples & Validation
- Concrete research use case demonstrating real scientific output (figures, tables, or benchmarks).
- **Scientific Validation / Benchmarks:** Verify numerical accuracy against analytical solutions, gold-standard reference implementations, or published benchmarks.

### Impact & Ongoing Research Use
- For SoftwareX / Software Impacts: clearly distinguish **current impact** (papers, labs, workflows already using the tool) from **potential future impact**.
- Clearly state limitations, known failure modes, and planned maintenance/roadmap.

## 4. Common Rejection Triggers for Software Articles
- **Missing Statement of Need:** Paper explains *how* the code works but never convinces the reviewer *why* researchers need it instead of existing packages.
- **Unrunnable or Untested Code:** Reviewer cannot install the package or tests fail out of the box.
- **Paper Too Long or Too Academic (JOSS):** JOSS papers are concise (750 to 1,750 words) and focused on the software; dumping a full 5,000-word empirical study into a JOSS submission triggers revision/rejection.
- **Excessive Scope Requiring Code Rewrite (SoftwareX):** If core software architecture is broken or undocumented, editors reject and invite resubmission only after software overhaul.
- **Missing Author Contributions / Dependencies Attribution:** Failing to cite foundational libraries and datasets the software builds upon.
