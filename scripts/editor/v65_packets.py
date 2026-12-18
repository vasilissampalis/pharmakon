#!/usr/bin/env python3
"""v65_packets.py BATCH CHECKER_N --writers N[,N] --text TEXTDIR [--only claim:idx,claim:idx --name c<N>b]

The checker's whole input (decision 65), zero tokens: data/verification/v65/BATCH/c<CHECKER_N>_tasks.json, with
- anchors: every anchor the named writers located and no second reader has checked, in the format of
  scripts/editor/make_round2.py (so scripts/apply_targeted.py applies the verdicts), plus `quote`, `quote_found` and the
  `packet`: the paper's own paragraph around the quote (the block before and after it too), from the prepared page text;
  for a table, the layout text around the quote as well. A quote not found gives the page's text, cut, and quote_found false.
- lines, rate, tf: each answer's statement, study fields, grade and the writer's plain lines and myth-or-fact cards (from
  data/verification/v65/BATCH/w<N>_simple.json), in the format of make_check.py.
Claims are read from data/claims/*.json and the staged data/claims/_incoming/*.json (not patch files); the main files win.
"""
import sys, json, glob, os, re, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import v65_lib as L

a = sys.argv[1:]
if len(a) < 2 or "--writers" not in a or "--text" not in a: sys.exit(__doc__)
batch, cn = a[0], a[1]
writers = a[a.index("--writers") + 1].split(",")
textdir = a[a.index("--text") + 1]
only = set(a[a.index("--only") + 1].split(",")) if "--only" in a else None   # claim_id:index pairs, for a re-check
name = a[a.index("--name") + 1] if "--name" in a else f"c{cn}"
WHOLE = "--whole" in a   # every packet the whole cited page(s): for a re-check
os.chdir(L.ROOT)
D = pathlib.Path("data/verification/v65") / batch

where = {}
for f in sorted(glob.glob("data/claims/*.json")) + sorted(x for x in glob.glob("data/claims/_incoming/*.json") if not os.path.basename(x).startswith("patch_")):
    for c in json.load(open(f, encoding="utf-8")): where.setdefault(c["id"], (f, c))


def blocks(text):
    """Paragraph blocks with their offsets: split at blank lines."""
    out, pos = [], 0
    for part in re.split(r"(\n\s*\n)", text):
        if part.strip() and not re.fullmatch(r"\n\s*\n", part): out.append((pos, pos + len(part)))
        pos += len(part)
    return out


def packet(e):
    """The paragraph around the quote; the whole cited page(s) where that paragraph lacks a number of `extracted` or the
    anchor uses more than one passage (found in the first test, 5 December: a cut packet made true figures 'not found')."""
    p = packet0(e)
    pages = L.page_texts(textdir, e["reference"], e.get("page", ""))
    have = p["packet"] + "\n" + p.get("packet_layout", "")
    if pages and p["quote_found"] and pages[0][0] == 0 and not WHOLE:
        # (h26, 17 December 2026) PMC HTML: the whole text cut at 12,000 characters lost the Results and Discussion. Add, after the
        # paragraph, each other paragraph or table row (with its table's title) that holds a number the paragraph lacks.
        miss = L.missing_numbers(e["extracted"], have)
        if miss:
            ls = pages[0][1].split("\n"); add, seen = [], set(p["packet"].split("\n"))
            for m in miss:
                num = re.sub(r"[^\d.]", "", str(m)).strip(".")
                if not num: continue
                for k, x in enumerate(ls):
                    if x in seen or not re.search(r"(?<![\d.])" + re.escape(num) + r"(?![\d])", x): continue
                    if not (x.startswith("[P") or "|" in x or x.startswith("[TABLE")): continue
                    if "|" in x and not x.startswith("[P"):
                        t0 = next((ls[j] for j in range(k, -1, -1) if ls[j].startswith("[TABLE]")), "")
                        if t0 and t0 not in seen: add.append(t0); seen.add(t0)
                    add.append(x); seen.add(x)
            if add:
                p["packet"] = (p["packet"] + "\n\n[other passages of the paper holding the anchor's numbers]\n" + "\n".join(add))[:20000]
                p["packet_scope"] = "PMC HTML: the paragraph with its neighbours, and the paper's other paragraphs or table rows that hold the anchor's numbers"
        return p
    if pages and p["quote_found"] and (WHOLE or L.missing_numbers(e["extracted"], have)):
        p["packet"] ="\n\n".join(f"[page {n}]\n{t}" for n, t, _ in pages)[:12000]
        p["packet_scope"] = "whole cited page(s): the paragraph alone lacked some of the anchor's numbers"
        if re.search(r"(?i)table|figure|fig\.", e.get("locator", "")):
            p["packet_layout"] = "\n\n".join(f"[page {n}]\n{lt}" for n, _, lt in pages)[:12000]
    return p


