# Reading Work Through Seven Facets

**A coding protocol for job postings and syllabi.**

[Read the working draft](paper/manuscript.md) · [How to contribute](CONTRIBUTING.md) · [The coding kit](https://github.com/nikbearbrown/irreducibly-human-facets)

**We're inviting collaborators.** Review one claim, check a source, or take on one of the tasks listed below. You don't need to review the whole paper to help. To join, follow [Getting started](CONTRIBUTING.md#getting-started) in the contributor guide.

> **Coding in the blind round?** Hand in your codes first, and read this paper afterwards. The [coding kit](https://github.com/nikbearbrown/irreducibly-human-facets) has the instructions. Reading the paper, its issues or anyone else's codes before you hand in would make your coding no longer independent.

This paper is part of [Humanitarians AI's research](https://github.com/nikbearbrown/hai-research), led by Nik Bear Brown.

## Abstract

Studies of how AI will change work usually describe jobs through occupational databases, which may not reach the capacities that matter most once machines take over pattern-matching. We use the seven facets of the Irreducibly Human framework as labels for kinds of work, and ask whether independent readers can apply them reliably to job postings and course syllabi. Mapped onto the facets, 47 of O\*NET's 52 abilities fall in the first two. In 240 posting lines from 12 job families every facet appeared, though fewer than half of the job-related lines named an act. Two blind model coders agreed on 87.5% of line labels (κ 0.84), and on 88.5% (κ 0.84) of 208 fresh lines from 12 other employers, but their agreement on Metacognitive & Supervisory fell from κ 0.61 to 0.32. Across 19 graduate syllabi, graded work was mostly Pattern & Association, and several courses practise supervisory work that they don't grade. Every coder so far is a Claude model, so the agreement is an upper bound, not human reliability. An open coding kit invites people and models from other providers to code the fresh round.

## Where the draft is

The working draft is [paper/manuscript.md](paper/manuscript.md): a rough draft of the whole paper, with interim results, dated 2026-11-27. It replaces the earlier methods-only version, which stays in the git history. Bracketed notes in the draft mark what is still missing: `[NEEDS]` a fact, `[CITATION NEEDED]` a source, `[ASSUMPTION]` an inference to confirm, `[AUTHOR DECISION]` a choice for the authors.

Alongside it:

- [paper/analysis-check.md](paper/analysis-check.md) and [paper/check-synthetic-agreement.py](paper/check-synthetic-agreement.py): an invented example that checks the paper's agreement arithmetic against the kit's scoring code, with no study data.
- [paper/figures/](paper/figures/): the two figures, and `build.py`, which redraws them.
- [paper/process/revision-notes.md](paper/process/revision-notes.md): how the draft was written and reviewed.

The instrument itself, the frozen coder guide, prompts and hand-in schema, lives in the [coding kit](https://github.com/nikbearbrown/irreducibly-human-facets), pinned in the paper to revision `f48fee6`.

## What needs to be done

- **Independent coding.** The most useful contribution now: people, and models outside the Claude family, coding the 208 lines of round 2 under unchanged instructions. Sign up through the [coding kit](https://github.com/nikbearbrown/irreducibly-human-facets).
- **Fill the gaps the draft marks.** Above all the literature in section 2 (`[CITATION NEEDED]`): AI-exposure measures built on O\*NET, model coders compared with human coders, and syllabus coding.
- **Review the evaluation design.** Check the label definitions and denominators in section 4.3, and the syllabus weighting in section 4.5.
- **Propose a better sample of hands-on work.** Hands-on occupations are thin in the current sample, and the boundaries between verifying, troubleshooting and taking responsibility need clearer rules. Use synthetic examples.
- **Design the external validation** proposed in section 6.5: a trained human reference panel, held-out employers and course families, and a keyword baseline.
- **Check the related work** in section 2 against other job-posting annotation schemes.
- **Recommend a journal** Northeastern covers in full (see the [contributor guide](CONTRIBUTING.md#recommend-a-journal-northeastern-covers-in-full)).

## How to contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md). In short: read this README and the draft (unless you are coding in the blind round), pick one task, and email Nik at bear@bearbrown.co with the subject "Reading Work Through Seven Facets: contributor" to be added to the repository. Anyone can [open an issue](https://github.com/nikbearbrown/reading-work-through-seven-facets/issues/new) without emailing first.

## Licence

Copyright (c) 2026 Humanitarians AI Incorporated. The manuscript, figures and documentation are under CC BY 4.0, in [LICENSE-CC-BY.md](LICENSE-CC-BY.md). The two Python files are under MIT, in [LICENSE](LICENSE). No job-posting text, syllabus text or coder hand-in is in this repository.
