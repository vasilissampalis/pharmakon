#!/usr/bin/env python3
"""h28 editor's full read, group D (18 December 2026): apply the fixes in data/verification/v65/h28/editor-full-D.md
to six answers (w1257: three; w1258: three), their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h28"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read D)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, card, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

# claim id -> (file, {field: [(old, new)]}, new anchors, changelog)
C = {
 "cl_alc_afib_drink_a_day": ("v65_w1257.json", {
   "statement": [("no significant link was found with how many days a week people drank.",
                  "no significant link was found with how many days a week people drank in the main model (the figure legend reports an overall significant test after further adjustment).")],
   "plain": [("In the same people, the risk of heart failure was lowest at low levels of drinking,",
              "In 69,084 of the same people, the risk of heart failure was lowest at low levels of drinking,")]},
   [], "Editor's full read: the null link with drinking days given for the main model (the legend's adjusted overall test was significant); the heart-failure finding given for the 69,084 people followed for it, not 'the same people'."),
 "cl_alc_creative_puzzles": ("v65_w1257.json", {
   "plain": [("70 young adults drank either beer or alcohol-free beer that looked and tasted the same, and became only mildly drunk.",
              "70 young adults drank either beer or an alcohol-free beer that looked and tasted very similar; those given real beer became only mildly drunk.")]},
   [], "Editor's full read: the two beers 'very similar' in taste and look, as the paper says, not 'the same'; only the alcohol group became mildly drunk."),
 "cl_gen_peers_overestimate": ("v65_w1257.json", {
   "statement": [("own use self-reported; students absent that day",
                  "own use self-reported; the guesses named no time span, while own use was asked for the past month or year; students absent that day")]},
   [anchor("rioufranca_2010", "sc_rioufranca_2010", "Methods > Outcome measures, 1st paragraph; Methods > Independent variables, 1st paragraph",
           "without any reference to a time frame of occurrence",
           "Students estimated how many of 10 peers smoke, drink, sometimes have 5 drinks or more in a row or use cannabis as usual behaviours, without any reference to a time frame; their own use was measured as past consumption (in the past month for tobacco, alcohol and heavy episodic drinking, in the past 12 months for cannabis).",
           "qualifies", "PMC HTML full text, PMC2858117 (all sections and tables; Figure 1 is not in the text and was not read)")],
   "Editor's full read: a limit added: the peer guesses named no time span, while own use was asked for the past month or year (new anchor, Methods > Outcome measures, 1st paragraph)."),
 "cl_mph_bipolar_mania": ("v65_w1258.json", {
   "plain": [("admissions to hospital for mania did not clearly change in the times they took a stimulant such as methylphenidate or lisdexamfetamine on top of mood medicine than in the times they took the mood medicine alone.",
              "admissions to hospital for mania did not clearly differ between the times they took a stimulant such as methylphenidate or lisdexamfetamine on top of mood medicine and the times they took the mood medicine alone.")]},
   [], "Editor's full read: the short answer names the comparison (mood medicine alone); the plain sentence on mania corrected ('did not clearly differ between ... and ...'); the two cards on the amphetamine page say the stimulants were mostly methylphenidate or lisdexamfetamine."),
 "cl_opi_tramadol_mild": ("v65_w1258.json", {}, [],
   "Editor's full read: a card's 'people starting tramadol for arthritis' becomes 'people with arthritis who started tramadol' (the records do not say why it was prescribed)."),
 "cl_gen_pregnancy_quitting": ("v65_w1258.json", {}, [],
   "Editor's full read: the short answer says 'one US treatment trial', not 'this'."),
}

# lines: file -> claim -> field -> whole new value (str) or [(old, new)] for str fields
LINES = {
 "w1258_simple.json": {
  "cl_mph_bipolar_mania": {
    "short": "No clear sign in a big Swedish study: in 17,971 people with bipolar disorder, mania admissions did not clearly differ between stimulants plus mood medicine and mood medicine alone."},
  "cl_gen_pregnancy_quitting": {"short": [("Often. In this US treatment trial,", "Often. In one US treatment trial,")]},
 },
}

# cards: file -> list of (claim, page, field, old, new); every card of that claim on that page whose field holds old;
# at least one card must match
TF = {
 "w1258_simple.json": [
  ("cl_mph_bipolar_mania", "amphetamine", "why", "Such admissions were about 25% lower in the stimulant times.",
   "Such admissions were about 25% lower in the stimulant times (mostly methylphenidate or lisdexamfetamine)."),
  ("cl_mph_bipolar_mania", "amphetamine", "why", "Admissions for physical illness were about the same with or without the stimulant.",
   "Admissions for physical illness were about the same with or without the stimulant (mostly methylphenidate or lisdexamfetamine)."),
  ("cl_opi_tramadol_mild", "prescription-opioids", "statement", "people starting tramadol for arthritis died more often",
   "people with arthritis who started tramadol died more often"),
 ],
}

out = {}
for cid, (fn, fields, new, log) in C.items():
    p = INC / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs: c[f] = rep(c[f], o, n, f"{cid}.{f}")
    c["evidence"].extend(new)
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

for fn in set(LINES) | set(TF):
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for cid, fs in LINES.get(fn, {}).items():
        L = d["claims"][cid]
        for f, v in fs.items():
            if isinstance(v, str):
                L[f] = v
            else:
                for o, n in v: L[f] = rep(L[f], o, n, f"{cid}.{f}")
    for cid, page, f, o, n in TF.get(fn, []):
        hits = 0
        for it in d["tf"].get(page, []):
            if it.get("claim") == cid and o in it[f]:
                it[f] = rep(it[f], o, n, f"tf {page} {cid}.{f}"); hits += 1
        if not hits: sys.exit(f"tf {page} {cid}.{f}: no card holds {o[:60]!r}")
        print("card", page, cid, f, hits)

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
