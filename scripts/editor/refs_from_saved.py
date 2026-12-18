"""refs_from_saved.py DIR/FILE.pdf ... [--dry]: reference records for papers the senior author saved from the papers page.

Each argument is a PDF as it lies in his folder DrugEncyclopedia/PDFs/ (for example "PCP/morgan_1980_02791072_1980_10471426.pdf").
Its DOI comes from the papers page's list (data/verification/papers-2026-12-03/papers.json, by folder and file name); its
metadata from Crossref's record as scripts/auto/papers.py fetched it (data/auto/papers/crossref-*.json): never typed here.
The compact record goes into data/access/crossref-cache.jsonl when it is not there, then scripts/build_references.py makes
the record (APA from Crossref, retraction check), filed by the folder (FILE_OF), under the lookup's id or, where that id is
taken, the next free one (_2010b, _2010c ...). Afterwards each new record names its route and the lookup file it came from.
Prints, per paper, the id given and where it went. Nothing is written with --dry.
"""
import glob, json, os, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]; os.chdir(ROOT)
PAPERS = ROOT / "data" / "verification" / "papers-2026-12-03" / "papers.json"
CACHE = ROOT / "data" / "access" / "crossref-cache.jsonl"
FILE_OF = {"5-MeO-DMT": "psychedelics", "DMT-Ayahuasca": "psychedelics", "LSD": "psychedelics", "Mescaline": "psychedelics",
           "Psilocybin": "psychedelics", "Psychedelics": "psychedelics", "MDMA": "mdma", "Cannabis": "cannabis", "Cocaine": "cocaine",
           "Methamphetamine": "methamphetamine", "Ketamine": "ketamine", "Nicotine": "nicotine", "Alcohol": "alcohol",
           "General": "society", "_Cross-cutting": "general-facts", "Heroin": "general-facts"}   # anything else: other-drugs


def site_id(lk):
    """The site's id for a paper: the first author's family name as the site writes ids (lower case, accents dropped, a space or a
    hyphen as "-": "dos Santos" dos-santos, "Agin-Liebes" agin-liebes, as van-amsterdam and lopez-quintero), then the year of
    the lookup's id. Falls back to the lookup's id."""
    import re, unicodedata
    try:
        fam = lk["crossref"]["au"][0][0]; year = lk["id"].rsplit("_", 1)[1]
    except Exception:
        return lk["id"]
    s = unicodedata.normalize("NFKD", fam).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"['’`.]", "", s); s = re.sub(r"[\s\-‐‑]+", "-", s).strip("-"); s = re.sub(r"[^a-z-]", "", s)
    return (s + "_" + year) if s and re.fullmatch(r"\d{4}[a-z]?", year) else lk["id"]


def main(argv):
    dry = "--dry" in argv; want = [a for a in argv if not a.startswith("--")]
    rows = {r["dir"] + "/" + r["file"]: r for f in (PAPERS, PAPERS.parents[1] / "papers-2026-12-09" / "papers.json", PAPERS.parents[1] / "papers-2026-12-10" / "papers.json", PAPERS.parents[1] / "papers-2026-12-10b" / "papers.json", PAPERS.parents[1] / "papers-2026-12-11" / "papers.json", PAPERS.parents[1] / "papers-2026-12-17" / "papers.json", PAPERS.parents[1] / "papers-2026-12-17b" / "papers.json", PAPERS.parents[1] / "papers-2026-12-18" / "papers.json", PAPERS.parents[1] / "papers-2026-12-18b" / "papers.json", PAPERS.parents[1] / "papers-2026-12-18c" / "papers.json", PAPERS.parents[1] / "papers-2026-12-18d" / "papers.json", PAPERS.parents[1] / "papers-2026-12-18e" / "papers.json", PAPERS.parents[1] / "papers-2026-12-18f" / "papers.json", PAPERS.parents[1] / "papers-2026-12-18g" / "papers.json", PAPERS.parents[1] / "papers-2026-12-18h" / "papers.json", PAPERS.parents[1] / "papers-2026-12-18i" / "papers.json", PAPERS.parents[1] / "papers-2026-12-18j" / "papers.json") if f.exists()
            for r in json.load(open(f, encoding="utf-8"))}
    look = {}
    for f in sorted(glob.glob(str(ROOT / "data" / "auto" / "papers" / "crossref-*.json"))):
        for r in json.load(open(f, encoding="utf-8")).get("results") or []:
            if r.get("ok") and r.get("crossref"): look[r["doi"].lower()] = (r, "data/auto/papers/" + os.path.basename(f))
    ids = {r["id"] for f in glob.glob(str(ROOT / "data" / "references" / "*.json")) for r in json.load(open(f, encoding="utf-8"))}
    dois = {(r.get("DOI") or "").lower(): r["id"] for f in glob.glob(str(ROOT / "data" / "references" / "*.json")) for r in json.load(open(f, encoding="utf-8"))}
    cached = set()
    for line in open(CACHE, encoding="utf-8"):
        line = line.strip()
        if line:
            try: cached.add(json.loads(line)["DOI"].lower())
            except Exception: pass
    plan, add_cache = [], []
    for path in want:
        r = rows.get(path)
        if not r: print("!! not on the papers page:", path); continue
        doi = r["doi"].lower()
        if doi in dois: print("-- already held as", dois[doi] + ":", path); continue
        if doi not in look: print("!! no Crossref record fetched for", doi, "(", path, ")"); continue
        lk, src = look[doi]
        base = site_id(lk); rid = base
        for s in "bcdefghij":
            if rid not in ids: break
            rid = base + s
        ids.add(rid)
        sub = FILE_OF.get(path.split("/")[0], "other-drugs")
        plan.append((sub, rid, lk["crossref"]["DOI"], "PDFs/" + path, src))
        if doi not in cached: add_cache.append(lk["crossref"]); cached.add(doi)
    for p in plan: print(f"{p[1]:24s} {p[0]:16s} {p[2]}  {p[3]}")
    if dry or not plan: return 0
    with open(CACHE, "a", encoding="utf-8") as f:
        for c in add_cache: f.write(json.dumps({k: v for k, v in c.items() if k != "_via"}, ensure_ascii=False) + "\n")
    args = [f"{sub}:{rid}={doi}@pdf:{pdf}" for sub, rid, doi, pdf, _ in plan]
    out = subprocess.run([sys.executable, "-I", "scripts/build_references.py", *args], capture_output=True, text=True)
    print(out.stdout[-3000:], out.stderr[-2000:])
    made = {rid: src for _, rid, _, _, src in plan}
    for f in sorted(glob.glob(str(ROOT / "data" / "references" / "*.json"))):
        L = json.load(open(f, encoding="utf-8")); changed = False
        for r in L:
            if r["id"] in made:
                v = r.setdefault("verification", {})
                v["metadata_route"] = "Crossref's API, read by scripts/auto/papers.py"; v["metadata_record"] = made[r["id"]]; changed = True
                made.pop(r["id"])
        if changed:
            with open(f, "w", encoding="utf-8") as g: json.dump(L, g, ensure_ascii=False, indent=1); g.write("\n")
    for rid in made: print("!! not made:", rid)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
