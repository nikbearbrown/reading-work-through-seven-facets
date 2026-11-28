# The facet map

**Phrases and work concepts mapped to the seven Irreducibly Human facets, so that any job posting can be placed on the facets it shows.** A posting needs only one matching line to be placed on a facet. Every assignment names the phrase, or the rule, that made it. Version 0.2.0, built 2026-11-28.

The map has three layers:

| File | What it maps | Size |
|---|---|---|
| [phrases.json](phrases.json) | Phrases in posting lines → facet. Each phrase is a case-insensitive regular expression with a plain-language gloss, its source, its status and its evidence. | 102 phrases |
| [onet-crosswalk.json](onet-crosswalk.json) | O\*NET's 52 abilities, 35 skills and 33 knowledge areas → facet | 120 descriptors |
| [lexicon-facets.json](lexicon-facets.json) | Every concept in the [Irreducibly Human Work Lexicon](https://github.com/nikbearbrown/irreducibly-human-work-lexicon) (commit `5a2b44df`) → facet, by crosswalk, rule or blind coding | 3,754 concepts: 3,685 with a facet, 12 with none, 57 contested |
| [lexicon-coding/](lexicon-coding/README.md) | The blind coding of the 703 concepts no rule settled: frozen guide, prompts, both coders' codes and replies, agreement | 703 concepts, 2 coders |

[summary.md](summary.md) has the counts. [map_facets.py](map_facets.py) applies the phrase layer to any posting.

## Map a posting

```bash
python3 map_facets.py examples/synthetic-posting.txt
```

Put one duty or requirement line per text line, and remove pay, benefits and legal lines first. Add `--json` for machine-readable output. The mapper uses only the Python standard library. For the invented example posting, the output starts:

```text
CC             Investigate why the failure recurs on the test line and lead the root cause analysis.  <- root cause [CC-001]; ...
EW, MS         Review the output before it ships and sign off on each release.  <- review ... [MS-001]; sign off [EW-004]; ...
PA (default)   Write and maintain test scripts in Python.
```

## How a line is mapped

1. A line takes the facet of every phrase it matches.
2. A job line that matches no phrase is **Pattern & Association by default**. This follows coder-guide rule 2: Pattern & Association is coded only when nothing else carries the line.
3. A posting's facets are the facets on its lines.

## The phrase layer

Each phrase records:

- `facet`, `pattern`, `phrase` (the gloss), and `mode_hint` (KNOW or BE, where the phrase is a credential or a trait);
- `source`: the cue screen written during the pilot, or a later addition;
- `evidence`:
  - `round1_lines_matched`: how many of the 240 coded round-1 lines the phrase matches;
  - `round1_facet_given_by`: how many of those lines each of the three coders gave this facet;
  - `round1_all_three_agree`: how many all three coders gave it;
  - `snapshot_postings_matched`: how many of the 50,658 postings in the 2026-11-11 snapshot it matches.
- `status`:
  - **supported:** the phrase matched 2 or more round-1 lines, and on at least two thirds of them all three coders gave the line this facet;
  - **contested:** it matched 2 or more lines but fell short of that;
  - **untested:** it matched fewer than 2 lines.

The round-1 evidence is in-sample: the phrases were written with those lines in view, so it is an upper bound. Round 2's codes will be added as evidence once round 2 closes.

Pattern & Association has no phrases of its own. It is the default.

## The concept layer

Every concept records its `facet` and the `basis` for it:

| Basis | Concepts |
|---|---|
| **The author's crosswalk** of O\*NET abilities (Nik Bear Brown, draft, 2026-11-21) | 52 abilities: 14 Pattern & Association, 33 Embodied & Sensorimotor, 1 Metacognitive & Supervisory (Problem Sensitivity). Originality and Category Flexibility are contested between Pattern & Association and Metacognitive & Supervisory. Selective Attention and Time Sharing have no clean home. |
| **The author's proxies** among O\*NET skills | 11 skills: six Social & Personal (Social Perceptiveness, Coordination, Persuasion, Negotiation, Instructing, Service Orientation); four Metacognitive & Supervisory (Monitoring, Critical Thinking, Complex Problem Solving, Judgment and Decision Making); one Causal & Counterfactual (Systems Analysis). O\*NET measures performance, not the facet itself. |
| **Proposed** (Claude Opus 5.5, 2026-11-27; to contest) | The other 24 O\*NET skills. For example: Troubleshooting is Causal & Counterfactual; Quality Control Analysis and Operations Monitoring are Metacognitive & Supervisory; Repairing is Embodied & Sensorimotor; Time Management has no clean home. |
| **Coder-guide rules** | Knowledge areas, tools, platforms, libraries, languages, frameworks, standards and methods are Pattern & Association: knowing a domain or a tool. Professional licences (nursing, pharmacy, engineering, real estate, insurance) are Existential & Wisdom, as accountability markers (rule 6). Vendor and course certifications are Pattern & Association. Licences to drive or operate a vessel are Embodied & Sensorimotor. |
| **Blind coding** by Claude Sonnet 5.5 and Claude Opus 5.5 from a frozen [concept guide](lexicon-coding/CONCEPT-GUIDE.md) (2026-11-28) | The 688 lexicon skills and 15 non-O\*NET abilities that no rule settled. The coders agreed on 648 (92.2%, κ 0.88): 351 Pattern & Association, 141 Embodied & Sensorimotor, 41 Metacognitive & Supervisory, 37 Social & Personal, 32 Collective & Distributed, 18 Existential & Wisdom and 16 Causal & Counterfactual, with 12 naming no act. The other 55 are `contested`, with both coders' facets listed. See [agreement.md](lexicon-coding/agreement.md). |

## What it can't do yet

- **Patterns don't read context.** "No human in the loop" was one reason a phrase had to be narrowed. Collaboration phrases fire on boilerplate, which is why Collective & Distributed reaches 80% of postings.
- **Recall is low.** On the round-1 lines the phrases catch 27–75% of the lines coders gave each facet, depending on the facet and coder. A posting the map shows as Pattern & Association only may still show other facets to a reader.
- **Most phrases are untested.** 82 of 102 matched fewer than two coded lines.
- **The coded concepts rest on two Claude models** reading short definitions. Metacognitive & Supervisory is again where they split most (κ 0.69): Opus gave it to 86 concepts and Sonnet to 50.
- **The concept rules are coarse.** "Knowing a domain is Pattern & Association" puts knowledge of psychology and of databases in the same place.

## Add or change a phrase

Open an issue or a pull request with:

- the pattern;
- its facet;
- invented example lines it should and should not match;
- the coder-guide rule it rests on.

Don't paste real posting text. A maintainer reruns `build_facet_map.py`, which needs the private coded lines and the snapshot, to attach evidence.

## Licence and attribution

- **Data and documentation:** CC BY 4.0. **Scripts:** MIT.
- **O\*NET:** element ids and names come from the O\*NET 30.2 database, USDOL/ETA, under [CC BY 4.0](https://www.onetcenter.org/license_db.html). The facet assignments are this project's and are not endorsed by USDOL/ETA.
- **Lexicon:** concept names and ids come from the Irreducibly Human Work Lexicon.
