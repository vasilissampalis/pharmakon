"""todo_papers_1203.py OUTDIR: every paper the machine lane wants and cannot read, as one list for the senior author (3 December 2026, 18:18: "give me the
references of all papers you need to perfectly enrichen the website and answer all users' questions in forums").

Reads the finder's own records (data/auto/papers/w_*.json, "wanted": reviews whose full text is not open, each with its APA 7 reference made from Crossref's
record by scripts/auto/papers.py, never typed by hand) for every listed question (data/site/wanted.json, data/auto/wanted-auto.json: our own wordings) and
the lane's state (which questions have an answer shown). Writes OUTDIR/papers.json (one array, a record a line) and data/verification/papers-2026-12-03/
summary.json. Three groups: A the nearest review for a question with no answer shown; B more reviews for such questions; C reviews for questions already
answered. No PDF and no paper's text is read or written here."""
import glob, json, os, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]; os.chdir(ROOT)
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
st = json.load(open("data/auto/lane/state.json", encoding="utf-8"))["items"]
listed = {}
for f in ("data/site/wanted.json", "data/auto/wanted-auto.json"):
    for w in json.load(open(f, encoding="utf-8"))["items"]: listed[w["id"]] = w
W = {}
for f in sorted(glob.glob("data/auto/papers/w_*.json")):
    try: d = json.load(open(f, encoding="utf-8"))
    except Exception: continue
    wid = d.get("id")
    if wid not in listed: continue
    open_q = (st.get(wid) or {}).get("status") != "published"
    for rank, w in enumerate(sorted(d.get("wanted") or [], key=lambda w: -(w.get("near") or 0))):
        k = (w.get("doi") or "").lower()
        if not k or not w.get("apa") or not w.get("file"): continue
        e = W.setdefault(k, {"doi": w["doi"], "apa": w["apa"], "file": w["file"], "qs": [], "best": 9, "open": 0, "near": 0})
        e["qs"].append((0 if open_q else 1, rank, listed[wid]["q"])); e["near"] = max(e["near"], w.get("near") or 0)
        if open_q: e["open"] += 1; e["best"] = min(e["best"], rank)
rows = []
for e in W.values():
    g = "A" if e["open"] and e["best"] == 0 else "B" if e["open"] else "C"
    rows.append({"g": g, "doi": e["doi"], "apa": e["apa"], "file": e["file"], "n": len(e["qs"]), "q": [q for _, _, q in sorted(e["qs"])[:3]], "near": round(e["near"], 2)})
rows.sort(key=lambda r: ("ABC".index(r["g"]), -r["n"], -r["near"], r["apa"]))
with open(out / "papers.json", "w", encoding="utf-8") as fh:
    fh.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n")
summary = {"made": "2026-12-03", "questions_listed": len(listed), "questions_with_no_answer_shown": sum(1 for i in listed if (st.get(i) or {}).get("status") != "published"),
           "papers": len(rows), "A": sum(r["g"] == "A" for r in rows), "B": sum(r["g"] == "B" for r in rows), "C": sum(r["g"] == "C" for r in rows)}
json.dump(summary, open("data/verification/papers-2026-12-03/summary.json", "w", encoding="utf-8"), indent=1)
print(json.dumps(summary))
