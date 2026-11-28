"""Build the facet map: posting phrases, the O*NET crosswalk and the lexicon layer.

Maintainer script. It reads private inputs (coded round-1 lines, the posting snapshot) and
writes only public outputs: phrase patterns, counts, and facet labels. No posting text,
employer name or coder note is written.

  python3 build_facet_map.py --pilot <listings-pilot> --joined <joined.jsonl> --lexicon <lexicon checkout>
"""
import argparse, collections, csv, glob, json, os, re, subprocess, sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
FACETS = {"PA": "Pattern & Association", "ES": "Embodied & Sensorimotor", "SP": "Social & Personal",
          "MS": "Metacognitive & Supervisory", "CC": "Causal & Counterfactual", "CD": "Collective & Distributed",
          "EW": "Existential & Wisdom", "NH": "No clean home"}
VERSION = "0.2.0"
CODERS = ("sonnet-5-5", "opus-5-5")  # blind concept coders (lexicon-coding/)

# Phrases added after the cue screen, from the plain-language examples in the kit README (2026-11-27).
EXTRA = {"CC": [r"\binvestigat(e|ing) why\b", r"\bwhy (the |a )?(failure|defect|fault|issue|problem|incident)s? (recurs?|occurs?|escapes?|happens?)"],
         "MS": [r"\bbefore (it|they) (ships?|goes? (out|live)|is released|are released)"]}
AI_REVIEW_GLOSS = ["review/check/verify/validate/evaluate/audit … AI/model/LLM/machine/generated … output/response/result/content/draft",
                   "AI/LLM/model-generated … review/check/verify/validate", "human in the loop (not after 'no')", "when it/AI/the model defers"]
BE_HINT = re.compile(r"empath|compassion|integrity|great listener|judge?ment", re.I)
KNOW_HINT = re.compile(r"licen|board|bar\b|metrology|CMM|tools", re.I)


def gloss(p):
    if p in GLOSS_OVERRIDE: return GLOSS_OVERRIDE[p]
    s = p.replace(r"\b", "").replace("[- ]", " ").replace("[cs]", "c").replace(r"\d", "N").replace(".", "'").replace(" ?", " ")
    s = re.sub(r"\((\w{1,4})(\|\w{1,4})*\)\?", "", s)          # drop optional word endings: (s)? (ing)? (e|ing)?
    s = re.sub(r"(\w)\?", r"(\1)", s)                           # reviews? -> review(s)
    s = re.sub(r"(\w+)\(([\w|]+)\)(?![?(])", lambda m: "/".join(m.group(1) + x for x in m.group(2).split("|")), s)  # verif(y|ication)
    s = re.sub(r"\(([^()]*)\)\?", lambda m: "[" + m.group(1).strip().replace(" |", "|").replace("|", "/") + "]"
               + (" " if m.group(1).endswith(" ") else ""), s)  # optional words
    s = re.sub(r"\(([^()]*)\)", lambda m: m.group(1).replace("|", "/"), s)
    return re.sub(r"\s+", " ", s.replace("|", " / ")).strip()


GLOSS_OVERRIDE = {
    r"\b(defin|set)(e|ing|s)? (the )?(product )?(strategy|vision|direction|priorities|success)": "define/set [the] [product] strategy/vision/direction/priorities/success",
    r"\bhypothes[ie]s": "hypothesis/hypotheses",
    r"\bown(s|ing)? (the )?(full |end[- ]to[- ]end )?(decision|outcome|results?|roadmap|strategy|lifecycle|sales cycle|product)": "own [the] [full/end-to-end] decision/outcome/result(s)/roadmap/strategy/lifecycle/sales cycle/product",
    r"\bensur(e|ing) (all |the )?(accuracy|compliance|quality|adherence)": "ensure [all/the] accuracy/compliance/quality/adherence",
    r"\bmak(e|ing) (the |tough |strategic )?(calls?|decisions)\b": "make [the/tough/strategic] call(s)/decisions",
    r"\b(design|run)(ning)? experiments": "design/run experiments",
    r"\b(unrestricted|active|state|professional) licen[cs]e": "unrestricted/active/state/professional licence",
    r"\bphysical(ly)? (demanding|ability|exam)": "physically demanding / physical ability / physical exam",
    r"\breplicat(e|ing) (the )?(customer )?(issue|problem|bug)": "replicate [the] [customer] issue/problem/bug",
}


