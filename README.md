# Reading Work Through Seven Facets

**Mapping job postings and work concepts to the seven Irreducibly Human facets.**

[Read the working draft](paper/manuscript.md) · [The facet map](facet-map/README.md) · [How to contribute](CONTRIBUTING.md) · [The coding kit](https://github.com/nikbearbrown/irreducibly-human-facets)

**We're inviting collaborators.** Review one claim, check a source, or take on one of the tasks listed below. You don't need to review the whole paper to help. To join, follow [Getting started](CONTRIBUTING.md#getting-started) in the contributor guide.

> **Coding in the blind round?** Hand in your codes first, and read this paper afterwards. The [coding kit](https://github.com/nikbearbrown/irreducibly-human-facets) has the instructions. Reading the paper, its issues or anyone else's codes before you hand in would make your coding no longer independent.

This paper is part of [Humanitarians AI's research](https://github.com/nikbearbrown/hai-research), led by Nik Bear Brown.

## Abstract

Most accounts of how AI will change work describe jobs through inventories of abilities, skills and tasks. We describe jobs through the seven facets of human capacity in the Irreducibly Human framework, from Pattern & Association, where machines are strongest, to Existential & Wisdom. We then build a public **facet map** from the language of job postings, and from named work concepts, to those facets, so that any posting can be placed on the facets it shows, even if only one line names one, and every placement names its reason. The map has 102 phrase patterns, a crosswalk of O\*NET's 52 abilities, 35 skills and 33 knowledge areas, and facet assignments for all 3,754 concepts in the Irreducibly Human Work Lexicon, 703 of them coded by two blind model coders who agreed on 92% (κ 0.88). Applied to 50,658 postings, it placed 94% on at least one facet beyond Pattern & Association. Against 240 posting lines coded independently by three model coders, its phrases were precise (71–100% by facet) but missed much (recall 27–75%). The coders agreed on 87.5% of line labels (κ 0.84), and two of them on 88.5% of 208 lines from fresh employers, but least on Metacognitive & Supervisory. Every coder so far is a Claude model; the map, its evidence and an open coding kit are public so that people and other models can test and extend them.

## Where the draft is

The [Critiq author-review reading copy and methods critique](paper/critiq-output/) are also available. The original manuscript is unchanged. Do not consult either while coding or drafting a blind round.

The working draft is [paper/manuscript.md](paper/manuscript.md): a rough draft of the whole paper, with interim results, dated 2026-11-27. It replaces the earlier methods-only version, which stays in the git history. The [facet map](facet-map/README.md) it describes is in `facet-map/`: the phrases, the O\*NET crosswalk, the lexicon layer, and `map_facets.py`, which maps any posting. Bracketed notes in the draft mark what is still missing: `[NEEDS]` a fact, `[CITATION NEEDED]` a source, `[ASSUMPTION]` an inference to confirm, `[AUTHOR DECISION]` a choice for the authors.

Alongside it:

- [paper/analysis-check.md](paper/analysis-check.md) and [paper/check-synthetic-agreement.py](paper/check-synthetic-agreement.py): an invented example that checks the paper's agreement arithmetic against the kit's scoring code, with no study data.
- [paper/figures/](paper/figures/): the two figures, and `build.py`, which redraws them.
- [paper/process/revision-notes.md](paper/process/revision-notes.md): how the draft was written and reviewed.

The instrument itself, the frozen coder guide, prompts and hand-in schema, lives in the [coding kit](https://github.com/nikbearbrown/irreducibly-human-facets), pinned in the paper to revision `f48fee6`.

## What needs to be done

- **Independent coding.** The most useful contribution now: people, and models outside the Claude family, coding the 208 lines of round 2 under unchanged instructions. Sign up through the [coding kit](https://github.com/nikbearbrown/irreducibly-human-facets).
- **Grow and test the facet map.** Propose phrases with invented examples, especially for Metacognitive & Supervisory, where 20 of 21 phrases are untested. Review the 24 proposed O\*NET skill assignments. See the [facet map](facet-map/README.md#add-or-change-a-phrase).
- **Review the 57 contested lexicon concepts,** and code a sample of agreed ones as a person, to test the two model coders. See [lexicon-coding](facet-map/lexicon-coding/README.md).
- **Fill the gaps the draft marks.** Above all the literature in section 2 (`[CITATION NEEDED]`): AI-exposure measures built on O\*NET, model coders compared with human coders, and syllabus coding.
- **Review the evaluation design.** Check the label definitions and denominators in section 4.3, and the syllabus weighting in section 4.6.
- **Propose a better sample of hands-on work.** Hands-on occupations are thin in the current sample, and the boundaries between verifying, troubleshooting and taking responsibility need clearer rules. Use synthetic examples.
- **Design the external validation** proposed in section 6.5: a trained human reference panel, held-out employers and course families, and a keyword baseline.
- **Check the related work** in section 2 against other job-posting annotation schemes.
- **Recommend a journal** Northeastern covers in full (see the [contributor guide](CONTRIBUTING.md#recommend-a-journal-northeastern-covers-in-full)).

## How to contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md). In short: read this README and the draft (unless you are coding in the blind round), pick one task, and email Nik at bear@bearbrown.co with the subject "Reading Work Through Seven Facets: contributor" to be added to the repository. Anyone can [open an issue](https://github.com/nikbearbrown/reading-work-through-seven-facets/issues/new) without emailing first.

## Licence

Copyright (c) 2026 Humanitarians AI Incorporated. The manuscript, figures and documentation are under CC BY 4.0, in [LICENSE-CC-BY.md](LICENSE-CC-BY.md). The facet map's data is under CC BY 4.0, and the Python files are under MIT, in [LICENSE](LICENSE). O\*NET element names are from the O\*NET 30.2 database, USDOL/ETA, under CC BY 4.0; the facet assignments are this project's. No job-posting text, syllabus text or coder hand-in is in this repository.
