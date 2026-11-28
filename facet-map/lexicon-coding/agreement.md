# Blind concept coding: agreement (sonnet-5-5 vs opus-5-5)

703 lexicon concepts (688 skills, 15 abilities), coded from the frozen [concept guide](CONCEPT-GUIDE.md) in 29 batches.

| Measure | Agreement | Cohen's kappa |
|---|---|---|
| Primary facet (9 values, including "-") | 648/703 (92.2%) | 0.882 |
| Facet beyond Pattern & Association, or not | 665/703 (94.6%) | 0.891 |

Per facet, primary or secondary (kappa for "is the facet on the concept"), and each coder's count:

| Facet | Kappa | sonnet-5-5 | opus-5-5 | Both |
|---|---|---|---|---|
| Pattern & Association | 0.89 | 378 | 376 | 357 |
| Embodied & Sensorimotor | 0.94 | 159 | 167 | 156 |
| Social & Personal | 0.87 | 47 | 46 | 41 |
| Metacognitive & Supervisory | 0.69 | 50 | 86 | 49 |
| Causal & Counterfactual | 0.87 | 18 | 23 | 18 |
| Collective & Distributed | 0.87 | 46 | 41 | 38 |
| Existential & Wisdom | 0.78 | 20 | 28 | 19 |
| No clean home | undefined (no concept coded) | 0 | 0 | 0 |

Primary facet counts:

| Facet | sonnet-5-5 | opus-5-5 | Agreed |
|---|---|---|---|
| Pattern & Association | 377 | 364 | 351 |
| Embodied & Sensorimotor | 149 | 146 | 141 |
| Social & Personal | 42 | 38 | 37 |
| Metacognitive & Supervisory | 43 | 62 | 41 |
| Causal & Counterfactual | 16 | 22 | 16 |
| Collective & Distributed | 42 | 34 | 32 |
| Existential & Wisdom | 19 | 23 | 18 |
| No clean home | 0 | 0 | 0 |
| No facet | 15 | 14 | 12 |

Most common disagreements (unordered pairs): MS/PA 15; ES/PA 7; ES/MS 5; CC/PA 5; CD/PA 4; CD/EW 3; PA/SP 3; -/PA 3

Agreement by sonnet-5-5's confidence: H 294/294 (100%), L 70/97 (72%), M 284/312 (91%)
Agreement by opus-5-5's confidence: H 339/339 (100%), L 52/78 (67%), M 257/286 (90%)

Calls: 58 batches, 59 attempts; served by claude-opus-5-5, claude-sonnet-5-5; notional cost $3.21 on a subscription plan.

Both coders are Claude models, so this is an upper bound on agreement, not human reliability.
