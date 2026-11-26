# Reading Work Through Seven Facets

**A coding protocol for job postings and syllabi.**

[Read the working draft](paper/manuscript.md) · [How to contribute](CONTRIBUTING.md) · [The coding kit](https://github.com/nikbearbrown/irreducibly-human-facets)

**We're inviting collaborators.** Review one claim, check a source, or take on one of the tasks listed below. You don't need to review the whole paper to help. To join, follow [Getting started](CONTRIBUTING.md#getting-started) in the contributor guide.

> **Coding in the blind round?** Hand in your codes first, and read this paper afterwards. The [coding kit](https://github.com/nikbearbrown/irreducibly-human-facets) has the instructions. Reading the paper, its issues or anyone else's codes before you hand in would make your coding no longer independent.

This paper is part of [Humanitarians AI's research](https://github.com/nikbearbrown/hai-research), led by Nik Bear Brown.

## Abstract

A job posting that asks someone to investigate a fault, check the proposed fix, and authorize a return to service names three demands. A skills list might index all three under maintenance. We propose a seven-facet rubric for distinguishing such demands in job postings and, with a separate evidence rubric, in course syllabi. The job protocol codes a line's mode, primary facet, optional secondary facet and confidence. The syllabus extension separates named objectives, practice and assessment. A frozen guide and common hand-in schema make independent coding possible. This manuscript presents the method and evaluation design, not a validated scale or a forecast of automation.

## Where the draft is

The working draft is [paper/manuscript.md](paper/manuscript.md). It is the public methods version: findings from the open replication are withheld while independent coding is underway.

Alongside it:

- [paper/analysis-check.md](paper/analysis-check.md) and [paper/check-synthetic-agreement.py](paper/check-synthetic-agreement.py): an invented example that checks the paper's agreement arithmetic against the kit's scoring code, with no study data.
- [paper/figures/](paper/figures/): the two figures, and `build.py`, which redraws them.
- [paper/process/revision-notes.md](paper/process/revision-notes.md): how the draft was written and reviewed.

The instrument itself, the frozen coder guide, prompts and hand-in schema, lives in the [coding kit](https://github.com/nikbearbrown/irreducibly-human-facets), pinned in the paper to revision `f48fee6`.

## What needs to be done

- **Independent coding.** The most useful contribution now: people, and models outside the Claude family, coding the 208 lines of round 2 under unchanged instructions. Sign up through the [coding kit](https://github.com/nikbearbrown/irreducibly-human-facets).
- **Review the evaluation design.** Check the label definitions and denominators in section 5.1, and the syllabus weighting rules in section 4.2.
- **Propose a better sample of hands-on work.** Hands-on occupations are thin in the current sample, and the boundaries between verifying, troubleshooting and taking responsibility need clearer rules. Use synthetic examples.
- **Design the external validation** proposed in section 5.2: a trained human reference panel, held-out employers and course families, and a keyword baseline.
- **Check the related work** in section 2 against other job-posting annotation schemes.
- **Recommend a journal** Northeastern covers in full (see the [contributor guide](CONTRIBUTING.md#recommend-a-journal-northeastern-covers-in-full)).

## How to contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md). In short: read this README and the draft (unless you are coding in the blind round), pick one task, and email Nik at bear@bearbrown.co with the subject "Reading Work Through Seven Facets: contributor" to be added to the repository. Anyone can [open an issue](https://github.com/nikbearbrown/reading-work-through-seven-facets/issues/new) without emailing first.

## Licence

Copyright (c) 2026 Humanitarians AI Incorporated. The manuscript, figures and documentation are under CC BY 4.0, in [LICENSE-CC-BY.md](LICENSE-CC-BY.md). The two Python files are under MIT, in [LICENSE](LICENSE). No job-posting text, syllabus text or coder hand-in is in this repository.
