# Reading Work Through Seven Facets: A Traceable Map for Job Postings and Syllabi

*Rough revised reading copy, 27 November 2026. This is an interim methods paper. The [full working manuscript](../manuscript.md) remains intact.*

> **Blind round contributors:** Do not read this or the review before submitting your coding. Use the [coding kit](https://github.com/nikbearbrown/irreducibly-human-facets) without consulting examples in the paper.

## Abstract

Occupational descriptors, job advertisements, and syllabi make different kinds of evidence about work visible. We developed a facet map to connect explicit descriptions of acts to seven interpretive labels, while retaining the reason for each assignment. The public map contains 102 phrase patterns, a crosswalk of the O\*NET 30.2 abilities, skills, and knowledge domains, and facet assignments for 3,051 of 3,754 concepts in a linked work lexicon. In one November 2026 convenience snapshot, 94% of the 50,658 postings with parsed duty lines matched at least one pattern beyond Pattern & Association. Two blinded Claude runs agreed on 210 of 240 development lines and 184 of 208 fresh-employer lines, while agreeing less on supervisory labels. Phrase comparisons against model labels were made on development lines. These results describe rule coverage and same-family coding agreement, not human validity, prevalence in the economy, or automation potential.

## Introduction

A posting can state a task, specify a condition of employment, or name a trait that an author assumes a reader will recognize. These statements are not equivalent evidence. A role may name a technology without asking for diagnostic responsibility; a course may declare a learning goal without assessing it. Collapsing these distinctions produces counts that look comparable even though they answer different questions.

We ask whether an auditable mapping can expose those distinctions, whether independent applications of a frozen guide agree, and which decisions need adjudication. The criterion is recoverable evidence for each label, not a score of how human a job is. An absent phrase match is weak evidence about a document and no evidence that an act is absent from a real job.

## Methods

### Representation

The seven facets are Pattern & Association, Embodied & Sensorimotor, Social & Personal, Metacognitive & Supervisory, Causal & Counterfactual, Collective & Distributed, and Existential & Wisdom. They are non-ordinal. The coding guide separates the type of statement from its substantive facet, allows secondary facets when justified, and retains insufficient and out-of-scope categories. Phrase matches provide evidence for the six nondefault facets. The default assigned by the phrase implementation is an analytical convention: absence of a hit is not positive evidence for Pattern & Association. The O\*NET crosswalk and work-lexicon assignments are independent concept layers, not ratings of a worker or evidence that a named skill was used. See the [public map and implementation](../../facet-map/README.md).

### Sampling and comparisons

The archived description in the full draft reports 53,331 postings with text from three employer job-board services on November 11. The duty parser found lines in 50,658. The remaining 2,673 are excluded from the phrase-rate denominator, not counted as negatives. This frame overrepresents technology employers. Twelve purposively stratified postings supplied 240 development lines, including 186 about the job. The fresh round drew 208 lines from 12 postings at 12 employers disjoint from the first round, under the same general frame. [NEEDS: publish the round-1 seed and family list or describe the access restriction.]

The guide-writing coder was not blind. Two independently run Claude models used the frozen guide without seeing each other's labels. Record both the requested model and served metadata; one requested model in the first round was served as Opus, and is described accordingly. The headline compares exact line labels over all retained lines and reports Cohen's κ beside numerators. Conditional estimates on jointly faceted or duty lines are diagnostics, not replacements for unconditional agreement. The phrase matcher is compared against each coder's primary-or-secondary facet on development lines; these comparisons must not be read as out-of-sample validation. Report posting-cluster uncertainty when enough independent postings are available; avoid tight line-level intervals that ignore clustering.

The syllabus extension uses 19 graduate syllabi at one institution across three guide versions. Coding distinguishes named, intended, practiced, and assessed evidence; grade weighting applies only to described assessed work. Unspecified grade weight remains missing. One syllabus written by a paper author is a boundary case and should be included and excluded in any sensitivity report. No syllabus text or private annotations are released here.

## Interim observations

| Check | Documented observation | Interpretation |
|---|---|---|
| Map inventory | 102 phrases; O\*NET crosswalk of 52 abilities, 35 skills and 33 knowledge areas; 3,051 of 3,754 lexicon concepts mapped | Resource counts, not reviewed validity. |
| Posting application | 94% of parser-positive postings match a nondefault facet | Coverage under this parser, collection frame and phrase inventory. |
| Blinded line agreement | 210/240 (87.5%, κ 0.843) in development; 184/208 (88.5%, κ 0.840) in the fresh round | Same-provider agreement, not a human reference result. |
| Phrase comparison | 71–100% precision and 27–75% recall across facet/coder comparisons | Development-set values with small facet counts; they do not establish transfer. |
| Supervisory facet | Fresh-round κ 0.316; the two coders marked 7 versus 16 lines | The aggregate agreement masks a consequential label boundary. |
| Syllabi | Seven of 19 put all described graded weight in Pattern & Association under both blind coders | Document-specific assessed evidence, not student performance or an institution-wide estimate. |

![Schematic of the current agreement study and proposed independent validation](../figures/validation-workflow.png)

**Figure 1.** Current reliability comparison and proposed reference study. The lower workflow is not a completed experiment. Source: existing draft figure; no new data plotted.

## Discussion

The most defensible use is as a transparent way to locate candidate evidence, after which readers can disagree with the assignment. Common collaboration phrases and rare supervisory cues illustrate why a count alone is insufficient. Agreement among same-family models can reflect shared conventions, but is not a verified upper or lower bound on human agreement.

For an external evaluation, freeze the phrase rules and codebook before touching new employers and course families; independently establish human reference labels; compare with a simple keyword baseline at comparable coverage; and report disagreements and abstentions by facet. If continued round-2 coding is used to invent phrases, reserve a later sample for evaluating those phrases. Keep syllabus phase distinctions separate and report unmatched rubric weight. [ASSUMPTION: a later independent human reference phase is feasible; confirm review and access first.]

## Reproducibility and disclosures

The [full manuscript](../manuscript.md), [analysis check](../analysis-check.md), and [public map](../../facet-map/README.md) preserve implementation, codebook pin and documented interim values. Restricted observations were not independently re-counted for this reading copy. O\*NET release 30.2 source attribution remains U.S. Department of Labor, Employment and Training Administration; map assignments are project-specific. [NEEDS: confirm human-annotation review requirements, rights to publish course-level quantities, author roles and verified contextual literature before submission.]
