"""Map job-posting lines to the seven Irreducibly Human facets with the phrase map.

  python3 map_facets.py posting.txt          # one duty or requirement line per text line
  python3 map_facets.py posting.txt --json   # machine-readable output

Each line takes the facet of every phrase it matches. A line that matches none is Pattern &
Association by default (coder guide, rule 2). Remove pay, benefits and legal lines first.
A posting is placed on a facet as soon as one of its lines carries it.
Standard library only.
"""
import argparse, collections, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load(path=os.path.join(HERE, "phrases.json")):
    d = json.load(open(path))
    return d, [(e, re.compile(e["pattern"], re.I)) for e in d["phrases"]]


def map_lines(lines, phrases):
    out = []
    for text in lines:
        hits = [e for e, rx in phrases if rx.search(text)]
        facets = sorted({e["facet"] for e in hits}) or ["PA"]
        out.append({"line": text, "facets": facets, "default": not hits,
                    "phrases": [{"id": e["id"], "facet": e["facet"], "phrase": e["phrase"], "status": e["status"]} for e in hits]})
    return out


def profile(mapped):
    c = collections.Counter(f for m in mapped for f in m["facets"])
    return {"lines": len(mapped), "facets": sorted(c), "lines_per_facet": dict(sorted(c.items())),
            "default_PA_lines": sum(m["default"] for m in mapped)}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", help="text file, one line per duty or requirement; '-' for stdin")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    meta, phrases = load()
    src = sys.stdin if a.file == "-" else open(a.file, encoding="utf-8")
    lines = [l.strip() for l in src if l.strip()]
    mapped = map_lines(lines, phrases); prof = profile(mapped)
    if a.json:
        print(json.dumps({"map_version": meta["version"], "profile": prof, "lines": mapped}, indent=1, ensure_ascii=False)); return
    names = meta["facets"]
    for m in mapped:
        tag = "PA (default)" if m["default"] else ", ".join(m["facets"])
        why = "" if m["default"] else "  <- " + "; ".join(f"{p['phrase']} [{p['id']}]" for p in m["phrases"])
        print(f"{tag:<14} {m['line']}{why}")
    print(f"\nFacets on this posting: " + ", ".join(f"{names[f]} ({n} line{'s' * (n != 1)})" for f, n in prof["lines_per_facet"].items()))


if __name__ == "__main__":
    main()
