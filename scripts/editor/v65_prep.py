#!/usr/bin/env python3
"""v65_prep.py BATCH (--questions Q1 Q2 ... | --refs r1,r2 | --dois d1,d2) [--scratch DIR] [--stage-list]

The lean pipeline's preparation (decision 65), zero tokens:
1. papers grouped by myth question (hart.tsv), each resolved to its reference record and PDF path;
2. --stage-list: print the paths on his computer to stage (device_stage_files, at most 50 a call) and stop;
3. otherwise, for every staged PDF (/mnt/user-data/uploads/DrugEncyclopedia/<path>): the title check (pdftotext of pages
   1 to 2; at least 4 of the title's first 6 words present, as on 4 December), then page-by-page text into
   <scratch>/text/<ref>/ (v65_lib), numbered as anchors cite pages;
4. data/verification/v65/BATCH/prep.json: myths, papers, pages, title checks, retraction status, existing cards.
A PDF that fails the title check gets no text: it is listed for him (mis-saved), never read.
"""
import sys, json, re, subprocess, pathlib, glob, os
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import v65_lib as L

a = sys.argv[1:]
if not a or a[0].startswith("--"): sys.exit(__doc__)
batch = a[0]
scratch = pathlib.Path(a[a.index("--scratch") + 1]) if "--scratch" in a else pathlib.Path(f"/home/claude/v65-scratch/{batch}")
def arg_list(flag):
    if flag not in a: return []
    out = []
    for x in a[a.index(flag) + 1:]:
        if x.startswith("--"): break
        out.append(x)
    return out

R = L.refs(); B = L.basis(); P = L.papers_by_doi()
by_doi = {str(r.get("DOI", "")).lower(): rid for rid, r in R.items() if r.get("DOI")}
hart = [l.rstrip("\n").split("\t") for f in ("papers-2026-12-03/hart.tsv", "papers-2026-12-09/myths.tsv", "papers-2026-12-10/myths.tsv", "papers-2026-12-10b/myths.tsv", "papers-2026-12-11/myths.tsv") if (L.ROOT / "data/verification" / f).exists()
        for l in open(L.ROOT / "data/verification" / f, encoding="utf-8") if l.strip() and not l.startswith("#")]   # both: doi in column 2, question in column 4
qnorm = lambda q: re.sub(r"[\"'“”‘’]", "", q).strip().lower()

myths = {}   # question -> [doi]
for q in arg_list("--questions"):
    ds = [r[1].lower() for r in hart if qnorm(r[3]) == qnorm(q)]
    if not ds: print("!! no paper in hart.tsv for:", q)
    myths[q] = list(dict.fromkeys(ds))
for d in ",".join(arg_list("--dois")).split(","):
    if d: myths.setdefault("(named DOIs)", []).append(d.lower())
for rid in ",".join(arg_list("--refs")).split(","):
    if rid and rid in R: myths.setdefault("(named references)", []).append(str(R[rid].get("DOI", "")).lower() or rid)
    elif rid: print("!! no reference record:", rid)

cards = {}
for f in glob.glob(str(L.ROOT / "data/study-cards/_incoming/*/*.json")):
    cards.setdefault(pathlib.Path(f).stem, []).append(os.path.relpath(f, L.ROOT))
for f in glob.glob(str(L.ROOT / "data/study-cards/*.json")):
    for c in json.load(open(f, encoding="utf-8")): cards.setdefault(c["id"], []).append(os.path.relpath(f, L.ROOT) + "#" + c["id"])

papers, stage = {}, []
for q, ds in myths.items():
    for d in ds:
        rid = by_doi.get(d)
        r = R.get(rid, {}) if rid else {}
        rel = L.pdf_rel(r, P) if r else (lambda p: f"PDFs/{p['dir']}/{p['file']}" if p else None)(P.get(d))
        e = papers.setdefault(d, {"doi": d, "ref": rid, "myths": [], "pdf": rel, "title": r.get("title") or "",
                                  "retraction": ((r.get("verification") or {}).get("retraction_check") or {}).get("status"),
                                  "cards": cards.get(f"sc_{rid}", []) if rid else []})
        e["myths"].append(q)
        if not rid: e["problem"] = "no reference record (add it from Crossref before an answer can cite it)"
        if rel: stage.append(f"{L.DEVICE}/{rel}")

if "--stage-list" in a:
    stage = list(dict.fromkeys(stage))
    for i in range(0, len(stage), 50): print(json.dumps(stage[i:i + 50]))
    sys.exit(0)

