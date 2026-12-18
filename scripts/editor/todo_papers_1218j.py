"""todo_papers_1218j.py (h37, 18 December 2026; from todo_papers_1218i.py, same rules: table papers-2026-12-18j/myths.tsv, Crossref data/auto/papers/crossref-myths-1218j.json; IDFIX adds one key: Crossref drops the accents of Hernández-Álvarez, hernndezlvarez_2026 -> hernandezalvarez_2026; no key of this round is taken in data/ by another paper; Crossref writes von Hofe as "Hofe, I. v.", so the key stays hofe_2024, and Dickson-Gomez and Vasquez-Rodriguez lose only a hyphen (dicksongomez_2025, vasquezrodriguez_2026), as every key does; OLD_PAPERS_JSON is papers-2026-12-18i/papers.json).
todo_papers_1218i.py (h36, 18 December 2026; from todo_papers_1218h.py, same rules: table papers-2026-12-18i/myths.tsv, Crossref data/auto/papers/crossref-myths-1218i.json; IDFIX adds two keys: Crossref drops the o-slash of Søvik, svik_2014 -> sovik_2014, and jones_2022 and jones_2022b are taken in data/ by other papers (Jones, G. M., 2022: data/references/psychedelics.json and mdma.json), so this round keys Jones, G. M., 2022 (race and ethnicity, psychological distress and suicidality) jones_2022c; Crossref dates Rock, K. L. to 2026 (rock_2026), as its record says; OLD_PAPERS_JSON is papers-2026-12-18h/papers.json).
todo_papers_1218h.py (h35, 18 December 2026; from todo_papers_1218g.py, same rules: table papers-2026-12-18h/myths.tsv, Crossref data/auto/papers/crossref-myths-1218h.json; IDFIX adds two keys: Crossref drops the z-caron of Petruželka, petruelka_2020 -> petruzelka_2020, and dolder_2016 is taken in data/ by another paper (Dolder, P. C., 2016, the pharmacokinetics of oral LSD, data/references/psychedelics.json), so this round keys Dolder, P. C., 2016 (fear recognition and empathy) dolder_2016b; La-up, Kerr-Gaffney and van Amsterdam lose only a hyphen or a space (laup_2022, kerrgaffney_2025, vanamsterdam_2020), as every key does; OLD_PAPERS_JSON is papers-2026-12-18g/papers.json).
todo_papers_1218g.py (h34, 18 December 2026; from todo_papers_1218f.py, same rules: table papers-2026-12-18g/myths.tsv, Crossref data/auto/papers/crossref-myths-1218g.json; IDFIX adds three keys taken in data/ by other papers: miller_2019 -> miller_2019b (Miller, M. J., 2019 is round 12-11's ritual bundle), lee_2020 -> lee_2020b (round 12-10), jones_2023 -> jones_2023c (jones_2023 and jones_2023b stand in data/references); no name in this round loses a letter in Crossref's id (Harduar Morano, La-up, Le Cornec and DiPaula lose only a space or a hyphen, as every key does); OLD_PAPERS_JSON is papers-2026-12-18f/papers.json).
todo_papers_1218f.py (h33, 18 December 2026; from todo_papers_1218e.py, same rules: table papers-2026-12-18f/myths.tsv, Crossref data/auto/papers/crossref-myths-1218f.json; IDFIX adds no key: no first author's name in this round loses a letter in Crossref's id (d'Abbs, Huedo-Medina and Chung-Hall lose only their punctuation, as every key does), and no key is taken in data/ by another paper (shao_2026 stands in the machine lane's source list of au_w_g0068 for this same paper, so it keeps its key); OLD_PAPERS_JSON is papers-2026-12-18e/papers.json, last k 784).
todo_papers_1218e.py (h32, 18 December 2026; from todo_papers_1218d.py, same rules: table papers-2026-12-18e/myths.tsv, Crossref data/auto/papers/crossref-myths-1218e.json; IDFIX adds one key: Crossref drops the u-umlaut of Küster, kster_2013 -> kuster_2013; OLD_PAPERS_JSON was papers-2026-12-18d/papers.json, last k 749).
todo_papers_1218d.py (h31, 18 December 2026; from todo_papers_1218c.py, same rules: table papers-2026-12-18d/myths.tsv, Crossref data/auto/papers/crossref-myths-1218d.json; IDFIX adds four keys: Crossref drops the umlaut or accent of Östling, Lefèvre and Trønnes, and li_2024 is taken in data/, so this round keys it li_2024b; OLD_PAPERS_JSON was papers-2026-12-18c/papers.json, last k 716).
todo_papers_1218c.py (h30, 18 December 2026; from todo_papers_1218b.py, same rules: table papers-2026-12-18c/myths.tsv, Crossref data/auto/papers/crossref-myths-1218c.json; IDFIX adds two keys: Crossref drops the o-umlaut of Hellström, and smith_2025 is taken, so this round keys it smith_2025b).
todo_papers_1218b.py (h29, 18 December 2026; from todo_papers_1218.py, same rules: table papers-2026-12-18b/myths.tsv, Crossref data/auto/papers/crossref-myths-1218b.json).
todo_papers_1218.py (h28, 18 December 2026; from todo_papers_1217b.py, same rules: table papers-2026-12-18/myths.tsv, Crossref data/auto/papers/crossref-myths-1218.json).
todo_papers_1211.py (h24, 11 December 2026; from todo_papers_1210b.py: table papers-2026-12-17b/myths.tsv, key 'd' for the new first tab, a file-name id corrected where Crossref's id lost a letter):
todo_papers_1210.py: the next round of myth papers for the senior author's papers page (batch h15, 9 December 2026; decision 63, Carl Hart's
view). The editor's table (data/verification/papers-2026-12-10/myths.tsv: order on the page, most surprising first; DOI; folder; the myth as a question in
our wording; the start of the title; demand theme; new or the answer it patches) with Crossref's records (data/auto/papers/crossref-*.json, made on GitHub's
machines by scripts/auto/papers.py lookup). A row is shown only where Crossref has the DOI AND its title starts as the table says (a DOI that belongs to
another paper is not shown), and never where the encyclopedia already cites the DOI. The rows join the page's list as group H with "r" (the new tab's
order) and k numbered after the first round's.
    python3 -I scripts/editor/todo_papers_1218j.py OLD_PAPERS_JSON OUT_PAPERS_JSON      (writes the round's own rows to data/verification/papers-2026-12-18j/papers.json)"""
