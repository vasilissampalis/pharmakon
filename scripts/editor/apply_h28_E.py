#!/usr/bin/env python3
"""h28 editor's full read, group E (18 December 2026): apply the fixes in data/verification/v65/h28/editor-full-E.md
to six answers (w1259: three; w1260: three), their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h28"
DATE = "2026-12-18"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

# claim id -> (file, {field: [(old, new)]}, changelog)
C = {
 "cl_inh_sudden_collapse": ("v65_w1259.json", {
   "plain": [("Nobody knows how often sniffing ends this way: deaths are under-reported, and the review counts no cases itself.",
              "The review calls it uncommon, but nobody knows how often sniffing ends this way: cases are under-reported or missed, and the review counts no cases itself.")]},
   "Editor's full read: the plain and the 'but' line give the review's own word that sudden collapse is uncommon beside 'nobody knows how often', and say cases (not deaths) are under-reported or missed, as the review does; how[3] says 'deaths linked to inhalant use', the group the cited data cover."),
 "cl_opi_opium_heart": ("v65_w1259.json", {
   "statement": [("had about twice the odds of ischaemic heart disease (2 to 2.11 across the three groups)",
                  "had about twice the odds of ischaemic heart disease (1.99 to 2.11 across the three groups)")]},
   "Editor's full read: the range for ischaemic heart disease after 11 years or more of use corrected to 1.99 to 2.11 (Table 3, model 3: the over-20-years group is 1.99); how[2] names the comparison (people not using opium); the card on raw risk factors adds that the groups differed (nine in ten people using opium were men)."),
 "cl_mdma_social_functioning": ("v65_w1260.json", {
   "statement": [("has been linked, on disputed evidence, to lasting harm with heavy use.",
                  "has been linked, on disputed evidence, to lasting harm with long-term use.")]},
   "Editor's full read: 'heavy use' replaced by 'long-term use', the paper's 'chronic use' (Discussion > Limitations, 4th paragraph)."),
 "cl_caf_after_surgery": ("v65_w1260.json", {
   "plain": [("In six small trials of 601 people after planned belly operations, half of them caesareans,",
              "In six small trials of 601 people after planned belly operations, three of them after caesareans,")]},
   "Editor's full read: 'half of them caesareans' said of the trials (three of six), not of the 601 people, whose split the review does not give; the short answer gives the trials' finding instead of advice on whether to avoid coffee; the nausea card says a rise (the interval reaches 1.36), not 'a small rise', cannot be ruled out."),
 "cl_gen_overdose_at_work": ("v65_w1260.json", {
   "statement": [("and whether the drugs were prescribed could not be told.",
                  "and whether the drugs had been obtained legally could not be told.")]},
   "Editor's full read: 'whether the drugs were prescribed' replaced by the paper's 'whether ... obtained legally' (Methods, 2nd paragraph), in the statement and a card; the card on men's and women's rates moved from the prescription opioids page to the general page, as it is not about prescription opioids."),
}

# lines: file -> claim -> field -> [(old, new)] for str fields or [(index, old, new)] for how; a str value replaces the field
LINES = {
 "w1259_simple.json": {
  "cl_inh_sudden_collapse": {
    "but": "The review calls it uncommon, but nobody knows how often it happens: cases are under-reported or missed, the review counts no cases itself, and its figures come from other studies.",
    "how": [(3, "In Australian deaths linked to sniffing,", "In Australian deaths linked to inhalant use,")]},
  "cl_opi_opium_heart": {
    "how": [(2, None, "After more than 10 years of use, the odds were about two to three times those of people not using opium; up to 10 years showed no clear difference.")]},
 },
 "w1260_simple.json": {
  "cl_caf_after_surgery": {
    "short": "In trials after planned belly surgery, coffee helped: across 601 people in 6 trials, the first bowel movement came about 10 hours sooner on average than with water or nothing."},
 },
}

# cards: file -> list of (claim, field, old, new); applied to every card of that claim whose field holds old; at least one must match
TF = {
 "w1259_simple.json": [
  ("cl_opi_opium_heart", "why", "In raw numbers they had less of both, and less obesity, yet reported more heart disease.",
   "In raw numbers they had less of both, and less obesity, yet reported more heart disease. The groups differed in other ways too: nine in ten people using opium were men."),
 ],
 "w1260_simple.json": [
  ("cl_caf_after_surgery", "why", "so a small rise cannot be ruled out.", "so a rise cannot be ruled out."),
  ("cl_gen_overdose_at_work", "why", "Whether the drugs had been prescribed could not be told.", "Whether the drugs had been obtained legally could not be told."),
 ],
}

# card moves: file -> list of (claim, statement starts with, from page, to page)
MOVE = {"w1260_simple.json": [("cl_gen_overdose_at_work", "Men and women died of overdoses at work", "prescription-opioids", "general")]}

out = {}
for cid, (fn, fields, log) in C.items():
    p = INC / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs: c[f] = rep(c[f], o, n, f"{cid}.{f}")
    c["version"] = bump(c["version"])
    c.setdefault("changelog", []).append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"])

for fn in set(LINES) | set(TF) | set(MOVE):
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for cid, fs in LINES.get(fn, {}).items():
        L = d["claims"][cid]
        for f, v in fs.items():
            if isinstance(v, str): L[f] = v
            elif f == "how":
                for i, o, n in v: L["how"][i] = n if o is None else rep(L["how"][i], o, n, f"{cid}.how[{i}]")
            else:
                for o, n in v: L[f] = rep(L[f], o, n, f"{cid}.{f}")
    for cid, f, o, n in TF.get(fn, []):
        hits = 0
        for page, items in d["tf"].items():
            for it in items:
                if it.get("claim") == cid and o in it[f]:
                    it[f] = rep(it[f], o, n, f"tf {page} {cid}.{f}"); hits += 1
        if not hits: sys.exit(f"tf {cid}.{f}: no card holds {o[:60]!r}")
        print("card", cid, f, hits)
    for cid, start, src, dst in MOVE.get(fn, []):
        items = d["tf"][src]
        hit = [it for it in items if it.get("claim") == cid and it["statement"].startswith(start)]
        if len(hit) != 1: sys.exit(f"move {cid}: {len(hit)} cards match")
        items.remove(hit[0]); d["tf"].setdefault(dst, []).append(hit[0])
        print("moved card", cid, src, "->", dst)

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