def run(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout

STOP = {"a", "an", "the", "of", "and", "in", "on", "for", "to", "with", "at", "by", "from", "is", "are", "or"}
for d, e in papers.items():
    if not e["pdf"]: e["state"] = "no PDF path"; continue
    pdf = L.UPLOADS / e["pdf"]
    if not pdf.exists(): e["state"] = "not staged"; continue
    head = L.norm(run("pdftotext", "-f", "1", "-l", "2", str(pdf), "-"))
    hw = set(re.findall(r"[a-z0-9]+", head))
    tw = [w for w in re.findall(r"[a-z0-9]+", L.norm(e["title"])) if w not in STOP][:6]
    hits = sum(w in hw for w in tw)
    e["title_check"] = {"words": tw, "found": hits, "ok": hits >= min(4, len(tw))}
    if not e["title_check"]["ok"]:
        e["state"] = "TITLE CHECK FAILED: probably mis-saved; ask him for the right file"; continue
    n = int((re.search(r"Pages:\s+(\d+)", run("pdfinfo", str(pdf))) or [0, 0])[1])
    rid = e["ref"] or re.sub(r"\W", "_", d)
    r = R.get(rid, {})
    first = L.first_printed(rid, r, B) if e["ref"] else None
    shift, note = 0, ""          # PDF page i is printed page first + i - 1 - shift (shift 1: a cover page before the article)
    if rid in B:
        if first == 0: first, shift = 1, 1
        if B[rid].get("basis") == "pdf": first, note = None, "pdf-page-basis.json: cite the PDF page (" + B[rid].get("note", "")[:80] + ")"
    elif first is not None:
        m = re.match(r"(\d+)\s*[-\u2013]\s*(\d+)", str(r.get("page", "")))
        span = (int(m.group(2)) - int(m.group(1)) + 1) if m else None
        if span and n == span + 1:
            # the extra page may be a cover (front) or a notice (back): the one that reads more like a publisher's notice
            # (s01, 5 December: Hughes 2007 and Segal 2003 had it at the back, MacCoun 2001 at the front)
            NOTICE = r"(?i)access the most recent version|downloaded from|reprints|permissions|copyright|terms (and|&) conditions|subscri|e-?mail alerts|this article cites"
            sc = lambda k: len(re.findall(NOTICE, run("pdftotext", "-f", str(k), "-l", str(k), str(pdf), "-")))
            if sc(n) > sc(1): shift, note = -1, "one page more than the record's range: the last page reads as a notice, taken as a back page; check it"
            else: shift, note = 1, "one page more than the record's range: taken as a cover page; check page 1"
        elif span and n != span: first, note = None, f"PDF has {n} pages, the record's range {span}: PDF page numbers used"
        elif not span: first, note = None, "the record gives no page range: PDF page numbers used"
    basis = "printed" if first is not None else "pdf"
    od = scratch / "text" / rid; od.mkdir(parents=True, exist_ok=True)
    nums = []
    for i in range(1, n + 1):
        N = (first + i - 1 - max(shift, 0)) if basis == "printed" else i
        if basis == "printed" and i <= shift: N = f"cover{i}"
        if basis == "printed" and shift == -1 and i == n: N = "back1"
        (od / f"p{N}.txt").write_text(run("pdftotext", "-f", str(i), "-l", str(i), str(pdf), "-"), encoding="utf-8")
        (od / f"p{N}.layout.txt").write_text(run("pdftotext", "-layout", "-f", str(i), "-l", str(i), str(pdf), "-"), encoding="utf-8")
        nums.append(N)
    chars = sum(len((od / f"p{x}.txt").read_text(encoding="utf-8")) for x in nums)
    meta = {"basis": basis, "note": note, "first": first, "pages": nums, "pdf_pages": n, "pdf": str(pdf), "chars": chars,
            "cite_as": "printed page (p. N)" if basis == "printed" else "PDF page (PDF p. N)"}
    if chars < 500 * max(1, n) // 4: meta["warning"] = "little or no text layer: scanned? read the page images"
    (od / "pages.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    e.update({"state": "ready", "text": str(od), **{k: meta[k] for k in ("basis", "pages", "cite_as")}})
    if "warning" in meta: e["warning"] = meta["warning"]
    if note: e["warning"] = (e.get("warning", "") + " " + note).strip()

out = {"batch": batch, "scratch": str(scratch), "myths": {q: [papers[d]["ref"] or d for d in ds] for q, ds in myths.items()},
       "papers": list(papers.values())}
D = L.ROOT / "data/verification/v65" / batch; D.mkdir(parents=True, exist_ok=True)
(D / "prep.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
for e in papers.values():
    print(f"{e['state'] if 'state' in e else '?':12.12} {e['ref'] or e['doi']:28} {len(e.get('pages', []))}p "
          f"{('title ' + str(e['title_check']['found']) + '/' + str(len(e['title_check']['words']))) if 'title_check' in e else ''} "
          f"{e.get('retraction') or ''} {e.get('problem', '')} {e.get('warning', '')}")
print("prep:", os.path.relpath(D / "prep.json", L.ROOT))
