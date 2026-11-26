# synthetic agreement check

This fixture is invented. It contains no study labels or posting text. It runs the scoring code in the public coding kit, so you need a checkout of the kit next to this repository, at the revision the paper pins:

```sh
git clone https://github.com/nikbearbrown/irreducibly-human-facets ../irreducibly-human-facets
git -C ../irreducibly-human-facets checkout f48fee6
FACETS_KIT=../irreducibly-human-facets python3 -B paper/check-synthetic-agreement.py
```

For valid pairs the kit’s primary label function returns OUT, SIT- for a setting with no facet, or the primary facet/NH. It does not count secondary order or confidence. Report mode agreement separately. An incomplete reply fails the kit's completion checks and is never silently converted to OUT or NH. The diagnostic below can describe an incomplete pair but does not submit it to the headline comparison.

| invented row | coder A: mode, primary, second | coder B: mode, primary, second |
|---|---|---|
| 1 | OUT, –, blank | OUT, –, blank |
| 2 | SIT, –, blank | SIT, –, blank |
| 3 | DO, NH, blank | DO, NH, blank |
| 4 | DO, PA, CC | DO, CC, PA |
| 5 | KNOW, PA, blank | DO, PA, blank |
| 6 | DO, PA, blank | missing |

Coverage is 5/6. On the five comparable rows, headline agreement is 4/5 (Cohen's κ = 0.75); mode agreement is 4/5; joint mode and headline agreement is 3/5. Conditionally, primary agreement among rows where both used a facet/NH is 2/3, and where both called DO is 1/2. In row 4, neither primary matches, but both coders assign PA and CC when secondary labels are included. PA presence has two positives for each coder, both on the same two comparable lines. This example is a calculation check, not an observed result.
