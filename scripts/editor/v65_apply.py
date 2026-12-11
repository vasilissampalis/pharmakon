#!/usr/bin/env python3
"""v65_apply.py BATCH CHECKER_N [--dry] [--plain-only]

Apply a v65 checker's verdicts (data/verification/v65/BATCH/c<N>_out.json against c<N>_tasks.json):
- anchors (results): through scripts/apply_targeted.py, as a round-2 check (confirmed and corrected anchors become
  ai-checked by the checker; not-found anchors keep their status with a check note, for the writer and the editor);
- lines (fix: each named field replaced), rate (fix: the checker's text; reject: the line removed) and tf (fix: the
  checker's item; reject or weak: the card removed) into the writers' plain-lines files w<N>_simple.json.
Writes c<N>_applied.json: every change, for the writer's fix pass and the editor's sample. --dry changes nothing.
"""
import sys, json, subprocess, pathlib, os
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import v65_lib as L

a = sys.argv[1:]
if len(a) < 2: sys.exit(__doc__)
batch, cn = a[0], a[1]; dry = "--dry" in a; plain_only = "--plain-only" in a  # --plain-only: the anchors were applied already (a rerun after a stop)
os.chdir(L.ROOT)
D = pathlib.Path("data/verification/v65") / batch
T = json.load(open(D / f"c{cn}_tasks.json", encoding="utf-8"))
O = json.load(open(D / f"c{cn}_out.json", encoding="utf-8"))
log = {"anchors": [], "lines": [], "rate": [], "tf": []}

# anchors
tasks = [{k: v for k, v in x.items() if k not in ("packet", "packet_layout")} for x in T["anchors"]]
tp = D / f"c{cn}_anchor_tasks.json"; tp.write_text(json.dumps(tasks, ensure_ascii=False, indent=1), encoding="utf-8")
op = D / f"c{cn}_anchor_out.json"
op.write_text(json.dumps({"reader": O["reader"], "date": O["date"], "results": O.get("results", [])}, ensure_ascii=False, indent=1), encoding="utf-8")
for r in O.get("results", []):
    if r["verdict"] != "confirmed": log["anchors"].append(r)
cmd = ["true"] if plain_only else ["python3", "-I", "scripts/apply_targeted.py", str(tp), str(op), str(D / f"c{cn}_anchor_patch.json")] + ([] if dry else ["--apply"])
p = subprocess.run(cmd, capture_output=True, text=True); print(p.stdout[-1500:], p.stderr[-800:])
if p.returncode: sys.exit("apply_targeted failed: nothing else applied")

# plain layer
W = {}
def wfile(w):
    if w not in W: W[w] = json.load(open(D / f"w{w}_simple.json", encoding="utf-8"))
    return W[w]
owner = {}
for w in {x.get("writer") for x in T["tf"]} | {f.stem[1:].split("_")[0] for f in D.glob("w*_simple.json")}:
    if not w: continue
    for cid in wfile(w).get("claims", {}): owner[cid] = w
changed = set()   # (11 December 2026, h23) only the writers' files this checker changed are written back: the others may be open in a writer's fix pass
for r in O.get("lines", []):
    if r["verdict"] == "fix" and r.get("fields"):
        e = wfile(owner[r["id"]])["claims"][r["id"]]; changed.add(owner[r["id"]])
        for k, v in r["fields"].items(): log["lines"].append({"id": r["id"], "field": k, "old": e.get(k), "new": v, "reason": r.get("reason", "")}); e[k] = v
for r in O.get("rate", []):
    e = wfile(owner[r["id"]])["claims"][r["id"]]
    if r["verdict"] == "fix": log["rate"].append({"id": r["id"], "old": e.get("rate"), "new": r["text"]}); e["rate"] = r["text"]; changed.add(owner[r["id"]])
    elif r["verdict"] == "reject": log["rate"].append({"id": r["id"], "old": e.pop("rate", None), "new": None, "reason": r.get("reason", "")}); changed.add(owner[r["id"]])
Q = {x["n"]: x for x in T["tf"]}
for r in O.get("quiz", []):
    q = Q[r["n"]]; items = wfile(q["writer"])["tf"][q["page"]]
    j = next((i for i, x in enumerate(items) if x and x["claim"] == q["item"]["claim"] and x["statement"] == q["item"]["statement"]), None)
    if j is None: continue
    if r["verdict"] == "reject" or r.get("weak"):
        log["tf"].append({"n": r["n"], "page": q["page"], "removed": items[j]["statement"], "reason": r.get("reason", "")}); items[j] = None; changed.add(q["writer"])
    elif r["verdict"] == "fix" and r.get("item"):
        new = {"claim": q["item"]["claim"], **{k: r["item"][k] for k in ("statement", "answer", "why") if k in r["item"]}}
        log["tf"].append({"n": r["n"], "page": q["page"], "old": items[j], "new": new, "reason": r.get("reason", "")}); items[j] = new; changed.add(q["writer"])
for w, d in W.items():
    if w not in changed: continue
    for pg in d.get("tf", {}): d["tf"][pg] = [x for x in d["tf"][pg] if x]
    if not dry: (D / f"w{w}_simple.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
if not dry: (D / f"c{cn}_applied.json").write_text(json.dumps(log, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
cnt = lambda k, key="verdict": {v: sum(1 for r in O.get(k, []) if r[key] == v) for v in {r[key] for r in O.get(k, [])}}
print("anchors", cnt("results"), "| lines", cnt("lines"), "| rate", cnt("rate"), "| cards", cnt("quiz"),
      "| weak", sum(1 for r in O.get("quiz", []) if r.get("weak")))
