"""Shared helpers of the lean pipeline (decision 65): references, PDF paths, page numbering, page texts, quote and number search.

Page texts live in a scratch folder (never in the repository: they are the papers' words):
  <scratch>/text/<ref>/p<N>.txt         reading order (pdftotext default), N = the page number anchors cite
  <scratch>/text/<ref>/p<N>.layout.txt  physical layout (pdftotext -layout), for tables
  <scratch>/text/<ref>/pages.json       {"basis": "printed"|"pdf", "first": first printed page, "pages": [N, ...]}
N is the printed page when the PDF's first printed page is known (data/access/pdf-page-basis.json, else the reference record's
first page), otherwise the PDF page (anchors then cite "PDF p. N").
"""
import json, glob, re, pathlib, unicodedata

ROOT = pathlib.Path(__file__).resolve().parents[2]
UPLOADS = pathlib.Path("/mnt/user-data/uploads/DrugEncyclopedia")
DEVICE = "/home/vilalius/DrugEncyclopedia"


def refs():
    R = {}
    for f in glob.glob(str(ROOT / "data" / "references" / "*.json")):
        for r in json.load(open(f, encoding="utf-8")):
            R[r["id"]] = r
    return R


def basis():
    f = ROOT / "data" / "access" / "pdf-page-basis.json"
    return {k: v for k, v in json.load(open(f, encoding="utf-8")).items() if not k.startswith("_")} if f.exists() else {}


ROUNDS = ("papers-2026-12-03", "papers-2026-12-09", "papers-2026-12-10", "papers-2026-12-10b")   # the papers pages' rounds; a later round joins here


def papers_by_doi():
    P = []
    for f in ROUNDS:
        if (ROOT / f"data/verification/{f}/papers.json").exists(): P += json.load(open(ROOT / f"data/verification/{f}/papers.json", encoding="utf-8"))
    return {p["doi"].lower(): p for p in P}


def pdf_rel(r, papers=None):
    """The PDF's path relative to his DrugEncyclopedia folder: the reference record's, else papers.json's by DOI."""
    p = (r.get("verification") or {}).get("pdf_path")
    if p: return p
    papers = papers or papers_by_doi()
    q = papers.get(str(r.get("DOI", "")).lower())
    return f"PDFs/{q['dir']}/{q['file']}" if q else None


def first_printed(rid, r, B=None):
    B = B if B is not None else basis()
    if rid in B: return B[rid]["first_page"]
    m = re.match(r"(\d+)", str(r.get("page", "")))
    return int(m.group(1)) if m else None


# ---- text normalisation, with a map back to the original offsets (packets cut the original text)
TRANS = {"‐": "-", "‑": "-", "‒": "-", "–": "-", "—": "-", "−": "-", "­": "",
         "‘": "'", "’": "'", "“": '"', "”": '"', "·": ".", " ": " ", "¼": "=",
         "ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl"}


def norm_map(s):
    """Lower-case, unified dashes and quotes, ligatures opened, hyphenation at line ends joined, runs of space as one.
    Returns (normalised string, list of original offsets, one per normalised character)."""
    out, idx = [], []
    i, n = 0, len(s)
    while i < n:
        ch = s[i]
        # a word broken at a line end: "dam-\nage" -> "damage"
        if ch in "-­‐" and i + 1 < n and s[i + 1] == "\n" and out and out[-1].isalpha():
            j = i + 1
            while j < n and s[j] in " \n\t": j += 1
            if j < n and s[j].isalpha() and s[j].islower():
                i = j; continue
        t = TRANS.get(ch, ch)
        t = unicodedata.normalize("NFKC", t)
        for c in t:
            c = c.lower()
            if c.isspace():
                if out and out[-1] == " ": continue
                c = " "
            out.append(c); idx.append(i)
        i += 1
    return "".join(out), idx


def norm(s):
    return norm_map(s)[0].strip()


def words(s):
    return re.findall(r"[a-z0-9]+(?:[.,][0-9]+)?", norm(s))