def packet0(e):
    pages = L.page_texts(textdir, e["reference"], e.get("page", ""))
    q = e.get("locate") or e.get("quote", "")
    for n, t, lt in pages:
        kind, s, en = L.find_quote(q, t) if q else (None, 0, 0)
        if kind and n == 0:
            # (h26, 17 December 2026) PMC HTML text (v65_pmc.py): one paragraph a line. The packet is the paragraph that holds the
            # locating words with the one before and after it, and every table the locator names, whole (a character window cut tables).
            ls = t.split("\n"); i = t[:s].count("\n")
            out = ls[max(0, i - 1): i + 2]
            for m in re.finditer(r"(?i)table\s+(\d+|[ivx]+)", e.get("locator", "")):
                lab = m.group(1)
                j = next((k for k, x in enumerate(ls) if re.match(r"\[TABLE\]\s+Table\s+" + re.escape(lab) + r"\b", x, re.I)), None)
                if j is None: continue
                k = j + 1
                while k < len(ls) and not re.match(r"(\[P\d+\]|##|\[FIGURE\]|\[TABLE\] )", ls[k]): k += 1
                out += ["", *ls[j:k]]
            head = next((ls[k] for k in range(i, -1, -1) if ls[k].startswith("## ")), "")
            pk = "\n".join([head] + out).strip()
            return {"quote_found": kind, "page": n, "packet": pk[:14000], "packet_scope": "PMC HTML: the paragraph with the one before and after, and each table the locator names, whole"}
        if kind:
            bl = blocks(t)
            k = next((i for i, (b0, b1) in enumerate(bl) if b0 <= s < b1), None)
            lo, hi = (bl[max(0, k - 2)][0], bl[min(len(bl) - 1, k + 2)][1]) if k is not None else (max(0, s - 1200), en + 1200)
            if hi - lo > 4000: lo, hi = max(lo, s - 1800), min(hi, en + 1800)
            p = {"quote_found": kind, "page": n, "packet": t[lo:hi].strip()}
            if re.search(r"(?i)table|figure|fig\.", e.get("locator", "")) and lt:
                k2, s2, e2 = L.find_quote(q, lt)
                if k2:
                    lines = lt[:s2].count("\n")
                    ll = lt.split("\n"); p["packet_layout"] = "\n".join(ll[max(0, lines - 25): lines + 30])
            return p
        if lt and q:
            kind, s, en = L.find_quote(q, lt)
            if kind:
                ll = lt.split("\n"); line = lt[:s].count("\n")
                return {"quote_found": kind + " (layout text)", "page": n, "packet": "\n".join(ll[max(0, line - 20): line + 25])}
    if pages:
        n, t, lt = pages[0]
        return {"quote_found": False, "page": n, "packet": "\n\n".join(x[1][:4000] for x in pages)[:6000]}
    return {"quote_found": False, "page": None, "packet": "(no page text prepared)"}


A = []
for cid, (f, c) in where.items():
    for i, e in enumerate(c["evidence"]):
        if e["anchor_status"] in ("ai-checked", "senior-verified"): continue
        if not any(f"v65 writer {w})" in e.get("located_by", "") or f"reader {w} (v65 writer" in e.get("located_by", "") for w in writers) \
                and not ("v65 editor" in e.get("located_by", "") and any(f"_w{w}." in f for w in writers)) \
                and not ("v65 editor" in e.get("located_by", "") and only is not None and f"{cid}:{i}" in only): continue   # (h32) an editor's anchor on a published answer, named
        if only is not None and f"{cid}:{i}" not in only: continue
        p = packet(e)
        A.append({"n": len(A) + 1, "claim_id": cid, "claim_file": f, "anchor_index": i, "reference": e["reference"],
                  "page": e.get("page", ""), "locator": e.get("locator", ""), "quote": e.get("locate") or e.get("quote", ""), "extracted": e["extracted"],
                  "role": e.get("role", ""), "current_status": e["anchor_status"], "located_by": e.get("located_by", ""),
                  "what_changed": "new or reworded anchor", **p})

study = lambda c: {k: c.get(k) for k in ("statement", "population", "exposure", "comparator", "outcome", "magnitude")}
lines, rate, tf = [], [], []
for w in writers:
    W = json.load(open(D / f"w{w}_simple.json", encoding="utf-8"))
    for cid, e in W.get("claims", {}).items():
        c = where[cid][1]; g = c["grade"]
        lines.append({"id": cid, **study(c), "certainty": g["certainty"], "reasoning": g.get("reasoning"),
                      **{k: e.get(k) for k in ("q", "short", "but", "how")}})
        rate.append({"id": cid, "certainty": g["certainty"], "starting_level": g.get("starting_level"), "domains": g.get("domains"),
                     "reasoning": g.get("reasoning"), "short": e.get("short"), "rate": e.get("rate")})
    for page, items in W.get("tf", {}).items():
        for it in items:
            e = W["claims"].get(it["claim"], {})
            tf.append({"n": len(tf) + 1, "kind": "tf", "page": page, "writer": w,
                       "item": {k: it[k] for k in ("claim", "statement", "answer", "why")},
                       "lines": {k: e.get(k) for k in ("short", "but", "how")}})

out = f"data/verification/v65/{batch}/{name}_out.json"
if only is not None: lines, rate, tf = [], [], []
T = {"_note": "Your whole input (data/verification/v65/ROLE-checker.md). Write your verdicts to `out`.", "checker": cn, "out": out,
     "anchors": A, "lines": lines, "rate": rate, "tf": tf}
(D / f"{name}_tasks.json").write_text(json.dumps(T, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
nf = sum(1 for x in A if not x["quote_found"])
print(f"{name}_tasks.json: {len(A)} anchors ({nf} without the quote found), {len(lines)} answers, {len(tf)} cards -> out {out}")