import glob, html, json, pathlib, re, sys, unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/auto")); import papers  # noqa: E402  (papers.reference, papers.apa: the same APA 7 maker as the lookup)
OVR = {k.lower(): v for k, v in json.load(open(ROOT / "data/access/metadata-overrides.json", encoding="utf-8")).items() if isinstance(v, dict)}
try: HIS = {l.strip() for l in open(ROOT / "data/verification/papers-2026-12-10/folders.txt", encoding="utf-8") if l.strip() and not l.startswith("#")}
except OSError: HIS = set()
IDFIX = {"schtze_2009": "schutze_2009", "hellstrm_2016": "hellstrom_2016", "stling_2020": "ostling_2020", "lefvre_2010": "lefevre_2010", "trnnes_2022": "tronnes_2022", "li_2024": "li_2024b", "kster_2013": "kuster_2013", "miller_2019": "miller_2019b", "lee_2020": "lee_2020b", "jones_2023": "jones_2023c", "petruelka_2020": "petruzelka_2020", "dolder_2016": "dolder_2016b", "svik_2014": "sovik_2014", "jones_2022": "jones_2022c", "hernndezlvarez_2026": "hernandezalvarez_2026"}   # (h37) hernandezalvarez_2026: Crossref drops the accents of Hernández-Álvarez; (h36) sovik_2014: Crossref drops the o-slash of Søvik; jones_2022c: jones_2022 and jones_2022b are taken in data/; (h35) petruzelka_2020: Crossref drops the z-caron of Petruželka; dolder_2016b: dolder_2016 is taken in data/ by another paper; (h34) miller_2019b, lee_2020b, jones_2023c: keys taken in data/ by other papers; (h33) none added; (h24) Crossref's id drops the u-umlaut of Schütze; the file name keeps the letter; (h30) the same for Hellström; (h31) Östling, Lefèvre, Trønnes, and li_2024b, this round's key (smith_2025b was h30's and is not in this round); (h32) Küster
TSV = ROOT / "data/verification/papers-2026-12-18j/myths.tsv"
SUBS = {s.get("folder") for s in json.load(open(ROOT / "data/site/substances.json", encoding="utf-8")) if s.get("folder")}
flat = lambda s: re.sub(r"\s+", " ", re.sub(r"[‐-―−]", "-", unicodedata.normalize("NFKC", str(s or "")).replace("“", '"').replace("”", '"').replace("’", "'").replace("‘", "'"))).strip().lower()
tags = lambda x: re.sub(r"<[^>]+>", "", html.unescape(re.sub(r"<[^>]+>", "", x or "")))
bare = lambda x: re.sub(r"[^a-z0-9]+", "", flat(html.unescape(tags(x))))


