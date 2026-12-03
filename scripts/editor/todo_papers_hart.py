"""todo_papers_hart.py: the first tab of the senior author's list of papers to save (3 December 2026, 20:15-20:21: "papers ... in Carl Hart's view,
objectively, without vilifying", each against a drug myth). The editor's table (data/verification/papers-2026-12-03/hart.tsv: rank, DOI, folder, the
question in our wording, the start of the title) with Crossref's records (data/auto/papers/crossref-hart-myths-*.json, made on GitHub's machines by
scripts/auto/papers.py lookup). A row is shown only where Crossref has the DOI AND its title starts as the table says (a DOI that belongs to another
paper is not shown). The rows join the other groups of the list (papers.json) as group H, first.
    python3 -I scripts/editor/todo_papers_hart.py PAPERS_JSON [OUT_DIR]      (writes PAPERS_JSON again, and OUT_DIR/papers.json where given)"""
import glob, html, json, pathlib, re, sys, unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[2]
TSV = ROOT / "data/verification/papers-2026-12-03/hart.tsv"
SUBS = {s.get("folder") for s in json.load(open(ROOT / "data/site/substances.json", encoding="utf-8")) if s.get("folder")}
flat = lambda s: re.sub(r"\s+", " ", re.sub(r"[\u2010-\u2015\u2212]", "-", unicodedata.normalize("NFKC", str(s or "")).replace("“", '"').replace("”", '"').replace("’", "'").replace("‘", "'"))).strip().lower()


def main(argv):
    if not argv: sys.exit(__doc__)
    res = {}
    for f in sorted(glob.glob(str(ROOT / "data/auto/papers/crossref-*.json"))):   # (3 December 2026, 22:50) every lookup: a DOI of the myth list may have been looked up for another list first
        for r in json.load(open(f, encoding="utf-8")).get("results") or []:
            if r.get("doi") and r.get("ok"): res[r["doi"].lower()] = r
    rows, waiting = [], []
    for line in open(TSV, encoding="utf-8"):
        if not line.strip() or line.startswith("#"): continue
        k, doi, folder, q, t = line.rstrip("\n").split("\t")
        r = res.get(doi.lower())
        title = flat(((r or {}).get("crossref") or {}).get("title") or "")
        tags = lambda x: re.sub(r"<[^>]+>", "", html.unescape(re.sub(r"<[^>]+>", "", x)))   # markup, and markup written as entities ("&lt;i&gt;Mitragyna&lt;/i&gt;")
        bare = lambda x: re.sub(r"[^a-z0-9]+", "", flat(html.unescape(tags(x))))   # (Crossref's own markup and entities: "<i>N,N</i>", "&amp;")
        if not r or not bare(title).startswith(bare(t)): waiting.append(f"{k} {doi}: " + ("no Crossref record yet" if not r else "Crossref's title is another paper's: " + title[:70])); continue
        file = re.sub(r"[^A-Za-z0-9]+", "_", f"{r['id']}_{doi.split('/')[-1]}")[:80] + ".pdf"
        apa = re.sub(r"\s+", " ", html.unescape(tags(r["apa"]))).strip()   # (Crossref's own markup in a title: "5-HT<sub>2A</sub>")
        rows.append(dict({"g": "H", "k": int(k), "dir": folder, "doi": doi, "apa": apa, "file": file, "n": 1, "q": [q]}, **({"new": 1} if folder not in SUBS and folder != "General" else {})))
    rows.sort(key=lambda x: x["k"])
    p = pathlib.Path(argv[0]); old = [x for x in json.load(open(p, encoding="utf-8")) if x.get("g") != "H"]
    # (20:40) never a paper the encyclopedia already holds (its DOI among data/references), in any group: 72 of the first 193 were (the editor's mistake),
    # and the senior author had saved six of them again. A row whose file is already in his folders (on-computer.json) is marked as saved.
    # (a reference built today from a PDF he saved for this list, metadata_record crossref-hart-*/crossref-saved-*, is his saving, not a paper the site held before)
    site = {x["DOI"].lower() for f in glob.glob(str(ROOT / "data/references/*.json")) for x in json.load(open(f, encoding="utf-8")) if isinstance(x, dict) and x.get("DOI")
            and not str((x.get("verification") or {}).get("metadata_record") or "").startswith("data/auto/papers/crossref-")}
    try: have = {n.split("/")[-1] for n in json.load(open(ROOT / "data/verification/papers-2026-12-03/on-computer.json", encoding="utf-8"))["pdfs"]}
    except (OSError, ValueError, KeyError): have = set()
    gone = [x for x in rows + old if x["doi"].lower() in site]
    # (21:26) a paper he saved for the list has its reference record now: its APA from that record (corrected from the article where Crossref was wrong:
    # Brecher's names in capitals, Frank's first page only), and it counts as saved where the record's PDF is in his folders (Brecher's file has another name)
    sys.path.insert(0, str(ROOT / "scripts" / "auto")); import papers as P
    rec = {x["DOI"].lower(): x for f in glob.glob(str(ROOT / "data/references/*.json")) for x in json.load(open(f, encoding="utf-8")) if isinstance(x, dict) and x.get("DOI")}
    havepath = {n for n in (json.load(open(ROOT / "data/verification/papers-2026-12-03/on-computer.json", encoding="utf-8")).get("pdfs") or [])} if have else set()
    def fix(x):
        r = rec.get(x["doi"].lower()); y = {k: v for k, v in x.items() if k != "have"}
        if r and x.get("g") == "H":
            try: y["apa"] = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", P.apa(r)))).strip()
            except Exception: pass
        p = str(((r or {}).get("verification") or {}).get("pdf_path") or "").replace("PDFs/", "", 1)
        if x["file"] in have or (p and p in havepath): y["have"] = 1
        return y
    out = [fix(x) for x in rows + old if x["doi"].lower() not in site]
    for f in [p] + ([pathlib.Path(argv[1]) / "papers.json"] if len(argv) > 1 else []):
        json.dump(out, open(f, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(f"hart: {sum(1 for x in out if x['g'] == 'H')} papers shown first, {sum(1 for x in out if x['g'] != 'H')} after them; left out as already in the encyclopedia: {len(gone)} ({sum(1 for x in gone if x['g'] == 'H')} of the first tab); marked as on his computer: {sum(1 for x in out if x.get('have'))}; waiting: {len(waiting)}")
    for w in waiting: print("  waiting:", w)


if __name__ == "__main__":
    main(sys.argv[1:])
