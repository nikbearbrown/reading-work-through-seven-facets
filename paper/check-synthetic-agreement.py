"""Verify the paper's arithmetic against the kit without private data.

Needs a checkout of the public coding kit, github.com/nikbearbrown/irreducibly-human-facets. Point FACETS_KIT at it:

    FACETS_KIT=../irreducibly-human-facets python3 -B paper/check-synthetic-agreement.py
"""
import math
import os
import sys
from pathlib import Path

kit = Path(os.environ.get("FACETS_KIT", Path(__file__).resolve().parents[1]))
if not (kit / "scripts" / "compare_coders.py").exists():
    sys.exit(f"no kit at {kit}: set FACETS_KIT to a checkout of github.com/nikbearbrown/irreducibly-human-facets")
sys.path.insert(0, str(kit / "scripts"))
from compare_coders import cohen, facets_of, label


def row(mode, primary, second=""):
    return {"mode": mode, "facet": primary, "facet2": second}


out = row("OUT", "-")
sit = row("SIT", "-")
nh = row("DO", "NH")
pa = row("DO", "PA")
rows = [
    (out, out), (sit, sit), (nh, nh),
    (row("DO", "PA", "CC"), row("DO", "CC", "PA")),
    (row("KNOW", "PA"), pa), (pa, None),
]
paired = [(a,b) for a,b in rows if a is not None and b is not None]
kappa, raw = cohen([(label(a), label(b)) for a,b in paired])
joint = sum((a["mode"],label(a)) == (b["mode"],label(b)) for a,b in paired)
modes = sum(a["mode"] == b["mode"] for a,b in paired)
faceted = [(a,b) for a,b in paired if a["facet"] != "-" and b["facet"] != "-"]
duties = [(a,b) for a,b in paired if a["mode"] == b["mode"] == "DO"]
def matched(xs):
    return sum(label(a) == label(b) for a,b in xs), len(xs)
assert (len(paired),len(rows)) == (5,6)
assert math.isclose(kappa,.75) and math.isclose(raw,.8)
assert modes == 4 and joint == 3
assert matched(faceted) == (2,3) and matched(duties) == (1,2)
assert tuple(sum("PA" in facets_of(pair[i]) for pair in paired) for i in (0,1)) == (2,2)
assert sum("PA" in facets_of(a) and "PA" in facets_of(b) for a,b in paired) == 2
print("OK: synthetic coverage, headline kappa, mode, joint, subset, and PA presence")