def main(argv):
    if len(argv) < 2: sys.exit(__doc__)
    res = {}
    for f in sorted(glob.glob(str(ROOT / "data/auto/papers/crossref-*.json"))):
        for r in json.load(open(f, encoding="utf-8")).get("results") or []:
            if r.get("doi") and r.get("ok"): res[r["doi"].lower()] = r
    site = {x["DOI"].lower() for f in glob.glob(str(ROOT / "data/references/*.json")) for x in (lambda y: y if isinstance(y, list) else [y])(json.load(open(f, encoding="utf-8")))
            if isinstance(x, dict) and x.get("DOI")}
    # a DOI Crossref does not know: its reference from PubMed's record, with the source named (pubmed-only.json)
    try: pmo = {k.lower(): v for k, v in json.load(open(TSV.parent / "pubmed-only.json", encoding="utf-8")).items() if not k.startswith("_")}
    except (OSError, ValueError): pmo = {}
    for d, v in pmo.items():
        if d not in res: res[d] = {"doi": d, "ok": True, "id": v["id"], "apa": v["apa"], "crossref": {"title": v["title"]}, "pubmed_only": v["source"]}
    old = json.load(open(argv[0], encoding="utf-8"))
    k0 = max([x.get("k") or 0 for x in old if x.get("g") == "H"] or [0])
    rows, waiting = [], []
    for line in open(TSV, encoding="utf-8"):
        if not line.strip() or line.startswith("#"): continue
        m, doi, folder, q, t, theme, kind = line.rstrip("\n").split("\t")
        r = res.get(doi.lower())
        ov = OVR.get(doi.lower())
        if r and ov and r.get("crossref"):
            # (h20) a documented override (data/access/metadata-overrides.json, with its source) corrects Crossref's record before the APA reference is made
            cr = dict(r["crossref"]); cr.update({k: v for k, v in ov.items() if k in ("title", "sub", "au", "pg", "vol", "iss", "ct", "number")})
            rec = papers.reference(doi, cr); r = dict(r, crossref=cr, apa=papers.apa(rec) if rec else r.get("apa"))
        title = flat(((r or {}).get("crossref") or {}).get("title") or "")
        full = flat(title + " " + (((r or {}).get("crossref") or {}).get("sub") or ""))
        if doi.lower() in site: waiting.append(f"{m} {doi}: the encyclopedia cites it already"); continue
        if not r or not (bare(title).startswith(bare(t)) or bare(full).startswith(bare(t))): waiting.append(f"{m} {doi}: " + ("no Crossref record yet" if not r else "Crossref's title is another paper's: " + title[:80])); continue
        # only a retraction or an expression of concern keeps a paper off (h20: "corrected" is a correction, shown with its own row, as Slaunwhite 2024 and 10.1136/bmj.q615)
        if str(r.get("retraction") or "") in ("retracted", "concern"): waiting.append(f"{m} {doi}: Crossref marks it retracted"); continue
        if r["id"] in IDFIX: r = dict(r, id=IDFIX[r["id"]])
        file = re.sub(r"[^A-Za-z0-9]+", "_", f"{r['id']}_{doi.split('/')[-1]}")[:80] + ".pdf"
        apa = re.sub(r"\s+", " ", html.unescape(tags(r["apa"]))).strip()
        row = {"g": "H", "k": k0 + int(m), "f": int(m), "dir": folder, "doi": doi, "apa": apa, "file": file, "n": 1, "q": [q], "theme": None if theme == "-" else int(theme),
               "kind": kind}
        if folder not in (HIS or SUBS) and folder != "General": row["new"] = 1
        if r.get("updates"): row["updates"] = r["updates"]
        rows.append(row)
    rows.sort(key=lambda x: x["f"])
    json.dump(rows, open(ROOT / "data/verification/papers-2026-12-18j/papers.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    out = [x for x in old if x.get("doi", "").lower() not in {y["doi"].lower() for y in rows}] + [{k: v for k, v in x.items() if k not in ("theme", "kind", "updates")} for x in rows]
    json.dump(out, open(argv[1], "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(f"round 1218j: {len(rows)} papers for {len({x['q'][0] for x in rows})} questions shown (k {k0 + 1} on); waiting: {len(waiting)}")
    for w in waiting: print("  waiting:", w)


if __name__ == "__main__":
    main(sys.argv[1:])
