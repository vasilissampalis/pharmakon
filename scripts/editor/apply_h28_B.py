#!/usr/bin/env python3
"""h28 editor's full read, group B (18 December 2026): apply the fixes in data/verification/v65/h28/editor-full-B.md
to six answers (w1253: three; w1254: three), their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h28"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read B)"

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
 "cl_nic_nightshades_parkinson": ("v65_w1253.json", {
   "statement": [("are the subject of another answer ('Do people who smoke get Parkinson's less often?')",
                  "are the subject of another answer ('Do smokers really get Parkinson's less often?')")],
   "plain": [("It showed mainly in people who had never smoked or smoked only briefly,",
              "It showed mainly in people who had never smoked or had smoked cigarettes for less than 10 years,")]},
   [], "Editor's full read: 'smoked only briefly' replaced by the paper's 'smoked cigarettes for less than 10 years' (plain, how); 'weak' dropped from the combined link (the paper says only that it could be chance); the other answer named by its title on the site."),
 "cl_opi_marketing_deaths": ("v65_w1253.json", {
   "statement": [("income inequality and city or country location,", "income inequality and metropolitan or non-metropolitan location,")]},
   [], "Editor's full read: the short answer and a card no longer say the link was found 'across 2,208 counties' (those are the counties that got marketing; the analysis took in all US counties, Table 2, 9,398 county-years); 'city or country location' corrected to metropolitan or non-metropolitan."),
 "cl_coc_appetite_body_fat": ("v65_w1253.json", {}, [],
   "Editor's full read: the short answer no longer answers 'No' for everyone who uses cocaine from one study of 65 men ('Not in one UK study'); 'waist size' corrected to the waist-to-hip ratio the paper measured."),
 "cl_nic_smoke_enema_drowning": ("v65_w1254.json", {
   "plain": [("was to blow tobacco smoke into their bottom with a pipe or bellows, a method",
              "was to blow tobacco smoke into their bottom, a method")]},
   [], "Editor's full read: the instruments used to give the smoke dropped from the plain paragraph (a how-to detail the answer does not need)."),
 "cl_can_barcelona_pharmacy_hemp": ("v65_w1254.json", {
   "statement": [("Limits: one region's archives (53 archival collections plus online databases),",
                  "Limits: records about one region, from 53 archival collections in Spain and abroad plus online databases,")],
   "plain": [("taken by mouth, for period pain, sleep problems,", "taken by mouth, for period problems, sleep problems,")]},
   [], "Editor's full read: the 53 archival collections were in Spain and abroad (Materials and Methods, 2nd paragraph), records about one region; 'period pain' widened to 'period problems', as the paper lists several menstrual disorders."),
 "cl_can_pain_placebo_response": ("v65_w1254.json", {
   "plain": [("A 2022 review pooled 20 trials in which 1,459 adults in pain got either a cannabis medicine or a dummy look-alike (placebo) without knowing which.",
              "A 2022 review pooled 20 trials, with 1,459 adults in pain, that compared a cannabis medicine with a dummy look-alike (placebo) without people knowing which they got.")]},
   [], "Editor's full read: the plain no longer says each person got 'either' the drug or the dummy (8 of the 20 trials were crossover, Table); myth-or-fact card 1 limited to the 20 trials pooled by one review."),
}

LINES = {
 "w1253_simple.json": {
  "cl_nic_nightshades_parkinson": {"how": [
    (2, "For the four foods together the link was weak and could be chance;", "For the four foods together the link could be chance;"),
    (3, "people who never smoked or smoked only briefly,", "people who never smoked or smoked cigarettes for less than 10 years,")]},
  "cl_opi_marketing_deaths": {"short": [("Across 2,208 US counties, more drug-company", "Across US counties, more drug-company")]},
  "cl_coc_appetite_body_fat": {
    "short": "Not in one UK study. 35 men dependent on cocaine said they ate more fat than 30 men without drug problems, and were not clearly thinner by weight for height.",
    "how": [(2, "ordinary measures such as weight for height and waist size showed no clear difference.",
                "ordinary measures such as weight for height and the waist-to-hip ratio showed no clear difference.")]},
 },
}

TF = {
 "w1253_simple.json": [
  ("cl_opi_marketing_deaths", "why", "Across 2,208 counties, more payments per person went with higher death rates.",
   "Across US counties, more payments per person went with higher death rates."),
 ],
 "w1254_simple.json": [
  ("cl_can_pain_placebo_response", "statement", "In cannabis pain trials, people given a dummy medicine",
   "In 20 cannabis pain trials pooled by one review, people given a dummy medicine"),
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
            elif f == "how":
                for i, o, n in v:
                    L["how"][i] = n if o is None else rep(L["how"][i], o, n, f"{cid}.how[{i}]")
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

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
