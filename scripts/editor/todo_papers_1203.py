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
# (19:44: "will you add ... the folders in which you want me to add each paper? this is necessary too") Each paper's folder under DrugEncyclopedia/PDFs/, as
# the earlier lists name them (scripts/compile_pdf_list.py): the folder of the question's drug (data/site/substances.json); for a drug the site has no page
# for, a new folder named after it; "General" where a question names no drug. A paper for several questions goes with its first one (an open question first).
import re
subs = json.load(open("data/site/substances.json", encoding="utf-8")); subs = subs if isinstance(subs, list) else list(subs.values())
FOLD = {x["slug"]: x["folder"] for x in subs if x.get("slug") and x.get("folder")}
ALIAS = {"lysergic acid diethylamide": "lsd", "3,4-methylenedioxymethamphetamine": "mdma", "ecstasy": "mdma", "marijuana": "cannabis", "tetrahydrocannabinol": "cannabis", "cannabinoids": "cannabis",
         "phencyclidine": "pcp", "dextromethorphan": "dxm", "gamma-hydroxybutyrate": "ghb-gbl", "ghb": "ghb-gbl", "gbl": "ghb-gbl", "diacetylmorphine": "heroin", "ethanol": "alcohol",
         "magic mushrooms": "psilocybin", "psilocin": "psilocybin", "ayahuasca": "dmt-ayahuasca", "dmt": "dmt-ayahuasca", "n,n-dimethyltryptamine": "dmt-ayahuasca", "nitrous oxide": "nitrous-oxide",
         "buprenorphine": "methadone-buprenorphine", "methadone": "methadone-buprenorphine", "fentanyl": "fentanyl-and-analogues", "oxycodone": "prescription-opioids", "opioids": "prescription-opioids",
         "mephedrone": "synthetic-cathinones", "cathinones": "synthetic-cathinones", "synthetic cannabinoids": "synthetic-cannabinoids", "spice": "synthetic-cannabinoids", "salvia": "salvia-divinorum",
         "salvinorin a": "salvia-divinorum", "poppers": "alkyl-nitrites-and-inhalants", "amphetamines": "amphetamine", "dextroamphetamine": "amphetamine", "crystal meth": "methamphetamine",
         "2c-b": "2c-x", "5-methoxy-n,n-dimethyltryptamine": "5-meo-dmt", "tobacco": "nicotine", "diazepam": "benzodiazepines", "alprazolam": "benzodiazepines", "benzodiazepine": "benzodiazepines"}
def folder_of(w, d):
    for slug in w.get("drugs") or []:
        if FOLD.get(slug): return FOLD[slug], False
    names = [n for g in (d.get("drugs_searched") or []) for n in g if isinstance(n, str) and n.strip()]
    for n in names:
        k = n.strip().lower(); slug = k.replace(" ", "-")
        if FOLD.get(slug): return FOLD[slug], False
        if FOLD.get(ALIAS.get(k, "")): return FOLD[ALIAS[k]], False
    if not names: return "General", False
    words = re.sub(r"[^A-Za-z0-9]+", "-", names[0].strip()).strip("-")
    return (words[:1].upper() + words[1:]) if words else "General", bool(words)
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
        e["qs"].append((0 if open_q else 1, rank, listed[wid]["q"], folder_of(listed[wid], d))); e["near"] = max(e["near"], w.get("near") or 0)
        if open_q: e["open"] += 1; e["best"] = min(e["best"], rank)
rows = []
for e in W.values():
    g = "A" if e["open"] and e["best"] == 0 else "B" if e["open"] else "C"
    first = sorted(e["qs"], key=lambda x: (x[0], x[1]))
    rows.append(dict({"g": g, "dir": first[0][3][0], "doi": e["doi"], "apa": e["apa"], "file": e["file"], "n": len(e["qs"]), "q": [x[2] for x in first[:3]], "near": round(e["near"], 2)}, **({"new": 1} if first[0][3][1] else {})))
rows.sort(key=lambda r: ("ABC".index(r["g"]), r["dir"].lstrip("_").lower(), -r["n"], -r["near"], r["apa"]))
with open(out / "papers.json", "w", encoding="utf-8") as fh:
    fh.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n")
summary = {"made": "2026-12-03", "questions_listed": len(listed), "questions_with_no_answer_shown": sum(1 for i in listed if (st.get(i) or {}).get("status") != "published"),
           "papers": len(rows), "A": sum(r["g"] == "A" for r in rows), "B": sum(r["g"] == "B" for r in rows), "C": sum(r["g"] == "C" for r in rows),
           "folders": len({r["dir"] for r in rows}), "new_folders": sorted({r["dir"] for r in rows if r.get("new")})}
json.dump(summary, open("data/verification/papers-2026-12-03/summary.json", "w", encoding="utf-8"), indent=1)
print(json.dumps(summary))
