"""Score the two blind concept coders and write codes-<coder>.tsv, merged.tsv and agreement.md.

  python3 score.py sonnet-5-5 opus-5-5
"""
import collections, csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FACETS = ["PA", "ES", "SP", "MS", "CC", "CD", "EW", "NH", "-"]
NAMES = {"PA": "Pattern & Association", "ES": "Embodied & Sensorimotor", "SP": "Social & Personal", "MS": "Metacognitive & Supervisory",
         "CC": "Causal & Counterfactual", "CD": "Collective & Distributed", "EW": "Existential & Wisdom", "NH": "No clean home", "-": "No facet"}


def kappa(a, b):
    n = len(a); po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = collections.Counter(a), collections.Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(a) | set(b)) / n / n
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def load(coder, concepts):
    codes = {}
    for n in range(1, len(concepts["batches"]) + 1):
        d = json.load(open(os.path.join(HERE, "replies", coder, f"batch-{n:02d}.json")))
        assert not d["_meta"]["unresolved_errors"], (coder, n)
        for c in d["codes"]: codes[c["id"]] = c
    return codes


def main():
    c1, c2 = sys.argv[1:3]
    concepts = json.load(open(os.path.join(HERE, "concepts.json")))
    items = [c for b in concepts["batches"] for c in b]
    A, B = load(c1, concepts), load(c2, concepts)
    for coder, codes in ((c1, A), (c2, B)):
        with open(os.path.join(HERE, f"codes-{coder}.tsv"), "w", newline="") as fh:
            w = csv.writer(fh, delimiter="\t"); w.writerow(["id", "name", "kind", "facet", "facet2", "conf", "note"])
            for c in sorted(items, key=lambda x: x["name"].lower()):
                x = codes[c["id"]]; w.writerow([c["id"], c["name"], c["kind"], x["facet"], x["facet2"], x["conf"], x["note"]])
    pa = [A[c["id"]]["facet"] for c in items]; pb = [B[c["id"]]["facet"] for c in items]
    agree = sum(x == y for x, y in zip(pa, pb)); n = len(items)
    with open(os.path.join(HERE, "merged.tsv"), "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t"); w.writerow(["id", "name", "kind", c1, c2, "decision"])
        for c in sorted(items, key=lambda x: x["name"].lower()):
            x, y = A[c["id"]]["facet"], B[c["id"]]["facet"]
            w.writerow([c["id"], c["name"], c["kind"], x, y, x if x == y else "contested:" + "|".join(sorted({x, y}))])
    out = [f"# Blind concept coding: agreement ({c1} vs {c2})", "",
           f"{n} lexicon concepts (688 skills, 15 abilities), coded from the frozen [concept guide](CONCEPT-GUIDE.md) in {len(concepts['batches'])} batches.", "",
           "| Measure | Agreement | Cohen's kappa |", "|---|---|---|",
           f"| Primary facet (9 values, including \"-\") | {agree}/{n} ({agree / n:.1%}) | {kappa(pa, pb):.3f} |"]
    up = lambda f: f not in ("PA", "-")
    ua, ub = [up(x) for x in pa], [up(x) for x in pb]
    out.append(f"| Facet beyond Pattern & Association, or not | {sum(x == y for x, y in zip(ua, ub))}/{n} ({sum(x == y for x, y in zip(ua, ub)) / n:.1%}) | {kappa(ua, ub):.3f} |")
    out += ["", "Per facet, primary or secondary (kappa for \"is the facet on the concept\"), and each coder's count:", "",
            f"| Facet | Kappa | {c1} | {c2} | Both |", "|---|---|---|---|---|"]
    for f in FACETS[:-1]:
        ha = [f in (A[c['id']]['facet'], A[c['id']]['facet2']) for c in items]; hb = [f in (B[c['id']]['facet'], B[c['id']]['facet2']) for c in items]
        k = kappa(ha, hb); out.append(f"| {NAMES[f]} | {'undefined (no concept coded)' if k != k else f'{k:.2f}'} | {sum(ha)} | {sum(hb)} | {sum(x and y for x, y in zip(ha, hb))} |")
    out += ["", "Primary facet counts:", "", f"| Facet | {c1} | {c2} | Agreed |", "|---|---|---|---|"]
    ca, cb = collections.Counter(pa), collections.Counter(pb); cg = collections.Counter(x for x, y in zip(pa, pb) if x == y)
    out += [f"| {NAMES[f]} | {ca[f]} | {cb[f]} | {cg[f]} |" for f in FACETS]
    pairs = collections.Counter(tuple(sorted((x, y))) for x, y in zip(pa, pb) if x != y)
    out += ["", "Most common disagreements (unordered pairs): " + "; ".join(f"{a}/{b} {k}" for (a, b), k in pairs.most_common(8)), ""]
    for coder, codes in ((c1, A), (c2, B)):
        by = collections.defaultdict(list)
        for c, x, y in zip(items, pa, pb): by[codes[c["id"]]["conf"]].append(x == y)
        out.append(f"Agreement by {coder}'s confidence: " + ", ".join(f"{k} {sum(v)}/{len(v)} ({sum(v) / len(v):.0%})" for k, v in sorted(by.items())))
    metas = [json.load(open(os.path.join(HERE, "replies", cd, f))) ["_meta"] for cd in (c1, c2) for f in sorted(os.listdir(os.path.join(HERE, "replies", cd)))]
    served = sorted({m for x in metas for m in x["served_models"]})
    tries = sum(len(x["attempts"]) for x in metas)
    out += ["", f"Calls: {len(metas)} batches, {tries} attempts; served by {', '.join(served)}; "
            f"notional cost ${sum((t.get('cost_usd_notional') or 0) for x in metas for t in x['attempts']):.2f} on a subscription plan.",
            "", "Both coders are Claude models, so this is an upper bound on agreement, not human reliability."]
    open(os.path.join(HERE, "agreement.md"), "w").write("\n".join(out) + "\n"); print("\n".join(out))


if __name__ == "__main__":
    main()
