"""Code the unmapped lexicon concepts with headless Claude Code (`claude -p`) on a Claude plan (no API key).

One call per batch of 25 concepts: no tools, settings, MCP servers, memory or session, run from an empty
folder. The reply must match schema/reply.schema.json and code every concept in the batch exactly once;
a reply that fails gets one retry with its errors. Finished batches are skipped, so a rerun resumes.

  python3 code_concepts.py --coder sonnet-5-5 --model claude-sonnet-5-5 [--effort high] [--workers 2] [--only 1]
"""
import argparse, glob, json, os, re, shutil, subprocess, tempfile, time
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA = json.load(open(os.path.join(HERE, "schema", "reply.schema.json")))
FACETS = {"PA", "ES", "SP", "MS", "CC", "CD", "EW", "NH"}
LIMIT = re.compile(r"usage limit|limit reached|rate.?limit|weekly limit|out of (usage|credits)|429|hit your .{0,20}limit|5-hour limit|exceeded", re.I)
KEEP_ENV = ("HOME", "PATH", "USER", "LOGNAME", "SHELL", "LANG", "LC_ALL", "TMPDIR", "TERM")


class LimitReached(Exception):
    pass


def claude_bin():
    if os.environ.get("CLAUDE_BIN"): return os.environ["CLAUDE_BIN"]
    found = glob.glob(os.path.expanduser("~/Library/Application Support/Claude/claude-code/*/*/claude.app/Contents/MacOS/claude"))
    key = lambda p: [int(x) for x in re.findall(r"claude-code/([\d.]+)/", p)[0].split(".")]
    return sorted(found, key=key)[-1] if found else shutil.which("claude")


def render(batch):
    guide = open(os.path.join(HERE, "CONCEPT-GUIDE.md")).read().strip()
    lines = "\n".join(f"- id: {c['id']}; name: {c['name']}; kind: {c['kind']}; definition: {c['definition']}" for c in batch)
    return open(os.path.join(HERE, "prompts", "task_template.txt")).read().replace("{guide}", guide).replace("{concepts}", lines)


def check(codes, batch):
    want = [c["id"] for c in batch]; got = [c.get("id") for c in codes]; err = []
    if sorted(got) != sorted(want) or len(got) != len(set(got)):
        err.append(f"code every id exactly once; missing {sorted(set(want) - set(got))[:5]}, extra {sorted(set(got) - set(want))[:5]}")
    for c in codes:
        if c.get("facet") == "-" and c.get("facet2"): err.append(f"{c['id']}: facet2 must be blank when facet is '-'")
        if c.get("facet2") and c.get("facet2") == c.get("facet"): err.append(f"{c['id']}: facet2 repeats facet")
    return err


def ask(model, effort, prompt, cwd):
    cmd = [claude_bin(), "-p", "--model", model, "--effort", effort, "--setting-sources", "", "--strict-mcp-config",
           "--disable-slash-commands", "--system-prompt", open(os.path.join(HERE, "prompts", "system.txt")).read().strip(),
           "--tools", "", "--no-session-persistence", "--output-format", "json", "--json-schema", json.dumps(SCHEMA)]
    env = {k: v for k, v in os.environ.items() if k in KEEP_ENV}
    for tries in range(3):
        t0 = time.time()
        p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, cwd=cwd, env=env, timeout=1800)
        try: out = json.loads(p.stdout)
        except json.JSONDecodeError: out = {"is_error": True, "result": (p.stdout or p.stderr or "no output")[-2000:]}
        usage = {"seconds": round(time.time() - t0, 1), "served_models": sorted(out.get("modelUsage") or {}), "cost_usd_notional": out.get("total_cost_usd")}
        text = str(out.get("result") or "")
        if LIMIT.search(text) and (out.get("is_error") or out.get("structured_output") is None): raise LimitReached(text[:300])
        if not out.get("is_error"): return out.get("structured_output"), text, usage
        time.sleep(20 * (tries + 1))
    return None, text, usage


def code_batch(a, n, batch, cwd):
    path = os.path.join(HERE, "replies", a.coder, f"batch-{n:02d}.json")
    if os.path.exists(path): return n, "skipped (done)"
    base = render(batch); prompt = base; attempts = []
    for k in (1, 2):
        data, text, usage = ask(a.model, a.effort, prompt, cwd)
        codes = (data or {}).get("codes", [])
        errors = check(codes, batch) if data else ["no structured output: " + text[:200]]
        attempts.append({"attempt": k, "errors": errors, **usage})
        if not errors: break
        prompt = base + "\n\n# Your previous reply had these problems; fix them\n\n" + "\n".join(errors)
    served = sorted({m for x in attempts for m in x["served_models"]})
    json.dump({"batch": n, "codes": codes, "_meta": {"model": a.model, "served_models": served, "effort": a.effort,
               "attempts": attempts, "unresolved_errors": errors}}, open(path, "w"), indent=1, ensure_ascii=False)
    return n, ("ok" if not errors else "FAILED: " + "; ".join(errors)[:160]) + f" ({len(attempts)} attempt(s), served by {', '.join(served)})"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--coder", required=True); ap.add_argument("--model", required=True)
    ap.add_argument("--effort", default="high"); ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--only", type=int, help="code just this batch number (a test run)")
    a = ap.parse_args()
    os.makedirs(os.path.join(HERE, "replies", a.coder), exist_ok=True)
    batches = json.load(open(os.path.join(HERE, "concepts.json")))["batches"]
    todo = [(n, b) for n, b in enumerate(batches, 1) if a.only in (None, n)]
    with tempfile.TemporaryDirectory() as cwd, ThreadPoolExecutor(a.workers) as ex:
        for f in [ex.submit(code_batch, a, n, b, cwd) for n, b in todo]:
            try: n, status = f.result(); print(a.coder, f"batch {n:02d}", status, flush=True)
            except LimitReached as e: print("STOPPED at the usage limit; rerun later to resume:", e, flush=True)


if __name__ == "__main__":
    main()