def find_quote(quote, text):
    """Where the quote stands in the text: ('exact'|'near'|None, start, end) as offsets into the ORIGINAL text.
    exact: the normalised quote is a substring (punctuation-insensitive). near: at least 85% of its words appear in order
    within a window of the same length (scrambled columns, a dropped symbol)."""
    nt, idx = norm_map(text)
    nq = norm(quote)
    if not nq: return (None, 0, 0)
    k = nt.find(nq)
    if k >= 0: return ("exact", idx[k], idx[min(k + len(nq), len(idx)) - 1] + 1)
    # punctuation-insensitive: compare word sequences
    tw = [(m.group(0), m.start()) for m in re.finditer(r"[a-z0-9]+", nt)]
    qw = re.findall(r"[a-z0-9]+", nq)
    if not qw or not tw: return (None, 0, 0)
    L = len(qw)
    toks = [w for w, _ in tw]
    for s0 in range(len(toks) - L + 1):
        if toks[s0:s0 + L] == qw:
            a, b = tw[s0][1], tw[s0 + L - 1][1] + len(toks[s0 + L - 1])
            return ("exact", idx[a], idx[b - 1] + 1)
    best, bs = 0, None
    for s0 in range(len(toks)):
        if toks[s0] not in qw[:3]: continue
        win = toks[s0:s0 + int(L * 1.4) + 2]
        j = hit = 0
        for w in win:
            if j < L and w == qw[j]: hit += 1; j += 1
            elif j + 1 < L and w == qw[j + 1]: hit += 1; j += 2
        if hit > best: best, bs = hit, (s0, min(s0 + len(win), len(toks)) - 1)
    if bs and best >= max(3, 0.85 * L):
        a, b = tw[bs[0]][1], tw[bs[1]][1] + len(toks[bs[1]])
        return ("near", idx[a], idx[b - 1] + 1)
    return (None, 0, 0)


# ---- numbers (the logic of scripts/check_anchor_numbers.py, so both checks agree)
NUM = re.compile(r"(?<![\w.])[−-]?\d+(?:[.,]\d+)?(?![\w])")


def nnum(x):
    return x.replace("−", "-").replace(",", "").replace("·", ".")


def missing_numbers(extracted, hay):
    """Numbers of `extracted` (before any "editors'") not on the page text `hay`; single digits are not tested."""
    hay_n = nnum(re.sub(r"\s+", " ", hay)).replace("¼", "=")
    cut = extracted.lower().find("editors'")
    body = extracted if cut < 0 else extracted[:cut]
    page_nums = []
    for t in NUM.findall(hay_n):
        try: page_nums.append(abs(float(nnum(t))))
        except ValueError: pass
    for t in re.findall(r"(?<![\d])\.\d+", hay_n): page_nums.append(float(t))
    bad = []
    for m in NUM.finditer(body):
        tok = nnum(m.group(0)).lstrip("-")
        if len(tok.replace(".", "")) < 2 and "." not in tok: continue
        if tok in hay_n: continue
        try: x = float(tok)
        except ValueError: continue
        dec = len(tok.split(".")[1]) if "." in tok else 0
        tol = 0.5 * 10 ** (-dec) + 1e-9
        if any(abs(x - y) <= tol for y in page_nums): continue
        bad.append(m.group(0))
    return bad


def pages_for(spec):
    spec = re.sub(r"(?i)\b(pdf|am)\b\.?\s*", "", str(spec))
    out = []
    for part in re.split(r"[,;]", spec):
        nums = [int(x) for x in re.findall(r"\d+", part)]
        if len(nums) >= 2 and re.search(r"[–-]", part) and nums[1] >= nums[0]:
            out += list(range(nums[0], nums[1] + 1))
        else:
            out += nums
    return out


def page_texts(textdir, ref, spec, layout=True):
    """[(N, reading-order text, layout text)] for the pages an anchor cites; empty when no text was prepared."""
    d = pathlib.Path(textdir) / ref
    out = []
    if re.search(r"(?i)\bPubMed abstract\b", str(spec)):
        f = d / "pubmed_abstract.txt"
        if f.exists():
            t = f.read_text(encoding="utf-8", errors="replace")
            return [(0, t, t)]
        return out
    if re.search(r"(?i)\bPMC HTML\b", str(spec)):   # (h25, 17 December 2026) open-access full text from PMC: scripts/editor/v65_pmc.py
        f = d / "pmc.txt"
        if f.exists():
            t = f.read_text(encoding="utf-8", errors="replace")
            return [(0, t, t)]
        return out
    for p in pages_for(spec):
        f = d / f"p{p}.txt"
        if not f.exists(): continue
        lt = d / f"p{p}.layout.txt"
        out.append((p, f.read_text(encoding="utf-8", errors="replace"), lt.read_text(encoding="utf-8", errors="replace") if (layout and lt.exists()) else ""))
    return out


def claims_in(path):
    return json.load(open(path, encoding="utf-8"))
