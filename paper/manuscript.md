# Reading Work Through Seven Facets: a coding protocol for job postings and syllabi

*Rough draft, 2026-11-27. It reports interim results. Every coder so far is a Claude model, and round 2 of the job-posting coding is still open to people and to models from other providers, so every number here may change. Bracketed notes mark what is still missing: `[NEEDS: …]` a fact, `[CITATION NEEDED: …]` a source, `[ASSUMPTION: …]` an inference to confirm, and `[AUTHOR DECISION: …]` a choice for the authors.*

> **Coding in round 2?** Hand in your codes before you read this draft. The [coding kit](https://github.com/nikbearbrown/irreducibly-human-facets) has the instructions.

## Abstract

Studies of how AI will change work usually describe jobs through occupational databases. Those descriptions may not reach the capacities that matter most when machines take over pattern-matching. We use the seven facets of the Irreducibly Human framework as labels for kinds of work:

- Pattern & Association
- Embodied & Sensorimotor
- Social & Personal
- Metacognitive & Supervisory
- Causal & Counterfactual
- Collective & Distributed
- Existential & Wisdom

We ask whether independent readers can apply them reliably to the documents where work is described line by line: job postings and course syllabi.

**Job postings.** Mapped onto these facets, 47 of O\*NET's 52 abilities fall in the first two, and four facets receive none. In a development round of 240 posting lines from 12 job families, every facet appeared. Each facet beyond the first two was on 13 to 38 of the 186 job-related lines, counting secondary codes. But only 82 of those 186 lines named an act; the rest named knowledge, traits or settings.

Two blind model coders agreed on the line label for 210 of 240 lines (87.5%, Cohen's κ 0.84). On 208 fresh lines from 12 other employers, they agreed on 184 (88.5%, κ 0.84). Agreement on lines both coders called acts fell from 85.7% to 78.5%. Agreement on Metacognitive & Supervisory fell from κ 0.61 to κ 0.32.

**Syllabi.** Under a parallel guide, 19 graduate syllabi were coded by grade share, about 930 units. What they grade is mostly Pattern & Association, and no blind coder's graded profile reached Social & Personal or Embodied & Sensorimotor. Several courses practise supervisory work in class that their syllabi never grade.

**What this does and doesn't show.** Every coder so far is a Claude model, and one of them wrote the guides. The agreement is therefore an upper bound, not human reliability, and nothing here shows that a machine cannot do a coded act. We release a frozen coding kit and invite people and models from other providers to code the fresh round.

## 1. Introduction

### 1.1 Describing work for an age of capable machines

Estimates of AI's effect on jobs rest on how jobs are described. The dominant US description, O\*NET, organises occupations into Abilities, Skills, Knowledge, Work Styles, Work Activities, Work Context and occupation-specific Tasks [@onet-content-model]. Research that scores occupations for exposure to AI typically works from these descriptors [CITATION NEEDED: two or three studies that score occupational AI exposure from O\*NET abilities or tasks; search terms "AI occupational exposure O\*NET abilities", "LLM exposure occupations tasks"]. A description can only show what it was built to record. A score built on it inherits those limits.

The Irreducibly Human framework describes seven facets of human capacity, and how well machines handle each [@irreducibly-human]:

- **Pattern & Association** comes first. The framework calls AI superhuman there.
- **Embodied & Sensorimotor** follows: physical skill, tool use, presence.
- **The other five** come after that:
  - Social & Personal
  - Metacognitive & Supervisory: checking output, framing problems, knowing when a rule does not apply
  - Causal & Counterfactual
  - Collective & Distributed
  - Existential & Wisdom: owning consequential decisions and weighing values

The framework's argument is that much of what remains distinctively human in work sits in those five. Here the facets are non-ordinal labels for kinds of acts, not a ranking or a claim about machine limits.

### 1.2 The gap

Before this study, the author mapped O\*NET's 52 abilities onto the seven facets [NEEDS: crosswalk file, mapping rules and who made it]:

- **The first two facets:** 47 of the 52 abilities, 14 in Pattern & Association and 33 in Embodied & Sensorimotor.
- **Metacognitive & Supervisory:** one ability cleanly, plus two contested.
- **No clean home:** two abilities, Selective Attention and Time Sharing.
- **The other four facets:** none.

This shows how the abilities domain was built. It does not show that O\*NET as a whole omits social, supervisory or institutional work: its Tasks, Work Activities and Work Styles may cover some of it [@onet-content-model]. A fair comparison would apply explicit matching rules to Tasks and Activities. We leave that for later (section 6.3).

Job postings offer a different view. Employers describe a job line by line, in their own words, and some lines name the acts at issue: checking what a model produced before anyone relies on it, finding why a failure recurs, deciding when a case needs an exception. Annotation schemes for job postings exist, but they extract named skills, not the kind of act a line describes [@skillspan]. The Irreducibly Human Work Lexicon gives named work concepts stable records [@ihwl]. Neither tells us whether a line describing a check, a diagnosis or a decision can be told apart from a line describing routine production, or whether different readers would agree.

The same question applies to education. A syllabus that promises "judgment" is different evidence from an assignment that grades a justified decision. If the facets can be read reliably from syllabi too, what courses grade can be set beside what postings ask for. The two are not a matched comparison, but one is a necessary first step toward the other.

### 1.3 Questions

This is a methods paper with descriptive pilots. We do not test a causal hypothesis.

- **RQ1.** Can job-posting lines be coded for the kind of statement they make (mode) and the facet the stated act rests on, and do all seven facets occur?
- **RQ2.** Do independent coders using a frozen written guide agree, on the lines the guide was developed from and on fresh postings from other employers? Where do they disagree?
- **RQ3.** Can the same facets be read from syllabi, separating what a course states, practises and grades, and do independent coders agree on that evidence status?
- **RQ4 (exploratory).** Does a cheap cue-phrase screen recover facet language at the scale of a full posting snapshot?

## 2. Related work

- **Occupational taxonomies.** O\*NET separates abilities, skills, knowledge, work styles, activities, context and tasks [@onet-content-model]. Online-ad studies have compared task profiles read from job ads with survey-based task measures. They find that what ads represent depends on scope and source [@sostero-fernandez-macias].
- **Job-posting annotation.** SkillSpan annotates hard- and soft-skill spans in English postings [@skillspan]. Our unit is the line, and our target is the described act and its evidentiary mode, even when no named skill is present.
- **Representativeness of ad data.** Comparisons of online job advertisements with official statistics warn that posting data over- and under-represent occupations and sectors [@cedefop-2022].
- **Model coders as annotators.** [CITATION NEEDED: studies comparing large-language-model annotation with human annotation for content-analysis or classification tasks, including reliability between model runs; search terms "LLM annotation reliability content analysis", "ChatGPT annotators intercoder agreement".]
- **Agreement statistics.** Cohen's kappa for two coders [@cohen-1960]; its known behaviour under unbalanced categories [@feinstein-cicchetti-1990]; Fleiss' kappa for many coders [CITATION NEEDED: Fleiss (1971), multi-rater kappa]. We use the conventional reading bands only as orientation [CITATION NEEDED: Landis and Koch (1977)].
- **Curriculum analysis.** [CITATION NEEDED: studies that code syllabi or course outlines for skills or learning outcomes, especially ones separating stated outcomes from assessed work; search terms "syllabus analysis learning outcomes coding", "curriculum mapping assessment alignment".]

## 3. Instrument

### 3.1 Facets

| Code | Facet | A line is coded here when the act it describes rests on… |
|---|---|---|
| PA | Pattern & Association | producing, classifying, summarising, translating or building to a known method; knowing tools, rules and domains |
| ES | Embodied & Sensorimotor | using the body or senses on the physical world, or being present where the work needs it |
| SP | Social & Personal | a relationship with particular people, where trust or history carries the work |
| MS | Metacognitive & Supervisory | checking whether output is right, noticing that something is wrong, knowing when a rule does not apply, framing the problem |
| CC | Causal & Counterfactual | finding why something happens, or estimating what would happen under a change |
| CD | Collective & Distributed | working within and through teams and institutions: alignment, coalitions, governance, norms |
| EW | Existential & Wisdom | owning a consequential decision and its outcome, weighing values, deciding what is worth doing |
| NH | No clean home | a limit on capacity (juggling, sustained attention, workload) rather than a capacity |

Each line gets a **primary facet**: the capacity most directly needed for the act as described, not a claim that it is essential to the job. A **secondary facet** is optional when the line names a distinct second act. A coder confidence of H, M or L is also recorded.

### 3.2 Mode

| Mode | Use when | Strength as evidence |
|---|---|---|
| DO | the line names work the job does | strong |
| KNOW | knowledge, tools, degrees, licences, years of experience | medium |
| BE | a trait with no act named | weak |
| SIT | the setting or stakes, not the act | context only |
| OUT | pay, benefits, legal notices, policy, duplicates | excluded; no facet |

Mode is recorded separately so that a facet carried only by an adjective ("strategic thinker") is not counted as the same evidence as an act ("decide scope, sequencing and trade-offs").

### 3.3 Decision rules

Ten decision rules settle the commonest boundary cases [@kit-guide]:

1. Code the act, not the adjective.
2. Code PA first only when nothing else carries the line.
3. Customer contact is not automatically SP.
4. Teamwork verbs are CD at medium confidence.
5. "Ownership" language is EW at low confidence unless an outcome and its stakes are named.
6. A state licence is an accountability marker, coded KNOW + EW.
7. Presence is ES only when the work needs it.
8. Strategy and objectives are EW.
9. Data analysis is PA unless a cause, experiment or counterfactual is named.
10. Confidence is the coder's own.

The guide was written by the first coder during the development round and frozen before the fresh round. It is pinned at kit revision `f48fee6`. Three further rules suggested by the development disagreements (section 5.1) are **proposed, not applied**:

- **11.** MS needs a named check.
- **12.** Settings carry no facet from stakes alone.
- **13.** Hands-on tool experience is ES first.

### 3.4 Syllabus extension

The syllabus guide keeps the facets and adds codes for each unit:

- an **evidence status**: ASSESSED, PRACTISED, OBJECTIVE, NAMED, TRAIT, CONTEXT or OUT;
- skill or knowledge;
- new or assumed;
- an **AI role**: uses, checks, builds or none.

A unit is an objective, assignment description, rubric item, schedule line or policy statement. Units can also be linked to the grading line that carries their weight. The guide went through four versions:

| Version | Adopted | Change |
|---|---|---|
| 1 | Pilot | First version |
| 2 | 2026-11-22 | Rules 13–16: schedule lines that only name a due item are NAMED; AI role only on units with a student act; peer feedback is MS only when the unit names what is checked; weight by grade share |
| 3 | Same day | Rules 17–20: which units carry a grading line's weight |
| 4 | 2026-11-23 | Rules 21–23: requirements set for all graded work take the grade value `all`; no round has been coded under it yet |

[NEEDS: syllabus guide pinned at a public revision, or a statement that it remains private.]

![Two sources and their different evidence limits.](figures/document-evidence.png)

**Figure 1.** Work is observed through different documents. Keep mode with the facet in ads and evidence status with the facet in syllabi.

## 4. Methods

### 4.1 Job-posting source and samples

**Frame.** A snapshot of employer job boards taken on 2026-11-11 (Greenhouse, Ashby and SmartRecruiters listings): 53,331 live postings with description text, mostly from technology companies. This is a convenience frame, not a sample of the labour market. Clinical families in it are dominated by two employers' templates.

**Unit.** A line in a duty or requirements section: one bullet, or one paragraph when there are no bullets. A section parser keeps lines between a duty heading and a stop heading such as benefits or compensation. It found duty lines in 50,658 postings (1,158,513 lines) and none in 2,673. Perks and legal lines that pass the parser are coded OUT, so parser errors stay separate from facet errors.

**Development round (round 1).** One posting per job family across 12 predefined families, each with 10 to 28 duty lines, drawn with a fixed seed. That gave 240 lines, 186 of them about the job. [NEEDS: the family list and the round-1 seed in the supplement.]

**Fresh round (round 2).** The same 12 families and line filter, with seed 20261122. It excluded every round-1 posting and all 10 round-1 employers, and took no employer twice. That gave 12 postings, 208 lines and 12 employers, with no line identical to a round-1 line.

The round 2 sample tests transfer to other employers' documents from the same frame and period, not transfer across time or collection systems. Two family assignments shifted: the nursing family was broadened, and the technician drawn maintains manufacturing software. Physical work is therefore nearly absent from round 2. No power target was set. Both rounds were kept small enough for a person to code by hand: about two hours for round 2 [ASSUMPTION: this was the reason for the size].

### 4.2 Coders

**Development round.**

- **First coder:** Claude Opus 5.5, which wrote the guide while coding, so its codes are not blind.
- **Two blind coders**, given only the guide and each posting (title, company, section headings, numbered lines):
  - Claude Sonnet 5.5.
  - A run requested as Claude Fable 5.2. The provider's response metadata shows it was served by Claude Opus 5.5, so it is reported as a blind Opus run.

**Fresh round.** Sonnet 5.5 and Opus 5.5 coded the 208 lines through the released kit, each in an isolated copy.

**How every model call was made.**

- One headless Claude Code call per posting, on a subscription plan, so each posting had a fresh context.
- No tools, settings, MCP servers or memory, run from an empty working folder, with structured JSON output validated against the kit's schema.
- The kit allows one retry, sent back with the checker's errors. All 48 calls across both rounds passed on the first attempt, so no retry was used.
- Each call recorded the requested and the served model.
- Decoding settings are the provider defaults and cannot be pinned [ASSUMPTION: default temperature; no seed control in the CLI].

The fresh-round codes reported here are **interim**. Round 2 is open to further coders, people and models from other providers, under unchanged instructions.

### 4.3 Agreement measures

Definitions follow the analysis contract in this paper's earlier methods version and the kit's comparison script. The round-1 and interim round-2 figures were recounted from the line-level tables after they were first computed.

- **Line label (headline).** OUT if the mode is OUT, "SIT–" if a setting has no facet, otherwise the primary facet or NH. Exact pairwise agreement over all retained lines, with Cohen's κ.
- **Primary facet on jointly faceted lines,** and **on jointly DO lines.** Both are conditional: they leave out disagreements about whether a line qualifies, so they never replace the headline. [NEEDS: eligibility transition counts (both, left only, right only, neither) for each subset.]
- **Facet presence.** For each facet, whether it is coded as primary or secondary, over all lines, with κ and each coder's count.
- **Many coders.** When round 2 closes, Fleiss' κ across all complete hand-ins, plus the pairwise table.

Lines share a posting, so intervals, where given, will be computed at the posting level [ASSUMPTION: bootstrap over postings]. Facets with a dozen positive lines give unstable κ, so counts are reported beside every coefficient.

![From frozen codebook and blind rating to reliability and independent reference checks.](figures/validation-workflow.png)

**Figure 2.** The top row is the current reliability design. The lower row is a proposed study using new documents for independent reference and test coding. Neither row claims validation.

### 4.4 Cue screen

For each facet except PA, a hand-written list of cue phrases was run over all 50,658 parsed postings. It produced the share of postings with at least one cue line, by job family, plus a separate cue set for human checking of machine output. The cues were written with the round-1 lines in view, so their precision and recall on those lines are an upper bound. Twelve random hits of the machine-output cue set were read by hand. [NEEDS: the cue list as a supplementary table; confirm whether the 1.1% headline was recomputed after the phrase "no human in the loop" was excluded.]

### 4.5 Syllabus source, samples and coders

**Source.** Fall 2026 syllabi for graduate courses in one university's engineering and information programmes [ASSUMPTION: describe the college and programme as the author prefers], read from a private institutional collection. Each PDF was matched to its course registration number. A separate verification listed which documents were confirmed, conflicting or missing. Units were cut by hand with page numbers, and a script checked every fragment against the PDF text. University boilerplate was not coded. In the pilot and round 2, coded units held 4–30% of each syllabus's words [NEEDS: round-3 range].

| Round | Syllabi | Units | Guide version | Notes |
|---|---|---|---|---|
| Pilot | 3 (contrasting: technical, design, business) | 165 | 1, recoded later under 2 | One document's section match is unconfirmed: it is a stress case |
| Round 2 | 8 distinct (10 confirmed sections) | 260 | 2 | |
| Round 3 | 8 fresh (documents with conflicting metadata) | 505 | 3 | Highest word-sequence similarity to any coded syllabus 0.77, the shared template |

Together, the three rounds cover 19 distinct syllabi and 930 units.

**Coders.** The first coder (Claude Opus 5.5) wrote each guide version. Blind Sonnet 5.5 and blind Opus 5.5 coded every round from the guide alone, one call per syllabus.

**Course profile.** A course's taught profile is the facet distribution of its ASSESSED units, weighted by grade share from version 2 on. A primary facet counts 1 and a secondary 0.5. It is computed over the part of the grade tied to a described act, which is reported beside it as "graded share described". A syllabus with no weights is profiled by counting its assessed units and marked low evidence.

One round-3 syllabus was written by an author of this paper in the framework's vocabulary. Before coding, one passage was removed from that syllabus's text [NEEDS: say what was removed and why].

### 4.6 Data handling and ethics

**Posting text.** It belongs to the employers and is not redistributed. The public kit holds posting facts (company, title, link, line count), the guide, prompts, schema and scripts. The lines go privately to authorised coders. Hand-ins quote cue words, so they stay private.

**Syllabi.** These come from a private institutional collection [NEEDS: permission to report course-level results, and whether course titles may be named in a public version].

**Human coders.** No human coder has taken part yet. [NEEDS: institutional review determination before collecting and reporting human coders' annotations; consent wording for acknowledgment.]

## 5. Results

### 5.1 Job postings: what the lines contain (RQ1)

**Mode.** Of the 186 job-related lines in round 1, 82 name an act (DO), 72 name knowledge (KNOW), 21 a trait (BE) and 11 a setting (SIT).

**Facets.** Table 1 sets the development round's facet counts beside the O\*NET abilities crosswalk and the cue screen. The units differ, so read across rows, not down columns as one scale.

**Table 1.** Facets in three sources.

| Facet | O\*NET abilities (of 52) | Round 1 lines, primary [with secondary] (of 186) | Cue screen: postings with ≥1 cue line (of 50,658) |
|---|---|---|---|
| Pattern & Association | 14 | 76 [92] | not screened |
| Embodied & Sensorimotor | 33 | 14 [17] | 9% |
| Social & Personal | 0 | 15 [32] | 32% |
| Metacognitive & Supervisory | 1 (+2 contested) | 17 [30] | 35% |
| Causal & Counterfactual | 0 | 9 [13] | 33% |
| Collective & Distributed | 0 | 22 [38] | 80% |
| Existential & Wisdom | 0 | 28 [37] | 41% |
| No clean home | 2 | 2 | not screened |

Round-1 counts are the first coder's.

**Facets beyond the first two.** Every one occurred: on 13 to 38 lines each, counting secondary codes. Existential & Wisdom had the most low-confidence codes (10 of its 28 primaries). It arrived three ways:

- accountability for named results;
- licences;
- "ownership" or "integrity" language.

**Postings.** Each round-1 posting showed at least two of those five facets under all three coders, and under each blind coder 10 of the 12 showed three or more.

**Licensed postings.** The two clinical-care postings and the legal posting had the thinnest descriptions:

- the therapy posting had one line describing the work, and 68% of its retained lines were boilerplate;
- the counsel posting had one duty line.

**Examples of acts the lines name** (paraphrased):

- deciding when a case needs an exception to the standard procedure, and checking AI-generated work before it goes to customers or into the accounts (an accounting posting, MS);
- reproducing a customer's problem in a test environment (a support posting, CC);
- estimating what would have happened under a different policy (a data-science posting, CC);
- defining when an AI system should defer to human care (a product-design posting in health, EW with MS);
- noticing off-nominal conditions on a production floor (a technician posting, MS).

### 5.2 Agreement in the development round (RQ2)

**Table 2.** Agreement among the three round-1 coders, over 240 lines. The first coder wrote the guide.

| Measure | First vs Sonnet | First vs blind Opus | Sonnet vs blind Opus |
|---|---|---|---|
| Mode | 97% (κ 0.96) | 96% (κ 0.94) | 95% (κ 0.94) |
| Primary facet, job-related lines | 84% (κ 0.78) | 86% (κ 0.82) | 87% (κ 0.83) |
| Upper facet or not | 91% (κ 0.82) | 93% (κ 0.87) | 92% (κ 0.84) |
| One coder's primary is either of the other's codes | 94% | 93% | 97% |

[NEEDS: numerators and denominators for the first-coder columns.]

"Upper facet or not" means a primary facet outside Pattern & Association and Embodied & Sensorimotor.

**Confidence.** The first coder's confidence tracked agreement. On its H lines, the blind coders matched its primary facet 96–99% of the time; on M lines, 78–86%; on L lines, 52–65%.

**Facet presence.** κ ran from 0.56 to 0.96 across facets and pairs. The exception was Metacognitive & Supervisory:

- κ 0.37 between the first coder and Sonnet;
- coded on 30 lines by the first coder, 12 by Sonnet and 26 by blind Opus.

[NEEDS: full per-facet table as a supplement.]

**Where the coders split.** The disagreements cluster in five places:

- **Metacognitive & Supervisory.** The first coder used it broadly: keeping records reconciled, evaluating new capabilities, tolerance for ambiguity. Sonnet kept it for lines that name a check.
- **Settings.** The blind coders rarely gave settings a facet. Of their eight codes on four high-stakes setting lines, six were no facet or PA.
- **Hands-on tool experience.** It split between ES and PA.
- **Licensed clinical acts.** One medication-management line got three different primary facets from three coders: EW, PA and SP.
- **No clean home.** The blind coders used it more than the first coder did (4 and 6 lines against 2).

**Headline counts.** Lines with a primary facet beyond the first two numbered 91, 83 and 87 across the three coders. DO lines with such a primary numbered 53, 50 and 55.

### 5.3 Agreement on fresh postings (RQ2)

**Table 3.** Blind Sonnet 5.5 against blind Opus 5.5, development and fresh rounds.

| Measure | Round 1 (240 lines) | Round 2 (208 lines, 12 new employers) |
|---|---|---|
| Line label, all retained lines | 210/240 (87.5%), κ 0.843 | 184/208 (88.5%), κ 0.840 |
| Primary facet, jointly faceted lines | 157/180 (87.2%), κ 0.827 | 142/160 (88.8%), κ 0.815 |
| Primary facet, jointly DO lines | 72/84 (85.7%), κ 0.829 | 51/65 (78.5%), κ 0.718 |
| MS presence (primary or secondary), all lines | κ 0.605 | κ 0.316 (Sonnet 7 lines, Opus 16) |
| Share of job-related lines with a primary facet beyond the first two | 44% and 47% | 36% and 38% |

**Facet coverage.** Embodied & Sensorimotor appeared on 0 and 3 round-2 lines, so round 2 cannot test that facet. Every round-2 posting showed at least two of the five facets beyond the first two under both coders.

### 5.4 The cue screen (RQ4)

Across 50,658 postings, the share with at least one cue line was 9% for ES and between 32% and 80% for the other five facets (Table 1). Families separated as follows:

| Family | Postings | ES | SP | MS | CC | CD | EW | Mentions human checking of machine output |
|---|---|---|---|---|---|---|---|---|
| All postings | 50,658 | 9% | 32% | 35% | 33% | 80% | 41% | 1.1% |
| Software engineer | 5,368 | 2% | 37% | 46% | 46% | 81% | 38% | 1.7% |
| Technician | 1,219 | 75% | 8% | 26% | 53% | 41% | 10% | 0.0% |
| Quality / QA | 257 | 16% | 23% | 82% | 69% | 80% | 30% | 0.8% |
| Product manager | 1,367 | 2% | 26% | 31% | 30% | 94% | 76% | 2.8% |
| Data scientist | 320 | 1% | 29% | 42% | 66% | 92% | 44% | 4.1% |
| Therapist / clinician | 300 | 36% | 60% | 12% | 10% | 20% | 25% | 0.0% |

**Accuracy on the round-1 lines.** Precision was 71–100% and recall 23–58%, both upper bounds. [NEEDS: the per-facet precision and recall table.]

**Hand check of the machine-output cue set.** Of 12 random hits:

- 4 asked the worker to check model output;
- 6 concerned designing or understanding human-in-the-loop controls;
- 2 said the opposite ("no human in the loop"). That phrase was then excluded.

### 5.5 Syllabi (RQ3)

**Table 4.** Agreement of the blind syllabus coders (Sonnet 5.5 against Opus 5.5).

| Measure | Pilot, v1 (165 units) | Pilot recoded, v2 | Round 2, v2 (260 units) | Round 3, v3 (505 units) |
|---|---|---|---|---|
| Evidence status | 156/165, κ 0.93 | 159/165, κ 0.95 | 236/260, κ 0.87 | 93% of 505, κ 0.91 |
| Primary facet, jointly faceted | 80/83, κ 0.90 | 72/74, κ 0.92 | 89/95, κ 0.79 | 93% of 192, κ 0.86 |
| Grade line, jointly ASSESSED | not collected | 28/43 | 35/36 | 77/77 |
| Grading lines carried by the same units | – | 6/11 (55%) | 31/40 (78%) | 32/35 (91%) |

[NEEDS: round-3 numerators, and confirmation of the 6/11 and 31/40 counts, which are given only as 55% and 78% in the source.]

**Graded profiles** (blind coders, by grade share, 19 syllabi; full table in the supplement [NEEDS: the 19-syllabus table as a supplement]):

- **Pattern & Association dominates.** Seven syllabi put 100% of their described graded weight on PA under both blind coders. Of the other twelve, seven put at least 74% there under both.
- **Missing facets.** No blind coder's graded profile reached Social & Personal, Embodied & Sensorimotor or No clean home in any syllabus. Collective & Distributed appeared in one syllabus, at 1–2%.
- **The two highest syllabi:**
  - One written by an author of this paper in the framework's vocabulary: 55–62% of its graded weight beyond PA, most of it Metacognitive & Supervisory (47–55%).
  - An introductory agentic-AI course, whose graded work includes reading agent traces, building an evaluation harness and writing an oversight audit: 25–43%.
- **What is graded is often undescribed:**
  - One syllabus names no graded act at all.
  - In another, half the grade goes to assignments the syllabus never describes. Under grade weighting, its two blind coders linked 30% and 80% of its grade to described acts.
- **Practised versus graded.** In two round-3 courses, in-class labs practise supervisory work: plan review, inspecting diffs, verifying against sources, test-and-evaluation. Their graded work is building:

  | Course | Practised beyond PA | Graded beyond PA |
  |---|---|---|
  | An AI-application building course | 47–53% | 9–14% |
  | A prompt-engineering course (no grade weights; low evidence) | 56–77% | 11–21% |

- **AI role.** In the pilot's business course, 20 units mention students using or building AI, and none asks them to check AI output (first coder).

## 6. Discussion

[ASSUMPTION: drafted on provisional Results; rewrite when round 2 closes.]

### 6.1 Postings can carry the facets that ability inventories don't

Job-posting lines name acts in every facet, including the four that receive no O\*NET ability. Those acts are things like checking a model's output, reproducing a failure, estimating a counterfactual or setting when a system should defer to a person. Most of them are recognisable as distinct from routine production, and the facets beyond the first two are not rare: each of them occurs in single postings across families.

That supports using postings as a complementary source for the kinds of work an abilities inventory is not built to record. It does not support the claim that O\*NET misses that work. A comparison with O\*NET Tasks and Work Activities, using explicit matching rules, is the next test.

Two features of the data limit what a facet count can mean:

- **Mode.** Fewer than half the job-related lines name an act. Many lines beyond the first two facets arrive as traits or "ownership" language. A facet profile that ignores mode will overstate the evidence.
- **Thin descriptions.** The jobs the framework would call most human, therapy, nursing and law, have the thinnest postings. They point to a licence instead of describing the work. How a licence is coded decides how these jobs score, and our three coders gave one licensed act three different facets. For licensed work, postings probably have to be supplemented with scope-of-practice documents or O\*NET Tasks.

### 6.2 Agreement holds overall but not where it matters most

Two blind model coders agreed on line labels as often on fresh employers' postings as on the development lines: 87.5% and 88.5%, κ 0.84 both times. The headline therefore does not look like an artefact of writing the guide from the round-1 lines.

The headline hides two weaker signals:

- **Act lines.** Agreement on lines both coders called acts fell from 85.7% to 78.5%. Act lines carry the strongest evidence.
- **Metacognitive & Supervisory.** Agreement fell from κ 0.61 to 0.32. One model reserved it for lines that name a check and the other did not, in both rounds. In the development round the guide's own author used it most broadly of all.

So the supervisory facet, which the framework treats as central, is the least reliably coded. That points at the definition, not only at a coder: proposed rule 11 (MS only with a named check) is the obvious fix. It should be tested on new material, not on these rounds.

### 6.3 Syllabi grade the first facet

Read with grade weights, the graduate syllabi we coded grade mostly Pattern & Association work: building, implementing, exams. They grade almost no social, embodied or collective work. Where courses ask students to supervise AI, they often do it in ungraded labs.

This is not a comparison with the postings. The courses and the jobs are not matched, and a syllabus is a plan, not evidence of what students learn. But it shows that the protocol can tell a course that practises supervision from one that grades it. The highest-scoring syllabus was written in the framework's own vocabulary, so it shows that a syllabus can be written to grade supervisory work. It does not validate the guide.

### 6.4 Limitations

- **Every coder is a Claude model.** Agreement between models of one family can reflect shared conventions. It is an upper bound, not human reliability.
- **The first coder wrote both guides,** and its codes are not blind.
- **The frame is narrow.** One snapshot, mostly from technology-company job boards, with clinical families dominated by two employers' templates.
- **The samples are small and purposive.** Twelve postings per round, one per family. Facets with a dozen positives give unstable κ. Round 2 has almost no physical work.
- **The syllabi come from one institution.** One syllabus was written by an author, and one document's section match is unconfirmed.
- **The labels are interpretations.** A coded line says what a document states. Nothing here measures time spent, hiring demand, learning, or whether a machine can perform an act.
- **The guide versions moved between syllabus rounds**, so syllabus rounds are not a controlled comparison.

### 6.5 What comes next

1. **Close round 2 with independent coders,** people and models from other providers, under unchanged instructions. Report Fleiss' κ and the pairwise table.
2. **Test proposed rules 11–13 on new postings** with a held-out human reference panel and a keyword baseline. Hold out whole employers, and keep test outputs from the adjudicators.
3. **Compare listing-based facet profiles with O\*NET Tasks and Work Activities** per occupation. Use a broad posting set already matched to O\*NET occupations [NEEDS: describe the 1.15M-posting US set and its access terms].
4. **Code a round with more hands-on work** so that ES can be tested.

## 7. Conclusion

Job postings and syllabi can be read line by line for seven kinds of work, including kinds that an abilities inventory does not record. Two blind model coders apply a frozen guide consistently, on fresh documents as well as development ones. The points where they diverge, supervisory work above all, show where the definitions need repair. Whether people agree with the models, and with each other, is the open question. The kit to answer it is public.

## Data, code and materials

- **Coding kit:** https://github.com/nikbearbrown/irreducibly-human-facets, MIT. It holds the guide, prompts, schema, runners, checker and comparison script, pinned for this paper at `f48fee6`.
- **Paper repository:** https://github.com/nikbearbrown/reading-work-through-seven-facets.
- **Withheld:** posting text, syllabus text and coder hand-ins. [NEEDS: the access route for reviewers.]

## AI use statement

Claude models did most of the work, under the author's direction:

- **Claude Opus 5.5, through Claude Code:** first coder in both pilots; drafted both guides, the analysis scripts and this draft.
- **Claude Sonnet 5.5 and Claude Opus 5.5:** blind coders.
- **The public methods draft:** prepared with adapted PaperOrchestra agents run through Codex, then reviewed with the Critique skill.

The author is responsible for the content. [AUTHOR DECISION: confirm the wording, and the venue's AI-disclosure requirements.]

## Author contributions and acknowledgments

[AUTHOR DECISION: authors and CRediT roles. The kit's Contributing section sets Yale authorship criteria. Coders are acknowledged by name unless they decline.]

## References

Entries marked *carried* come from this paper's earlier methods version. Verify every entry before submission.

- [@cohen-1960] Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement*, 20(1), 37–46. https://doi.org/10.1177/001316446002000104 *(carried from the methods draft)*
- [@feinstein-cicchetti-1990] Feinstein, A. R., & Cicchetti, D. V. (1990). High agreement but low kappa: I. The problems of two paradoxes. *Journal of Clinical Epidemiology*, 43(6), 543–549. https://doi.org/10.1016/0895-4356(90)90158-L *(title and pages to verify)*
- [@onet-content-model] National Center for O\*NET Development. The O\*NET Content Model. https://www.onetcenter.org/content.html *(carried)*
- [@skillspan] Zhang, M., Jensen, K. N., Sonniks, S. D., & Plank, B. (2022). SkillSpan: Hard and soft skill extraction from English job postings. *Proceedings of NAACL 2022*. https://aclanthology.org/2022.naacl-main.366/ *(carried; check author initials)*
- [@cedefop-2022] Cedefop. (2022). *Assessing the representativeness of online job advertisements*. Working Paper 17. https://www.cedefop.europa.eu/files/6217_en.pdf *(carried)*
- [@sostero-fernandez-macias] Sostero, M., & Fernández-Macías, E. JRC125917. https://publications.jrc.ec.europa.eu/repository/handle/JRC125917 [CITATION NEEDED: full title and year]
- [@irreducibly-human] Brown, N. B. Irreducibly Human (curriculum framework). https://github.com/nikbearbrown/Irreducibly-Human/blob/aa9f9ff65bf710519be6496486a04f3197a6d22e/README.md#the-taxonomy
- [@ihwl] Humanitarians AI. Irreducibly Human Work Lexicon. https://github.com/nikbearbrown/irreducibly-human-work-lexicon
- [@kit-guide] Coder guide, kit revision `f48fee6`. https://github.com/nikbearbrown/irreducibly-human-facets/blob/f48fee68639fec5d5f33adf8ca1c4e38ccad8d0e/CODER-GUIDE.md
- [CITATION NEEDED: Fleiss (1971); Landis & Koch (1977); occupational AI-exposure studies; model-as-annotator reliability; syllabus and curriculum coding.]

## Figure plan

| Figure | Answers | Source | Status |
|---|---|---|---|
| 1. Two documents, two evidence limits | How do postings and syllabi differ as evidence? | `figures/document-evidence.png` | In the text (schematic) |
| 2. Reliability design and planned external check | What has been done and what is planned? | `figures/validation-workflow.png` | In the text (schematic) |
| 3. Facets in three sources | Where does each source put the seven facets? | Table 1 | Planned: three small panels with their own units, not one axis |
| 4. Per-facet agreement, round 1 against round 2 | Which facets hold up on fresh postings? | the blind pair's facet-presence κ and counts from both rounds | Planned; regenerable from `compare_coders.py` once round 2 closes |
| 5. Practised against graded, by syllabus | Do courses grade what they practise? | the 19-syllabus table and the round-3 course cards | Planned |