def load_cues(pilot):
    sys.path.insert(0, os.path.join(pilot, "scripts"))
    import screen  # the pilot's cue screen; single source of the patterns
    out = []
    for f, rx in screen.CUES.items():
        for alt in _split_top(rx.pattern):
            out.append((f, alt, "cue screen v1 (2026-11-21)"))
    for f, alts in EXTRA.items():
        out += [(f, a, "README examples (2026-11-27)") for a in alts]
    ai = _split_top(screen.AI_REVIEW.pattern)
    return out, ai, screen


def _split_top(pattern):
    """Split a combined regex at top-level '|' only (C() joined its arguments with '|')."""
    parts, depth, cur = [], 0, ""
    for ch in pattern:
        if ch == "(": depth += 1
        elif ch == ")": depth -= 1
        if ch == "|" and depth == 0: parts.append(cur); cur = ""
        else: cur += ch
    return parts + [cur]


def round1(pilot):
    sample = json.load(open(os.path.join(pilot, "data", "sample.json")))
    coders = {}
    for tag, fn in [("first_coder", "codes.tsv"), ("sonnet", "codes-sonnet.tsv"), ("opus_blind", "codes-opus-blind.tsv")]:
        coders[tag] = {r["item"]: r for r in csv.DictReader(open(os.path.join(pilot, "data", fn)), delimiter="\t")}
    lines = []
    for i, p in enumerate(sample, 1):
        for j, t in enumerate(p["items"], 1):
            item = f"L{i:02d}-{j:02d}"
            has = {c: {rows[item]["facet"], rows[item]["facet2"]} - {"", "-"} if rows[item]["mode"] != "OUT" else set()
                   for c, rows in coders.items()}
            lines.append((t, has))
    return lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pilot", required=True); ap.add_argument("--joined", required=True); ap.add_argument("--lexicon", required=True)
    a = ap.parse_args()
    cues, ai_alts, screen = load_cues(a.pilot)
    entries = []
    for n, (f, pat, src) in enumerate(cues):
        mode = "BE" if BE_HINT.search(pat) else "KNOW" if KNOW_HINT.search(pat) else None
        entries.append({"id": f"{f}-{sum(e['facet'] == f for e in entries) + 1:03d}", "facet": f, "phrase": gloss(pat),
                        "pattern": pat, "mode_hint": mode, "source": src, "tags": []})
    for k, (pat, g) in enumerate(zip(ai_alts, AI_REVIEW_GLOSS), 1):
        entries.append({"id": f"MS-AI-{k:02d}", "facet": "MS", "phrase": g, "pattern": pat, "mode_hint": None,
                        "source": "cue screen v1 (2026-11-21), machine-output review", "tags": ["checks-machine-output"]})
    rx = {e["id"]: re.compile(e["pattern"], re.I) for e in entries}

    # Evidence 1: the 240 round-1 lines, three coders (in sample: the cues were written with these lines in view).
    r1 = round1(a.pilot)
    for e in entries:
        hit = [has for t, has in r1 if rx[e["id"]].search(t)]
        c = {k: sum(e["facet"] in h[k] for h in hit) for k in ("first_coder", "sonnet", "opus_blind")}
        allc = sum(all(e["facet"] in h[k] for k in h) for h in hit)
        n = len(hit)
        e["evidence"] = {"round1_lines_matched": n, "round1_facet_given_by": c, "round1_all_three_agree": allc}
        e["status"] = "untested" if n < 2 else "supported" if allc / n >= 2 / 3 else "contested"

    # Evidence 2: coverage in the 2026-11-11 snapshot (duty lines found by the pilot's section parser).
    from listing_sections import sections
    fac_rx = {f: re.compile("|".join(f"(?:{e['pattern']})" for e in entries if e["facet"] == f), re.I) for f in FACETS if f not in ("PA", "NH")}
    post_hits = collections.Counter(); fac_posts = collections.Counter(); kdist = collections.Counter()
    n_post = n_lines = lines_hit = 0
    for raw in open(a.joined):
        d = json.loads(raw)
        lines = [b for k, b in sections(d["blocks"]) if k == "B"]
        if not lines: continue
        n_post += 1; n_lines += len(lines); got_f = set(); got_e = set()
        for ln in lines:
            fs = {f for f, r in fac_rx.items() if r.search(ln)}
            if fs: lines_hit += 1
            got_f |= fs
            for e in entries:
                if e["facet"] in fs and e["id"] not in got_e and rx[e["id"]].search(ln): got_e.add(e["id"])
        for f in got_f: fac_posts[f] += 1
        for eid in got_e: post_hits[eid] += 1
        kdist[len(got_f)] += 1
    for e in entries:
        e["evidence"]["snapshot_postings_matched"] = post_hits[e["id"]]

    today = date.today().isoformat()
    lex_commit = subprocess.run(["git", "-C", a.lexicon, "rev-parse", "--short=8", "HEAD"], capture_output=True, text=True).stdout.strip() or "unknown"
    merged = os.path.join(HERE, "lexicon-coding", "merged.tsv")
    coded = {r["id"]: r for r in csv.DictReader(open(merged), delimiter="\t")} if os.path.exists(merged) else {}
    meta = {"name": "Irreducibly Human facet map: posting phrases", "version": VERSION, "built": today,
            "licence": "CC BY 4.0 (data); patterns and scripts MIT", "facets": FACETS,
            "how_a_line_is_mapped": [
                "A line takes the facet of every phrase pattern it matches (case-insensitive regular expressions).",
                "A job line that matches no pattern is Pattern & Association by default (coder guide, rule 2). Lines about pay, benefits or legal notices should be removed first.",
                "A posting's facet profile is the set of facets on its lines; a single matching line is enough to place a posting on a facet."],
            "status_rule": "untested: matched fewer than 2 round-1 lines; supported: on at least 2/3 of its matched round-1 lines all three coders gave the line this facet; contested: otherwise. Round-1 evidence is in-sample (the cues were written with those lines in view), so it is an upper bound.",
            "snapshot": {"date": "2026-11-11", "postings_with_duty_lines": n_post, "duty_lines": n_lines,
                         "lines_matching_any_phrase": lines_hit,
                         "postings_with_facet": {f: fac_posts[f] for f in fac_rx},
                         "postings_by_number_of_non_PA_facets": {str(k): kdist[k] for k in sorted(kdist)}}}
    json.dump({**meta, "phrases": entries}, open(os.path.join(HERE, "phrases.json"), "w"), indent=1, ensure_ascii=False)

    # O*NET crosswalk and lexicon layer.
    abil = list(csv.DictReader(open(os.path.join(HERE, "sources", "onet-abilities-crosswalk.tsv")), delimiter="\t"))
    skil = list(csv.DictReader(open(os.path.join(HERE, "sources", "onet-skills-crosswalk.tsv")), delimiter="\t"))
    know = json.load(open(os.path.join(a.lexicon, "onet-knowledge", "onet-knowledge.json")))["knowledge"]
    onet = {"name": "Irreducibly Human facet map: O*NET crosswalk", "version": VERSION, "built": today,
            "attribution": "Element ids and names from the O*NET 30.2 database, USDOL/ETA, CC BY 4.0 (https://www.onetcenter.org/license_db.html). Facet assignments are this project's and are not endorsed by USDOL/ETA.",
            "abilities": [{"element_id": r["element_id"], "name": r["ability"], "category": r["category"],
                           **_facet(r["facet"]), "basis": "author crosswalk (Nik Bear Brown, draft 2026-11-21)", "note": r["note"]} for r in abil],
            "skills": [{"element_id": r["element_id"], "name": r["skill"], "category": r["category"], **_facet(r["facet"]),
                        "basis": "author crosswalk (proxy)" if r["basis"].startswith("author") else "proposed (Claude Opus 5.5, 2026-11-27; to contest)",
                        "note": r["note"]} for r in skil],
            "knowledge": [{"element_id": k["element_id"], "name": k["name"], "facet": "PA", "candidates": [],
                           "basis": "coder guide: knowing a domain is Pattern & Association", "note": ""} for k in know]}
    json.dump(onet, open(os.path.join(HERE, "onet-crosswalk.json"), "w"), indent=1, ensure_ascii=False)

    by_elem = {x["element_id"]: x for grp in ("abilities", "skills", "knowledge") for x in onet[grp]}
    LIC = re.compile(r"licen[cs]|licensure|registered nurse|nurse practitioner|bar admission|admitted to the bar|board[- ]certif|\bDEA\b|certified public accountant|\bCPA\b", re.I)
    VEHICLE = re.compile(r"driv(er|ing)'?s? licen|commercial driver|boating|taxi|chauffeur|pilot licen", re.I)
    NOT_LIC = re.compile(r"computer driving licence", re.I)
    KIND_PA = {"tool", "platform", "library", "programming-language", "framework", "markup-language", "modeling-language",
               "style-language", "standard", "method", "knowledge", "human-language"}
    lex = []
    for fn in sorted(glob.glob(os.path.join(a.lexicon, "entries", "*.json"))):
        d = json.load(open(fn)); kind = d.get("kind")
        elem = next((i["code"] for i in d.get("identifiers", []) or [] if i.get("scheme") == "onet-element"), None)
        if elem in by_elem:
            x = by_elem[elem]; rec = {"facet": x["facet"], "candidates": x["candidates"], "basis": "O*NET crosswalk: " + x["basis"]}
        elif kind == "credential":
            name = d.get("preferred_name", "")
            if NOT_LIC.search(name):
                rec = {"facet": "PA", "candidates": [], "basis": "coder guide rule 6: a vendor or course certification is KNOW + PA"}
            elif VEHICLE.search(name):
                rec = {"facet": "ES", "candidates": [], "basis": "a licence to operate a vehicle or vessel: operating equipment is Embodied & Sensorimotor"}
            elif LIC.search(name) and not NOT_LIC.search(name):
                rec = {"facet": "EW", "candidates": [], "basis": "coder guide rule 6: a professional licence is an accountability marker (KNOW + EW)"}
            else:
                rec = {"facet": "PA", "candidates": [], "basis": "coder guide rule 6: a vendor or course certification is KNOW + PA"}
        elif kind in KIND_PA:
            rec = {"facet": "PA", "candidates": [], "basis": f"coder guide: knowing a {kind.replace('-', ' ')} is Pattern & Association"}
        elif d["id"] in coded:
            x = coded[d["id"]]
            if x["decision"].startswith("contested:"):
                rec = {"facet": "contested", "candidates": x["decision"].split(":", 1)[1].split("|"),
                       "basis": f"blind coding: the two coders disagree ({CODERS[0]} {x[CODERS[0]]}, {CODERS[1]} {x[CODERS[1]]})"}
            else:
                rec = {"facet": x["decision"], "candidates": [], "basis": f"blind coding: {CODERS[0]} and {CODERS[1]} agree (concept guide v1)"}
        else:
            rec = {"facet": None, "candidates": [], "basis": "not yet mapped: needs independent coding"}
        lex.append({"id": d["id"], "preferred_name": d.get("preferred_name"), "kind": kind, "onet_element": elem, **rec})
    cnt = collections.Counter((r["kind"], r["facet"]) for r in lex)
    json.dump({"name": "Irreducibly Human facet map: lexicon layer", "version": VERSION, "built": today,
               "source": "Irreducibly Human Work Lexicon, https://github.com/nikbearbrown/irreducibly-human-work-lexicon",
               "lexicon_commit": lex_commit,
               "note": "facet '-' means the coders agreed the concept names no act a facet carries; 'contested' lists both coders' facets",
               "attribution": onet["attribution"], "entries": lex}, open(os.path.join(HERE, "lexicon-facets.json"), "w"), indent=1, ensure_ascii=False)

    # Summary for the README and the paper.
    st = collections.Counter((e["facet"], e["status"]) for e in entries)
    out = [f"# Facet map summary (built {today}, version {VERSION})", "",
           "## Posting phrases", "", "| Facet | Phrases | Supported | Contested | Untested | Postings matched (of {:,}) |".format(n_post), "|---|---|---|---|---|---|"]
    for f in [f for f in FACETS if f not in ("PA", "NH")]:
        k = sum(e["facet"] == f for e in entries)
        out.append(f"| {FACETS[f]} | {k} | {st[(f, 'supported')]} | {st[(f, 'contested')]} | {st[(f, 'untested')]} | {fac_posts[f]:,} ({fac_posts[f] / n_post:.0%}) |")
    out += ["", f"Duty lines: {n_lines:,}; lines matching at least one phrase: {lines_hit:,} ({lines_hit / n_lines:.0%}).", "",
            "Postings by number of facets other than Pattern & Association found by phrases:", "",
            "| Facets | Postings | Share |", "|---|---|---|"]
    out += [f"| {k} | {kdist[k]:,} | {kdist[k] / n_post:.1%} |" for k in sorted(kdist)]
    out += ["", f"## Lexicon layer (lexicon commit {lex_commit})", "", "| Kind | Entries | PA | ES | SP | MS | CC | CD | EW | NH | No facet | Contested | Not yet mapped |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for kind in sorted({r["kind"] for r in lex}, key=lambda k: -sum(r["kind"] == k for r in lex)):
        rs = [r for r in lex if r["kind"] == kind]; c = collections.Counter(r["facet"] for r in rs)
        out.append(f"| {kind} | {len(rs)} | " + " | ".join(str(c[f]) for f in ("PA", "ES", "SP", "MS", "CC", "CD", "EW", "NH", "-")) + f" | {c['contested']} | {c[None]} |")
    open(os.path.join(HERE, "summary.md"), "w").write("\n".join(out) + "\n")
    print("\n".join(out))


def _facet(f):
    if f.startswith("contested:"):
        return {"facet": "contested", "candidates": f.split(":", 1)[1].split("|")}
    return {"facet": f, "candidates": []}


if __name__ == "__main__":
    main()
