# reading work through seven facets: a coding protocol for job postings and syllabi

*Working manuscript. Public methods version. Findings from the open replication are withheld while independent coding is underway.*

## abstract

A job posting that asks someone to investigate a fault, check the proposed fix, and authorize a return to service names three demands. A skills list might index all three under maintenance. We propose a seven-facet rubric for distinguishing such demands in job postings and, with a separate evidence rubric, in course syllabi. The job protocol codes a line's mode, primary facet, optional secondary facet and confidence. The syllabus extension separates named objectives, practice and assessment. A frozen guide and common hand-in schema make independent coding possible. This manuscript presents the method and evaluation design, not a validated scale or a forecast of automation.

## 1. introduction

An engineer may follow an established test procedure, work out why a failure recurs, and take responsibility for a release decision. The role title does not tell us which of those acts the employer describes, nor whether the engineer actually performs them. The same problem arises in education: a syllabus promise to teach judgment is different evidence from an assignment that asks students to justify a decision against competing criteria.

The research question is whether independent readers applying a shared guide can reliably identify qualitatively different work demands expressed in these documents. A second, exploratory question is whether readers agree on the evidence status of a syllabus unit independently of which facet they assign. The intended output is a set of traceable annotations and uncertainty flags that a reader can inspect. The seven labels come from the [Irreducibly Human curriculum framework](https://github.com/nikbearbrown/Irreducibly-Human/blob/aa9f9ff65bf710519be6496486a04f3197a6d22e/README.md#the-taxonomy). The earlier framework orders them for curriculum discussion; this protocol treats them as non-ordinal. No annotation in this study establishes that a machine cannot perform an act.

## 2. relation to existing methods

The [O*NET Content Model](https://www.onetcenter.org/content.html) distinguishes Abilities from Skills, Knowledge, Work Styles, Work Activities, Work Context and occupation-specific Tasks. Crosswalking only the Abilities domain can show how that inventory lines up with this rubric. It cannot show that the larger O*NET system omits social, supervisory or institutional work. A useful comparison would apply explicit matching rules to Tasks and Activities rather than comparing an abilities inventory directly with the frequency of ad lines.

[SkillSpan](https://aclanthology.org/2022.naacl-main.366/) annotates hard and soft skill spans in English job postings. The [Irreducibly Human Work Lexicon](https://github.com/nikbearbrown/irreducibly-human-work-lexicon) gives named concepts stable records. Here the target is the described act and the evidentiary mode of the line, even when a named skill is absent. The same tool can support diagnosis, routine operation or final sign-off. These methods can complement one another without treating a skill mention as evidence of competence.

## 3. instrument

| facet | operational question |
|---|---|
| Pattern & Association (PA) | Does the act chiefly produce, classify or apply an established method? |
| Embodied & Sensorimotor (ES) | Does the act require physical interaction or perception in the setting? |
| Social & Personal (SP) | Does the act depend on relationships with particular people or on interpersonal trust? |
| Metacognitive & Supervisory (MS) | Does the act frame a problem, check output or decide when a procedure does not apply? |
| Causal & Counterfactual (CC) | Does the act investigate causes or what would happen under a change? |
| Collective & Distributed (CD) | Does the act depend on coordination across people, teams or institutions? |
| Existential & Wisdom (EW) | Does the act explicitly weigh consequential values, accountability or choice of ends? |

These are non-ordinal labels. The primary facet marks the capacity that carries the described act. A secondary facet records a distinct additional capacity if the line supplies evidence. For a synthetic illustration, diagnosing why a deployment failed is a causal action; separately confirming the repaired system meets release checks is supervisory. A vague adjective does not warrant the same evidentiary weight as an explicit required action. Load-bearing here means essential to the act as described, not proven essential to the job.

The frozen job guide distinguishes DO (an act), KNOW (knowledge, tools, credentials or prior experience), BE (a trait), SIT (setting or stakes) and OUT (outside the annotation target). OUT never gets a facet. A setting can be explicitly facet-free; NH marks a line with no clean facet under the guide rather than forcing a substantive assignment. The binding [coder guide](https://github.com/nikbearbrown/irreducibly-human-facets/blob/f48fee68639fec5d5f33adf8ca1c4e38ccad8d0e/CODER-GUIDE.md), [schema](https://github.com/nikbearbrown/irreducibly-human-facets/blob/f48fee68639fec5d5f33adf8ca1c4e38ccad8d0e/schema/reply.schema.json), [instructions](https://github.com/nikbearbrown/irreducibly-human-facets/blob/f48fee68639fec5d5f33adf8ca1c4e38ccad8d0e/INSTRUCTIONS.md), prompts and sample metadata are pinned to kit revision `f48fee6`. Blank secondary is an explicit absence; invalid or missing replies are incomplete, not an eighth facet. This paper does not replace the guide.

![Two sources and their different evidence limits.](figures/document-evidence.png)

**Figure 1.** Work is observed through different documents. Keep mode with the facet in ads and evidence status with the facet in syllabi.

## 4. methods

### 4.1 job-posting units and selection

The November 11, 2026 description snapshot is a convenience frame of employer job boards (including Greenhouse, Ashby and SmartRecruiters). Initial development used 12 postings spanning 12 job families and 240 retained lines. The first development pass used a Claude Opus model to help develop the rubric and code those same lines; it was neither blind nor a human reference. The next pass used a frozen rubric to separate instrument development from the fresh-posting evaluation. A line is a duty or requirements bullet, or a paragraph when bullets are absent. The parser first selects sections; reviewers then tag out-of-scope lines. This makes parser misses a separate error source from facet decisions.

The replication sample contains 208 retained lines from 12 different employers, one posting per predefined family. It excludes the development postings and employers but comes from the same snapshot, so it tests transfer to different employer documents, not transfer over time or across collection systems. The historical coding exercise fixed a small and manageable sample; no statistical power justification or probability sampling is claimed. Each coder receives the same frozen guide and same ordered units privately. People work independently; models use one fresh context per posting, with no tools, cross-coder output or prior labels. Model reporting should record the served model, not only the requested name, plus configuration and retries. The runner allows one retry with checker errors for an invalid submission. Record retries and completeness before computing paired agreement. The schema and hand-in checks verify shape, IDs, admissible values and applicable constraints, not correctness.

### 4.2 syllabus extension

In syllabi, a unit is an attributable objective, assignment expectation, rubric item, schedule activity or policy statement. Record the source and course identifier separately from the unit. Code whether the act is merely declared, practised, assessed or present only as context or policy. The extension distinguishes ASSESSED, PRACTISED, OBJECTIVE, NAMED, TRAIT, CONTEXT and OUT under its own versioned rubric. A first comparison should show assessed and practised evidence separately and report how much grading weight is documented and linkable. It is a separate exploratory extension; the public job codebook is not the syllabus instrument. A detailed rubric can restate the same task multiple times: hold a component's total weight fixed when allocating across linked acts, and report unresolved or undocumented weight as unknown. Report fractions of the entire course grade and, if normalizing by described weight, give that denominator next to the normalized shares. Practice without a specified grade gets its own unweighted record. These are proposed reporting rules for the next syllabus protocol; they do not retroactively change pilot codes. For example, a 30% project with two distinct, equally weighted acts contributes 15 percentage points to each; restating one act in the schedule does not add a third share. A separate 20% component with no documented act remains 20% unallocated. Use explicit subweights when given; otherwise report the equal-allocation assumption and test alternatives. A course-level comparison should be sensitive to weighting and to source verification. Unmatched courses and job advertisements cannot diagnose curriculum gaps.

### 4.3 access and outputs

The job instrument, instructions and validators are public. Employer text, private syllabi and replies that include cues or notes stay private. The syllabus extension and its private source set are not distributed in the job kit. Report parser coverage, label counts and document-level summaries only after checking redistribution terms and protecting the active blind round. Use synthetic examples in public fixtures. Where document access is restricted, an outside reader can inspect the analysis specification and run the software on synthetic inputs, but needs authorized source access to reproduce actual estimates. The public replication sample frame is described in the [kit](https://github.com/nikbearbrown/irreducibly-human-facets/blob/f48fee68639fec5d5f33adf8ca1c4e38ccad8d0e/README.md). Raw inputs and coding notes are limited to authorized coders and maintainers through the kit’s private workflow. Before collecting or releasing linked human annotations as research data, confirm applicable institutional requirements and what contributors consented to share; this draft makes no approval or exemption claim.

## 5. evaluation

### 5.1 frozen job protocol

![From frozen codebook and blind rating to reliability and independent reference checks.](figures/validation-workflow.png)

**Figure 2.** The top row is the current reliability design. The lower row is a proposed study using new documents for independent reference and test coding. Neither row claims validation.

The kit’s headline label is OUT if the mode is OUT, SIT− if the setting has no facet, and otherwise the primary label (one of seven facets or NH). Compute pairwise exact agreement on that label across all retained lines in complete hand-ins, with numerator and denominator. It does not require matching modes for lines with the same facet; report mode separately on all the same lines. In supplemental analyses, show primary-label agreement on rows where both assign a facet or NH, and separately on rows where both call the line DO. These denominators exclude disagreements about eligibility for the subset, so neither replaces the headline. A later summary should report both/left-only/right-only/neither eligibility counts alongside these subsets. The [synthetic worked check](analysis-check.md) specifies the main label and examples without touching the active sample. For each of the seven facets, compute binary presence from either primary or secondary on all retained lines, including OUT and facet-free settings as absent; report support and both-positive counts. Report [Cohen's kappa](https://doi.org/10.1177/001316446002000104) as chance-adjusted agreement for each pair; raw counts are necessary because a rare positive label can yield a high match rate from shared negatives. Report the number of missing or invalid units, don't substitute consensus for a missing response, and report degenerate coefficients as undefined.

### 5.2 syllabus extension and proposed external validation

For the syllabus extension, first report agreement on the evidence status across all retained units. Then report primary agreement conditional on both readers assigning a facet, and grade-link agreement conditional on both calling a unit assessed. These answer different questions and need their own denominators.

Future validation would separate trained human readers, non-Claude model families, document sources and high-stakes cases. The current round remains fixed; no new rules or reference adjudication enter its task. In the proposed next study, hold out whole employers or course families and check template similarity to reduce leakage between development and evaluation. Select at least two human reviewers with experience analysing work or course documents. Train on separate examples, preserve independent first labels, and adjudicate unresolved cases without access to test-system outputs. Record the rationale or leave the item unresolved rather than guessing. Give the same held-out units to the reference panel and each test system. Against the reference, report error, coverage and abstention for a clearly specified baseline and rubric-based coder. Use the keyword baseline only for binary facet detection unless it specifies a primary label rule. For rare positives include per-facet precision and recall with explicitly reported support. Separately audit whether independent readers identify the same document units; neither fixed-unit agreement nor reference accuracy estimates segmentation reliability. Interpret any intervals at the document or employer level rather than treating lines as independent; small samples warrant exact counts and sensitivity descriptions rather than population claims. Use held-out data to ask whether the method adds resolution above a name-only extraction, not to redesign the guide after seeing the answers.

## 6. limits and contribution

Ad writers omit tacit work and differ in what they put in bullets. [Cedefop's comparison of posting data and official sources](https://www.cedefop.europa.eu/files/6217_en.pdf) is a warning about source coverage; it does not validate this snapshot. A job-ad annotation says what is stated in this text. A syllabus annotation says what is documented in a course plan. Neither can establish relative work time, learner mastery, hiring demand or whether a person can be replaced. Agreement within a model family can reflect shared conventions and is not human reliability.

The contribution at this stage is the distinction between document unit, evidence mode and facet, together with an inspectable replication task. The next milestone is independent human and cross-provider coding under unchanged instructions, followed by analysis of where the labels fail to separate. Revision proposals belong in a later instrument version, where they can be tested on new material.

## selected references

- Cohen, J. (1960). [A coefficient of agreement for nominal scales](https://doi.org/10.1177/001316446002000104). *Educational and Psychological Measurement*, 20(1), 37–46.
- National Center for O*NET Development. [The O*NET Content Model](https://www.onetcenter.org/content.html).
- Zhang, M., Jensen, K., Sonniks, S., & Plank, B. (2022). [SkillSpan: Hard and soft skill extraction from English job postings](https://aclanthology.org/2022.naacl-main.366/). *NAACL*.
- Cedefop. (2022). [Assessing the representativeness of online job advertisements](https://www.cedefop.europa.eu/files/6217_en.pdf). Working Paper 17.
