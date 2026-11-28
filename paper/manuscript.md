# Reading Work Through Seven Facets: mapping job postings and work concepts to the Irreducibly Human facets

*Rough draft, 2026-11-27. It reports interim results. Every coder so far is a Claude model, and round 2 of the job-posting coding is still open to people and to models from other providers, so every number here may change. Bracketed notes mark what is still missing: `[NEEDS: …]` a fact, `[CITATION NEEDED: …]` a source, `[ASSUMPTION: …]` an inference to confirm, and `[AUTHOR DECISION: …]` a choice for the authors.*

> **Coding in round 2?** Hand in your codes before you read this draft. The [coding kit](https://github.com/nikbearbrown/irreducibly-human-facets) has the instructions.

## Abstract

Most accounts of how AI will change work describe jobs through occupational inventories of abilities, skills and tasks. We describe jobs through the seven facets of human capacity in the Irreducibly Human framework, which run from Pattern & Association, where machines are strongest, to Existential & Wisdom. We then build a **facet map**: a public mapping from the language of job postings, and from named work concepts, to those facets. With it, any posting can be placed on the facets it shows, even if only one line names one.

The map has three layers:

- **Phrases:** 102 phrase patterns for the six facets beyond Pattern & Association, which is the default.
- **O\*NET:** a crosswalk of O\*NET's 52 abilities, 35 skills and 33 knowledge areas.
- **The lexicon:** facet assignments for all 3,754 concepts in the Irreducibly Human Work Lexicon. The 703 that no rule settled were coded by two blind model coders, who agreed on 92% of them (κ 0.88).

Mapped onto the facets, 47 of O\*NET's 52 abilities fall in the first two, and four facets receive none. Applied to 50,658 postings from a November 2026 snapshot, the phrase map placed 94% of them on at least one facet beyond Pattern & Association. Collaboration language alone reached 80%.

We checked the phrases against 240 posting lines coded independently by three model coders. Precision ranged from 71% to 100% by facet and recall from 27% to 75%. The coders themselves agreed on 87.5% of line labels (κ 0.84). Two of them agreed on 88.5% of 208 lines from fresh employers (κ 0.84), but least of all on Metacognitive & Supervisory. Read from 19 graduate syllabi, the same facets show courses grading mostly Pattern & Association work.

Every coder so far is a Claude model. The map, its evidence and an open coding kit are public, so that people and other models can test and extend them.

## 1. Introduction

### 1.1 Describing work for an age of capable machines

Estimates of AI's effect on jobs rest on how jobs are described. The dominant US description, O\*NET, organises occupations into Abilities, Skills, Knowledge, Work Styles, Work Activities, Work Context and occupation-specific Tasks [@onet-content-model]. Research that scores occupations for exposure to AI typically works from these descriptors [CITATION NEEDED: two or three studies that score occupational AI exposure from O\*NET abilities or tasks; search terms "AI occupational exposure O\*NET abilities", "LLM exposure occupations tasks"]. A description can only show what it was built to record, and a score built on it inherits those limits.

The Irreducibly Human framework describes seven facets of human capacity, and how well machines handle each [@irreducibly-human]:

- **Pattern & Association.** The framework calls AI superhuman here.
- **Embodied & Sensorimotor:** physical skill, tool use, presence.
- **The other five:**
  - Social & Personal;
  - Metacognitive & Supervisory: checking output, framing problems, knowing when a rule does not apply;
  - Causal & Counterfactual;
  - Collective & Distributed;
  - Existential & Wisdom: owning consequential decisions and weighing values.

The framework's argument is that much of what remains distinctively human in work sits in those five. Here the facets are non-ordinal labels for kinds of acts, not a ranking or a claim about machine limits.

### 1.2 The gap

The author's crosswalk of O\*NET's 52 abilities onto the facets places them as follows (section 3.2):

- **Pattern & Association and Embodied & Sensorimotor:** 47 abilities.
- **Metacognitive & Supervisory:** one clean ability, Problem Sensitivity, plus two contested ones.
- **No clean home:** two abilities.
- **The other four facets:** none.

That shows how the abilities domain was built. It does not show that O\*NET as a whole omits social, supervisory or institutional work. Several O\*NET skills and work activities are reasonable proxies for those facets, though they measure performance rather than the capacity [@onet-content-model].

Job postings offer a more direct view. Employers describe a job line by line, in their own words, and many lines name the acts at issue:

- checking what a model produced before anyone relies on it;
- finding why a failure recurs;
- deciding when a case needs an exception;
- being accountable for a result.

Annotation schemes for job postings extract named skills, not the kind of act a line describes [@skillspan]. A map from posting language to facets would let any posting, and any count of postings, be read in facet terms. It would also show, line by line, why each posting landed where it did.

### 1.3 This paper

We contribute four things:

1. **The seven facets as operational labels** for kinds of acts, with a coding guide that separates the facet from the kind of statement a line makes (section 2).
2. **A facet map** from posting phrases, O\*NET descriptors and lexicon concepts to facets. Any posting can be placed on facets from a single matching line, and every placement names its reason (section 3).
3. **Evidence for the map.** Blind coding of posting lines establishes the labels the map should reproduce. The map's phrases are then checked against those coders (sections 4 and 5).
4. **A first reading of 50,658 postings** through the map, and of 19 syllabi through the same facets (section 5).

This is a methods paper with descriptive results. Its questions:

- **RQ1.** Can posting language be mapped to the facets transparently, and how much of a posting snapshot does the map place beyond Pattern & Association?
- **RQ2.** Do independent coders agree on the facet labels the map rests on, both on development lines and on lines from fresh employers?
- **RQ3.** How closely do the map's phrases agree with those coders?
- **RQ4 (extension).** Can the same facets be read from course syllabi, separating what a course states, practises and grades?

## 2. The seven facets

| Code | Facet | A line belongs here when the act it describes rests on… |
|---|---|---|
| PA | Pattern & Association | producing, classifying, summarising, translating or building to a known method; knowing tools, rules and domains |
| ES | Embodied & Sensorimotor | using the body or senses on the physical world, or being present where the work needs it |
| SP | Social & Personal | a relationship with particular people, where trust or history carries the work |
| MS | Metacognitive & Supervisory | checking whether output is right, noticing that something is wrong, knowing when a rule does not apply, framing the problem |
| CC | Causal & Counterfactual | finding why something happens, or estimating what would happen under a change |
| CD | Collective & Distributed | working within and through teams and institutions: alignment, coalitions, governance, norms |
| EW | Existential & Wisdom | owning a consequential decision and its outcome, weighing values, deciding what is worth doing |
| NH | No clean home | a limit on capacity (juggling, sustained attention, workload) rather than a capacity |

**Primary and secondary facets.** A line's primary facet is the capacity most directly needed for the act as described; this is not a claim that the capacity is essential to the job. A secondary facet is optional, for a distinct second act.

**Mode.** The kind of statement is recorded separately:

| Mode | Use when | Strength as evidence |
|---|---|---|
| DO | the line names work the job does | strong |
| KNOW | knowledge, tools, credentials, experience | medium |
| BE | a trait with no act named | weak |
| SIT | the setting or stakes | context only |
| OUT | pay, benefits, legal notices, policy | excluded; no facet |

So a facet carried only by an adjective ("strategic thinker") is not counted as the same evidence as an act ("decide scope, sequencing and trade-offs").

**Decision rules.** Ten rules in the coder guide settle the commonest boundary cases [@kit-guide]:

1. Code the act, not the adjective.
2. Code Pattern & Association first only when nothing else carries the line.
3. Customer contact is not automatically Social & Personal.
4. Teamwork verbs are Collective & Distributed at medium confidence.
5. "Ownership" language is Existential & Wisdom at low confidence unless an outcome and its stakes are named.
6. A professional licence is an accountability marker (KNOW + Existential & Wisdom).
7. Presence is Embodied & Sensorimotor only when the work needs it.
8. Strategy and objectives are Existential & Wisdom.
9. Data analysis is Pattern & Association unless a cause, experiment or counterfactual is named.
10. Confidence is the coder's own.

**Guide versions.** The guide was frozen after the development round and is pinned at kit revision `f48fee6`. Three further rules, suggested by the coders' disagreements (section 5.5), are proposed for the next version and not applied:

- MS needs a named check.
- Settings carry no facet from stakes alone.
- Hands-on tool experience is ES first.

![Two sources and their different evidence limits.](figures/document-evidence.png)

**Figure 1.** Work is observed through different documents. Keep mode with the facet in ads and evidence status with the facet in syllabi.

## 3. The facet map

The map is public in the paper repository's [`facet-map/`](../facet-map/README.md) folder, version 0.2.0. Every assignment in it carries its basis: a phrase, a crosswalk row or a rule.

### 3.1 Phrases from postings

A **phrase** is a case-insensitive regular expression with a plain-language gloss, a facet, a source, a status and its evidence. Version 0.2.0 has 102 phrases:

- **99 from the pilot's cue screen,** written from the facet definitions during the development round. Four of these detect human checking of machine output.
- **3 added later** from plain-language examples ("investigate why …", "before it ships").

Pattern & Association has no phrases. It is the default.

**How a posting is mapped:**

1. A duty or requirement line takes the facet of every phrase it matches.
2. A job line that matches no phrase is Pattern & Association, following rule 2.
3. A posting's facets are the facets on its lines. One matching line is enough to place a posting on a facet.

Pay, benefits and legal lines should be removed first; the section parser does most of this (section 4.4).

Table 1 shows the mapping of an invented posting. Each placement names its phrase.

**Table 1.** An invented posting, mapped by `facet-map/map_facets.py`.

| Line | Facets | Phrases that placed it |
|---|---|---|
| Investigate why the failure recurs on the test line and lead the root cause analysis. | CC | root cause; investigate why; why the failure recurs |
| Review the output before it ships and sign off on each release. | MS, EW | review the output; before it ships; sign off |
| Be accountable for the result and make the tough calls on scope. | EW | accountab(le) |
| Mentor two junior technicians and build trusted relationships with customers. | SP | mentor; relationships with customers |
| Partner closely with manufacturing and quality teams across sites. | CD | partner closely with |
| Write and maintain test scripts in Python. | PA (default) | none |
| Lift up to 25 lbs and use hand tools on the line. | ES | lift up to N; hand tools |

The table also shows a limit. "Make the tough calls" was missed, because its pattern allows only one optional word before "calls"; the line was placed through "accountable" instead.

**Status.** Each phrase is checked against the 240 development lines and the three coders' labels (section 4.3):

- **Supported:** it matched at least two lines, and on at least two thirds of them all three coders gave the line the phrase's facet.
- **Contested:** it matched at least two lines but fell short of that.
- **Untested:** it matched fewer than two lines.

The phrases were written with those lines in view, so this evidence is in-sample and an upper bound.

### 3.2 Concepts from O\*NET and the lexicon

The second and third layers map named work concepts.

**O\*NET abilities (52).** These follow the author's crosswalk, a first-pass draft meant to be contested [NEEDS: date the crosswalk and say how it was made]:

- **Pattern & Association (14):** the verbal, reasoning, quantitative, memory and perceptual abilities.
- **Embodied & Sensorimotor (33):** all psychomotor, physical and sensory abilities, plus the two spatial ones.
- **Metacognitive & Supervisory (1):** Problem Sensitivity, "the one clean proxy for plausibility auditing".
- **Contested between Pattern & Association and Metacognitive & Supervisory (2):** Originality and Category Flexibility.
- **No clean home (2):** Selective Attention and Time Sharing, which describe human limits.

**O\*NET skills (35).** The same crosswalk names 11 skills as the best proxies for three facets:

- **Social & Personal:** Social Perceptiveness, Coordination, Persuasion, Negotiation, Instructing and Service Orientation.
- **Metacognitive & Supervisory:** Monitoring, Critical Thinking, Complex Problem Solving, and Judgment and Decision Making.
- **Causal & Counterfactual:** Systems Analysis.

The other 24 are proposed here and marked as proposals [AUTHOR DECISION: accept or revise]. For example:

- Troubleshooting is Causal & Counterfactual.
- Quality Control Analysis, Operations Monitoring and Systems Evaluation are Metacognitive & Supervisory.
- Installation, Operation and Control, Equipment Maintenance and Repairing are Embodied & Sensorimotor.
- Time Management has no clean home.

**O\*NET knowledge areas (33).** All are Pattern & Association, by the guide's rule that knowing a domain is Pattern & Association.

**The Irreducibly Human Work Lexicon (3,754 concepts)** [@ihwl]:

- **Concepts linked to an O\*NET element** take the crosswalk.
- **Knowledge areas, tools, platforms, libraries, languages, frameworks, standards and methods** are Pattern & Association, by the guide's rules.
- **Credentials:**
  - professional licences (nursing, pharmacy, engineering, real estate, insurance) are Existential & Wisdom, under rule 6;
  - licences to drive or operate a vessel are Embodied & Sensorimotor;
  - vendor and course certifications are Pattern & Association.
- **Coded blind:** the 688 free-text skills and 15 non-O\*NET abilities that no rule settles were coded by two model coders (section 4.5). Where they agree, the concept takes that facet. Where they disagree, it is kept as contested, with both candidates.

### 3.3 How the map grows

Phrases and concept assignments change only through the map's build script, which attaches fresh evidence each time; a contributor proposes a pattern or an assignment with invented examples. Round 2's codes will add evidence once that round closes. A phrase whose evidence turns against it is retired, not deleted, so that earlier profiles can be reproduced [ASSUMPTION: retirement policy; confirm].

## 4. Methods

### 4.1 Posting source and samples

**Frame.** A snapshot of employer job boards taken on 2026-11-11 (Greenhouse, Ashby and SmartRecruiters listings), with 53,331 live postings carrying description text, mostly from technology companies. This is a convenience frame, not a sample of the labour market. Clinical families in it are dominated by two employers' templates.

**Unit.** A line in a duty or requirements section: one bullet, or one paragraph when there are no bullets. A section parser keeps lines between a duty heading and a stop heading such as benefits or compensation. It found duty lines in 50,658 postings (1,158,513 lines), and none in 2,673. Perks and legal lines that pass the parser are coded OUT, which keeps parser errors separate from facet errors.

**Development round (round 1).** One posting per job family across 12 predefined families, each with 10 to 28 duty lines, drawn with a fixed seed: 240 lines, 186 of them about the job [NEEDS: the family list and the round-1 seed in the supplement].

**Fresh round (round 2).** The same 12 families and line filter, with seed 20261122. It excluded every round-1 posting and all 10 round-1 employers, and took no employer twice: 12 postings, 208 lines, 12 employers, and no line identical to a round-1 line.

Round 2 tests transfer to other employers' documents from the same frame and period, not across time or collection systems. Two family assignments shifted: the nursing family was broadened, and the technician drawn maintains manufacturing software, so physical work is nearly absent from round 2. No power target was set. Both rounds were kept small enough for a person to code by hand, about two hours for round 2 [ASSUMPTION: this was the reason for the size].

### 4.2 Coders

**Development round.**

- **First coder:** Claude Opus 5.5. It wrote the guide while coding, so its codes are not blind.
- **Two blind coders**, given only the guide and each posting (title, company, section headings, numbered lines):
  - Claude Sonnet 5.5.
  - A run requested as Claude Fable 5.2. The provider's response metadata shows it was served by Claude Opus 5.5, so it is reported as a blind Opus run.

**Fresh round.** Sonnet 5.5 and Opus 5.5 coded the 208 lines through the released kit, each in an isolated copy.

**How every model call was made.**

- One headless Claude Code call per posting, on a subscription plan, so every posting had a fresh context.
- No tools, settings, MCP servers or memory, run from an empty working folder, with structured JSON output validated against the kit's schema.
- The kit allows one retry, sent back with the checker's errors. All 48 calls across both rounds passed on the first attempt, so no retry was used.
- Each call recorded the requested and the served model.
- Decoding settings are the provider defaults and cannot be pinned [ASSUMPTION: default temperature; no seed control in the CLI].

The fresh-round codes are **interim**. Round 2 is open to further coders under unchanged instructions.

### 4.3 Agreement and phrase evaluation

**Coder agreement** follows the analysis contract in this paper's earlier methods version and the kit's comparison script. The round-1 and interim round-2 figures were recounted from the line-level tables after they were first computed.

- **Line label (headline).** OUT if the mode is OUT, "SIT–" if a setting has no facet, otherwise the primary facet or NH. Exact pairwise agreement over all retained lines, with Cohen's κ [@cohen-1960].
- **Primary facet on jointly faceted lines**, and **on jointly DO lines.** Both are conditional: they leave out disagreements about whether a line qualifies, so they never replace the headline [NEEDS: eligibility transition counts for each subset].
- **Facet presence.** For each facet, whether it is coded as primary or secondary, over all lines, with κ and each coder's count. Unbalanced categories make κ and raw agreement diverge [@feinstein-cicchetti-1990], so counts are reported beside every coefficient.
- **Many coders.** When round 2 closes: Fleiss' κ across all complete hand-ins [CITATION NEEDED: Fleiss (1971)], plus the pairwise table.

Lines share a posting, so intervals, where given, will be computed at the posting level [ASSUMPTION: bootstrap over postings].

**Phrase evaluation.** For each facet:

- **Precision:** the share of round-1 lines matched by any of that facet's phrases to which a coder gave the facet, as primary or secondary.
- **Recall:** the share of lines a coder gave the facet that a phrase matched.

Both are computed separately against each of the three coders. Per-phrase status is described in section 3.1.

![From frozen codebook and blind rating to reliability and independent reference checks.](figures/validation-workflow.png)

**Figure 2.** The top row is the current reliability design. The lower row is a proposed study using new documents for independent reference and test coding. Neither row claims validation.

### 4.4 Mapping the snapshot

The map was applied to every duty line the parser found in the 50,658 postings, recording for each posting the set of facets beyond Pattern & Association that its lines carry. Twelve random postings matched by the machine-output phrases, as first written, were read by hand. [NEEDS: date and method of that check in the supplement.]

### 4.5 Coding the lexicon concepts

The 703 concepts that no crosswalk or rule placed (688 skills and 15 abilities, lexicon commit `5a2b44df`) were coded from a concept guide frozen before coding began [@concept-guide]. The guide keeps the coder guide's facet definitions and adds "-" for a trait that names no act. Its 12 rules carry invented examples only, none of them a lexicon concept.

**Input.** Each concept came with its name, kind and the lexicon's short definition.

**Batches.** The concepts were shuffled (seed 20261128) into 29 batches of 25. Claude Sonnet 5.5 and Claude Opus 5.5 each coded every batch in a fresh headless call, set up as in section 4.2. Neither saw the other's codes. One reply omitted five concepts and was retried once, with the errors attached.

**Agreement.** Percent agreement and Cohen's κ on the primary facet, and κ per facet for presence as primary or secondary.

### 4.6 Syllabus extension

The same facets were applied to Fall 2026 syllabi for graduate courses in one university's engineering and information programmes [ASSUMPTION: describe the college and programme as the authors prefer], read from a private institutional collection. A separate guide adds codes for each unit:

- an **evidence status**: ASSESSED, PRACTISED, OBJECTIVE, NAMED, TRAIT, CONTEXT or OUT;
- skill or knowledge;
- new or assumed;
- the AI's role.

Units can also be linked to the grading line that carries their weight. Units were cut by hand with page numbers, and a script checked every fragment against the PDF text.

| Round | Syllabi | Units | Guide version |
|---|---|---|---|
| Pilot | 3 | 165 | 1 (recoded later under 2) |
| Round 2 | 8 | 260 | 2 |
| Round 3 | 8 | 505 | 3 |

**Guide versions.**

| Version | Change |
|---|---|
| 2 | Weighting by grade share; peer feedback is MS only when the unit names what is checked |
| 3 | Rules for which units carry a grading line's weight |
| 4 | Adopted after round 3; not yet used |

**Coders.** The first coder (Claude Opus 5.5) wrote each version. Blind Sonnet 5.5 and blind Opus 5.5 coded every round from the guide alone.

**Profiles.** A course's graded profile is the facet distribution of its ASSESSED units, weighted by grade share from version 2 on, over the part of the grade tied to a described act.

**Caveats.** One syllabus was written by an author of this paper in the framework's vocabulary, and one passage was removed from it before coding [NEEDS: say what was removed and why]. [NEEDS: syllabus guide pinned at a public revision, or a statement that it remains private.]

### 4.7 Data handling and ethics

- **Posting text** belongs to the employers and is not redistributed. The map publishes patterns, glosses and counts only. Hand-ins quote cue words and stay private.
- **Syllabi** come from a private institutional collection, so courses are described, not named [NEEDS: permission to report course-level results].
- **Human coders:** none has taken part yet [NEEDS: institutional review determination before collecting and reporting human coders' annotations; consent wording for acknowledgment].

## 5. Results

### 5.1 The map

**Table 2.** Phrases by facet and status, with the postings each facet reaches in the snapshot.

| Facet | Phrases | Supported | Contested | Untested | Postings placed on the facet (of 50,658) |
|---|---|---|---|---|---|
| Embodied & Sensorimotor | 16 | 2 | 1 | 13 | 4,762 (9%) |
| Social & Personal | 15 | 3 | 2 | 10 | 16,337 (32%) |
| Metacognitive & Supervisory | 21 | 1 | 0 | 20 | 17,821 (35%) |
| Causal & Counterfactual | 19 | 1 | 1 | 17 | 16,558 (33%) |
| Collective & Distributed | 13 | 2 | 2 | 9 | 40,666 (80%) |
| Existential & Wisdom | 18 | 4 | 1 | 13 | 20,617 (41%) |
| **All** | **102** | **13** | **7** | **82** | |

**The concept layer.** It places all 3,754 lexicon concepts: 3,685 with a facet, 12 that both coders judged to name no act, and 57 contested.

- **Pattern & Association:** 3,301. Every knowledge area, tool, platform, library, language, standard and method, 817 of the 859 credentials, and about half the skills (364 of 723).
- **Embodied & Sensorimotor:** 184. These are 145 hands-on skills, the 33 physical, psychomotor and sensory abilities, and 6 vehicle and vessel licences.
- **Existential & Wisdom:** 54 (36 professional licences and 18 skills).
- **Metacognitive & Supervisory:** 49 (47 skills and 2 abilities).
- **Social & Personal:** 44 skills.
- **Collective & Distributed:** 32 skills.
- **Causal & Counterfactual:** 18 (17 skills, and the ability "Causal reasoning").
- **No clean home:** 3 (Time Management, Selective Attention, Time Sharing).
- **No facet:** 12, mostly trait-like abilities such as Resilience and Self-starter.
- **Contested:** 57 (53 skills and 4 abilities).

Of the 723 skills, 158 (22%) rest on one of the five facets beyond Pattern & Association and Embodied & Sensorimotor. Examples include youth mentoring and health coaching (SP), threat hunting and examining legal documents (MS), and strategic prioritisation (EW).

**Agreement on the coded concepts** (703 concepts, Sonnet 5.5 against Opus 5.5):

| Measure | Agreement | κ |
|---|---|---|
| Primary facet (nine values, including "-") | 648/703 (92.2%) | 0.88 |
| A facet beyond Pattern & Association, or not | 665/703 (94.6%) | 0.89 |
| Metacognitive & Supervisory present (Sonnet 50 concepts, Opus 86) | | 0.69 |
| Existential & Wisdom present (20, 28) | | 0.78 |
| Each other facet present | | 0.87–0.94 |

When either coder rated a code H, they agreed every time: 294 of 294 for Sonnet and 339 of 339 for Opus. Agreement on L codes was 67–72%. The commonest disagreement, 15 of the 55, was Metacognitive & Supervisory against Pattern & Association, on concepts such as algorithm analysis and compliance work.

### 5.2 Placing postings on facets (RQ1)

Of the 1,158,513 duty lines, 238,283 (21%) matched at least one phrase. **94% of postings were placed on at least one facet beyond Pattern & Association:**

| Facets beyond PA | Postings | Share |
|---|---|---|
| 0 (Pattern & Association only) | 2,978 | 5.9% |
| 1 | 10,806 | 21.3% |
| 2 | 15,273 | 30.1% |
| 3 | 13,105 | 25.9% |
| 4 | 6,519 | 12.9% |
| 5 | 1,844 | 3.6% |
| 6 | 133 | 0.3% |

Families separate as follows (titles matched by keyword):

| Family | Postings | ES | SP | MS | CC | CD | EW | Checks machine output | Nothing beyond PA |
|---|---|---|---|---|---|---|---|---|---|
| All postings | 50,658 | 9% | 32% | 35% | 33% | 80% | 41% | 1.1% | 6% |
| Software engineer | 5,368 | 2% | 37% | 47% | 46% | 81% | 38% | 1.7% | 6% |
| Technician | 1,219 | 75% | 8% | 26% | 53% | 41% | 10% | 0.0% | 3% |
| Quality / QA | 257 | 16% | 23% | 82% | 69% | 80% | 30% | 0.8% | 5% |
| Product manager | 1,367 | 2% | 26% | 33% | 30% | 94% | 76% | 2.8% | 1% |
| Data scientist | 320 | 1% | 29% | 44% | 66% | 92% | 44% | 4.1% | 3% |
| Nurse / NP | 137 | 4% | 98% | 1% | 84% | 7% | 93% | 0.0% | 0% |
| Therapist / clinician | 300 | 36% | 60% | 12% | 10% | 20% | 25% | 0.0% | 33% |

The families separate as follows:

- **Technicians:** Embodied & Sensorimotor, and Causal & Counterfactual (troubleshooting).
- **Quality roles:** Metacognitive & Supervisory.
- **Product managers:** Existential & Wisdom (strategy, trade-offs).
- **Clinical roles:** Social & Personal.

A third of therapist and clinician postings show nothing beyond Pattern & Association, against 0–7% in every other family: their listings describe the work least. Only 1.1% of all postings mention human checking of machine output.

**Hand check of the machine-output phrases.** Of the 12 random hits, as first written:

- 4 asked the worker to check model output;
- 6 concerned designing or understanding human-in-the-loop controls;
- 2 said the opposite ("no human in the loop"). The pattern was then narrowed to exclude that phrase.

### 5.3 Phrases against coders (RQ3)

**Table 3.** The map's phrases against each round-1 coder, by facet (240 lines; in-sample).

| Facet | Lines matched | Precision: first / Sonnet / blind Opus | Recall: first / Sonnet / blind Opus |
|---|---|---|---|
| Embodied & Sensorimotor | 10 | 90% / 90% / 90% | 53% / 75% / 56% |
| Social & Personal | 12 | 83% / 75% / 75% | 31% / 41% / 41% |
| Metacognitive & Supervisory | 8 | 100% / 75% / 100% | 27% / 50% / 31% |
| Causal & Counterfactual | 8 | 75% / 75% / 75% | 46% / 46% / 43% |
| Collective & Distributed | 31 | 71% / 71% / 74% | 58% / 71% / 59% |
| Existential & Wisdom | 17 | 94% / 82% / 94% | 43% / 41% / 44% |

**Per phrase.** 13 are supported and 7 contested. Among the contested ones:

- "stakeholders" and "collaborate" (Collective & Distributed): common, and often boilerplate;
- "diagnose" (Causal & Counterfactual);
- "integrity" (Existential & Wisdom): a trait more often than an act.

The other 82 matched fewer than two coded lines, so they are untested.

### 5.4 What posting lines contain

**Mode.** Of the 186 job-related lines in round 1, 82 name an act (DO), 72 name knowledge (KNOW), 21 a trait (BE) and 11 a setting (SIT).

**Table 4.** Facets in the O\*NET abilities crosswalk and in the coded round-1 lines (first coder). The units differ: read across rows, not down columns as one scale.

| Facet | O\*NET abilities (of 52) | Round-1 lines, primary [with secondary] (of 186) |
|---|---|---|
| Pattern & Association | 14 | 76 [92] |
| Embodied & Sensorimotor | 33 | 14 [17] |
| Social & Personal | 0 | 15 [32] |
| Metacognitive & Supervisory | 1 (+2 contested) | 17 [30] |
| Causal & Counterfactual | 0 | 9 [13] |
| Collective & Distributed | 0 | 22 [38] |
| Existential & Wisdom | 0 | 28 [37] |
| No clean home | 2 | 2 |

**Facets beyond the first two.** Every one occurred, on 13 to 38 lines each when secondary codes are counted. Each round-1 posting showed at least two of them under all three coders.

**Existential & Wisdom** had the most low-confidence codes (10 of its 28 primaries). It arrived three ways:

- accountability for named results;
- licences;
- "ownership" or "integrity" language.

**Licensed postings.** The licensed clinical and legal postings had the thinnest descriptions. One therapy posting had a single line describing the work.

**Examples of acts the lines name** (paraphrased):

- deciding when a case needs an exception to the standard procedure, and checking AI-generated work before it goes to customers or into the accounts (accounting, MS);
- reproducing a customer's problem in a test environment (support, CC);
- estimating what would have happened under a different policy (data science, CC);
- defining when an AI system should defer to human care (product design in health, EW with MS);
- noticing off-nominal conditions on a production floor (technician, MS).

### 5.5 Coder agreement (RQ2)

**Table 5.** The three round-1 coders, 240 lines. The first coder wrote the guide.

| Measure | First vs Sonnet | First vs blind Opus | Sonnet vs blind Opus |
|---|---|---|---|
| Mode | 97% (κ 0.96) | 96% (κ 0.94) | 95% (κ 0.94) |
| Primary facet, job-related lines | 84% (κ 0.78) | 86% (κ 0.82) | 87% (κ 0.83) |
| Facet beyond PA and ES, or not | 91% (κ 0.82) | 93% (κ 0.87) | 92% (κ 0.84) |

[NEEDS: numerators and denominators for the first-coder columns.]

**Confidence.** The first coder's confidence tracked agreement. On its H, M and L lines, the blind coders matched its primary facet 96–99%, 78–86% and 52–65% of the time.

**Facet presence.** κ ran from 0.56 to 0.96 across facets and pairs, with one exception: Metacognitive & Supervisory between the first coder and Sonnet, at κ 0.37. The first coder put that facet on 30 lines, Sonnet on 12 and blind Opus on 26.

**Table 6.** Blind Sonnet 5.5 against blind Opus 5.5, development and fresh rounds.

| Measure | Round 1 (240 lines) | Round 2 (208 lines, 12 new employers) |
|---|---|---|
| Line label, all retained lines | 210/240 (87.5%), κ 0.843 | 184/208 (88.5%), κ 0.840 |
| Primary facet, jointly faceted lines | 157/180 (87.2%), κ 0.827 | 142/160 (88.8%), κ 0.815 |
| Primary facet, jointly DO lines | 72/84 (85.7%), κ 0.829 | 51/65 (78.5%), κ 0.718 |
| MS presence (primary or secondary), all lines | κ 0.605 | κ 0.316 (Sonnet 7 lines, Opus 16) |
| Share of job-related lines with a primary facet beyond PA and ES | 44% and 47% | 36% and 38% |

Embodied & Sensorimotor appeared on 0 and 3 round-2 lines, so round 2 cannot test it.

**Where coders split:**

- **Metacognitive & Supervisory.** The guide's author used it broadly; Sonnet kept it for lines that name a check.
- **Settings.** Blind coders rarely gave settings a facet: six of their eight codes on four high-stakes setting lines were no facet or PA.
- **Hands-on tool experience.** It split between ES and PA.
- **Licensed clinical acts.** One medication-management line got three different primary facets: EW, PA and SP.
- **No clean home.** Blind coders used it more (4 and 6 lines against 2).

### 5.6 Syllabi (RQ4)

**Table 7.** Agreement of the blind syllabus coders (Sonnet 5.5 against Opus 5.5).

| Measure | Pilot, v1 (165 units) | Pilot recoded, v2 | Round 2, v2 (260 units) | Round 3, v3 (505 units) |
|---|---|---|---|---|
| Evidence status | 156/165, κ 0.93 | 159/165, κ 0.95 | 236/260, κ 0.87 | 93% of 505, κ 0.91 |
| Primary facet, jointly faceted | 80/83, κ 0.90 | 72/74, κ 0.92 | 89/95, κ 0.79 | 93% of 192, κ 0.86 |
| Grade line, jointly ASSESSED | not collected | 28/43 | 35/36 | 77/77 |
| Grading lines carried by the same units | – | 6/11 (55%) | 31/40 (78%) | 32/35 (91%) |

[NEEDS: round-3 numerators; confirm the 6/11 and 31/40 counts.]

**Graded profiles** (blind coders, by grade share, 19 syllabi) [NEEDS: the 19-syllabus table as a supplement]:

- **Pattern & Association.** Seven syllabi put 100% of their described graded weight there under both coders. Of the other twelve, seven put at least 74% there.
- **Absent facets.** No blind coder's graded profile reached Social & Personal or Embodied & Sensorimotor in any syllabus. Collective & Distributed appeared once, at 1–2%.
- **The two highest syllabi:**
  - one written by an author of this paper in the framework's vocabulary: 55–62% of its graded weight beyond PA, mostly Metacognitive & Supervisory;
  - an introductory agentic-AI course, whose graded work includes reading agent traces, building an evaluation harness and writing an oversight audit: 25–43%.
- **Practised but not graded.** In two courses, labs practise supervisory work (plan review, inspecting diffs, verifying against sources) that the graded work does not ask for:
  - an AI-application building course practises 47–53% beyond PA and grades 9–14%;
  - a prompt-engineering course practises 56–77% and grades 11–21% (it gives no grade weights, so this is low evidence).
- **Undescribed grades.** One syllabus names no graded act. In another, half the grade goes to assignments it never describes.

## 6. Discussion

[ASSUMPTION: drafted on provisional results; revise when round 2 closes.]

### 6.1 Any posting can be placed, and every placement can be audited

The facet map does what an occupational inventory does not: it reads the facets from the employer's own words. A posting with a single line about mentoring is placed on Social & Personal, and the reader can see which line and which phrase put it there. At snapshot scale the map places 94% of postings on at least one facet beyond Pattern & Association, and the families separate in directions that make sense (section 5.2).

Because every placement is traceable, a disputed one can be argued about and fixed. A phrase can be narrowed, retired or given a contrary example, as the "no human in the loop" case was. A count from a statistical classifier offers no such handle.

### 6.2 Where the map is weak

**Recall.** On the coded lines, the phrases catch between a quarter and three quarters of the lines coders gave each facet (Table 3). Many acts are phrased in words no pattern anticipated. A posting the map shows as Pattern & Association only may still show other facets to a reader, so the map's counts are floors.

**Breadth without depth.** Collective & Distributed reaches 80% of postings because nearly every posting says "collaborate" or "stakeholders". That is teamwork boilerplate, the same thing O\*NET measures, not collective knowledge production. Two of its most common phrases are contested.

**The supervisory facet.** It is tested least and agreed on least:

- 20 of its 21 phrases are untested;
- coder agreement on it fell from κ 0.61 to κ 0.32 on fresh postings;
- one coder reserved it for lines that name a check, and the other did not.

The framework treats this facet as central, so it is the first place the map needs both more evidence and a sharper definition. Proposed rule 11, MS only with a named check, would align the coders and the phrases.

**Mode.** Fewer than half the job-related lines name an act. A phrase map that ignores mode treats "integrity" (a trait) like "audit the books" (an act). The map records mode hints for credentials and traits, but a profile weighted by mode is future work.

**Thin postings.** Licensed clinical and legal postings say least about the work. For them, phrase matching finds the licence and little else.

### 6.3 What the concept layer shows

O\*NET's abilities fall almost entirely in Pattern & Association and Embodied & Sensorimotor. Its skills carry the proxies for three of the other facets. The lexicon's rule-mapped concepts (knowledge, tools, standards, most credentials) are Pattern & Association almost by definition.

So a description of jobs built from named concepts will show mostly the first two facets. That is not because jobs lack the others: the other facets are mostly carried by verbs and outcomes, not by nouns. This is the main reason to read postings line by line.

Coding the lexicon's free-text skills shows how far named concepts can reach. 22% of skills rest on one of the five facets beyond the first two, mostly care and coaching (SP), checking (MS) and coordination (CD).

The supervisory facet is again where the coders split most (κ 0.69). The same happened with posting lines and syllabus units. That suggests the problem is the definition, not one coder.

### 6.4 Syllabi

Read with grade weights, the syllabi we coded grade mostly Pattern & Association work and almost no social, embodied or collective work. Where courses ask students to supervise AI, they often do it in ungraded labs.

This is not a matched comparison with postings, and a syllabus is a plan, not evidence of learning. It shows that the same facets can tell a course that practises supervision from one that grades it.

### 6.5 Limitations

- **Every coder is a Claude model.** Agreement between models of one family can reflect shared conventions, so it is an upper bound, not human reliability.
- **The first coder wrote both guides,** and the phrases were written with the development lines in view. The phrase evidence is in-sample.
- **The frame is narrow.** One snapshot, mostly from technology-company job boards; small purposive samples; almost no physical work in round 2.
- **Regular expressions read no context.** They do not handle negation, and they match boilerplate.
- **The concept rules are coarse,** and 24 skill assignments are proposals.
- **Syllabi come from one institution,** and one syllabus was written by an author.
- **The labels are interpretations.** Nothing here measures time spent, hiring demand or learning, or whether a machine can perform an act.

### 6.6 Next

1. **Close round 2** with people and models from other providers, under unchanged instructions. Add its codes as phrase evidence.
2. **Grow the phrases from coders' cue words.** Each coded line records the words that decided it. Draft patterns from them, and test each on lines it was not drawn from.
3. **Have people code the 57 contested lexicon concepts,** and a random sample of agreed ones, to test the two model coders.
4. **Test proposed rules 11–13 on new postings** against a held-out human reference panel, with the phrase map as the keyword baseline.
5. **Compare listing-based facet profiles with O\*NET Tasks and Work Activities** per occupation, on a broad posting set already matched to O\*NET occupations [NEEDS: describe the 1.15M-posting US set and its access terms].

## 7. Conclusion

Job postings can be read for seven kinds of work, including kinds an abilities inventory does not record. A public facet map turns posting language and named work concepts into facets, so that any posting can be placed on the facets it shows, with a reason for each placement. Its phrases are precise but miss much, and the supervisory facet is the weakest point both for the map and for the coders it rests on. Whether people agree with the models, and with each other, is the open question; the coding kit to answer it is public.

## Data, code and materials

- **Facet map:** https://github.com/nikbearbrown/reading-work-through-seven-facets/tree/main/facet-map. The data is CC BY 4.0 and the scripts are MIT. It holds the phrases, the O\*NET crosswalk, the lexicon layer, the blind concept coding (guide, prompts, both coders' replies, agreement), the mapper and the build script.
- **Coding kit:** https://github.com/nikbearbrown/irreducibly-human-facets, MIT, pinned for this paper at `f48fee6`.
- **Withheld:** posting text, syllabus text and coder hand-ins [NEEDS: the access route for reviewers].

## AI use statement

Claude models did most of the work, under the author's direction:

- **Claude Opus 5.5, through Claude Code:** first coder in both pilots; drafted both guides, the cue phrases, the proposed skill assignments, the analysis and map scripts, and this draft.
- **Claude Sonnet 5.5 and Claude Opus 5.5:** blind coders of posting lines, syllabus units and lexicon concepts.
- **The earlier methods version:** prepared with adapted PaperOrchestra agents run through Codex, then reviewed with the Critique skill. This draft was written with Critique in silent mode.

The authors are responsible for the content [AUTHOR DECISION: confirm the wording and the venue's AI-disclosure requirements].

## Author contributions and acknowledgments

[AUTHOR DECISION: authors and CRediT roles. The kit's Contributing section sets Yale authorship criteria. Coders are acknowledged by name unless they decline.]

## References

Entries marked *carried* come from this paper's earlier methods version. Verify every entry before submission.

- [@cohen-1960] Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement*, 20(1), 37–46. https://doi.org/10.1177/001316446002000104 *(carried)*
- [@feinstein-cicchetti-1990] Feinstein, A. R., & Cicchetti, D. V. (1990). High agreement but low kappa: I. The problems of two paradoxes. *Journal of Clinical Epidemiology*, 43(6), 543–549. https://doi.org/10.1016/0895-4356(90)90158-L *(title and pages to verify)*
- [@onet-content-model] National Center for O\*NET Development. The O\*NET Content Model. https://www.onetcenter.org/content.html *(carried)*
- [@skillspan] Zhang, M., Jensen, K. N., Sonniks, S. D., & Plank, B. (2022). SkillSpan: Hard and soft skill extraction from English job postings. *Proceedings of NAACL 2022*. https://aclanthology.org/2022.naacl-main.366/ *(carried; check author initials)*
- [@cedefop-2022] Cedefop. (2022). *Assessing the representativeness of online job advertisements*. Working Paper 17. https://www.cedefop.europa.eu/files/6217_en.pdf *(carried)*
- [@sostero-fernandez-macias] Sostero, M., & Fernández-Macías, E. JRC125917. https://publications.jrc.ec.europa.eu/repository/handle/JRC125917 [CITATION NEEDED: full title and year]
- [@irreducibly-human] Brown, N. B. Irreducibly Human (curriculum framework). https://github.com/nikbearbrown/Irreducibly-Human/blob/aa9f9ff65bf710519be6496486a04f3197a6d22e/README.md#the-taxonomy
- [@ihwl] Humanitarians AI. Irreducibly Human Work Lexicon. https://github.com/nikbearbrown/irreducibly-human-work-lexicon
- [@concept-guide] Concept guide, version 1 (frozen 2026-11-28). `facet-map/lexicon-coding/CONCEPT-GUIDE.md` in this repository.
- [@kit-guide] Coder guide, kit revision `f48fee6`. https://github.com/nikbearbrown/irreducibly-human-facets/blob/f48fee68639fec5d5f33adf8ca1c4e38ccad8d0e/CODER-GUIDE.md
- O\*NET 30.2 database, USDOL/ETA, CC BY 4.0. https://www.onetcenter.org/database.html [NEEDS: the release-specific URL]
- [CITATION NEEDED: Fleiss (1971); occupational AI-exposure studies; model-as-annotator reliability; syllabus and curriculum coding; studies comparing task profiles from ads and surveys, cited in section 2 of the methods version.]

## Figure plan

| Figure | Answers | Source | Status |
|---|---|---|---|
| 1. Two documents, two evidence limits | How do postings and syllabi differ as evidence? | `figures/document-evidence.png` | In the text |
| 2. Reliability design and planned external check | What has been done and what is planned? | `figures/validation-workflow.png` | In the text |
| 3. One posting, mapped | How does the map place a posting? | Table 1, rendered as a figure | Planned |
| 4. Facets per posting, snapshot | How many facets does a typical posting show? | Section 5.2 distribution | Planned |
| 5. Phrase precision and recall by facet | Where does the map fall short? | Table 3 | Planned |
