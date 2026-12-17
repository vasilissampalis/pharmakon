#!/usr/bin/env python3
"""h28 editor's full read, group A (18 December 2026): apply the fixes in data/verification/v65/h28/editor-full-A.md
to six answers (w1251: three; w1252: three), their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h28"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read A)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, card, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

# claim id -> (file, {field: [(old, new)]}, new anchors, changelog); field "grade.risk_of_bias" edits that domain's note
C = {
 "cl_nic_few_a_day": ("v65_w1251.json", {
   "statement": [("the few people who smoked heavily and cut down (4.2% to 7.2% of them; by at least half in two cohorts, to a lower band in the third) had little or no lower risk of heart disease (or, in the third, stroke) than those who kept smoking heavily,",
                  "the few people who smoked heavily and cut down (by at least half in two cohorts, to a lower band in the third) had little or no lower risk of heart disease or cardiovascular disease (and, in the third, stroke) than those who kept smoking heavily,"),
                 ("Figures here are taken from the paper's abstract as PubMed holds it and the tables that repeat them, since one of the paper's two published corrections could not be read.",
                  "The headline figures here are taken from the paper's abstract as PubMed holds it and the tables that repeat them, since one of the paper's two published corrections (BMJ 2018;363:k5035) has no text in PubMed and could not be read; the account of cutting down comes from the Results text, outside the abstract, and is given without its figures.")]},
   [], "Editor's full read: the lines and cards give no number of cigarettes (very light against heavy smoking); the stroke how-point names its comparison (heavy smoking's extra risk); the cutting-down account (Results text, outside the abstract, while correction k5035 is unread) loses its figures, names cardiovascular disease for the second cohort, and the statement says where each figure comes from."),
 "cl_nic_covid": ("v65_w1251.json", {
   "plain": [("and those who smoked 10 or more cigarettes a day had about six times the odds of dying of it.",
              "and those who smoked 10 or more cigarettes a day had about six times the odds of dying of it of people who never smoked.")]},
   [], "Editor's full read: the plain names the comparison for the odds of dying (people who never smoked)."),
 "cl_alc_beer_goggles": ("v65_w1251.json", {
   "statement": [("and in Bristol they knew the study was about alcohol and attractiveness;",
                  "and in both studies people were told beforehand that it was about alcohol and attractiveness (Bristol) or alcohol and how faces are perceived (Harvey);"),
                 ("breath alcohol in Bristol was mostly low,", "breath alcohol in Bristol was low on average,")],
   "plain": [("if anything, people with more alcohol rated same-sex faces and landscapes slightly lower.",
              "if anything, people with more alcohol rated same-sex faces and landscapes slightly lower, a finding the authors say needs repeating before it is trusted."),
             ("and earlier studies found a small effect overall.",
              "and a review of earlier bar and laboratory studies, cited by the second paper, found a small effect overall.")],
   "grade.risk_of_bias": [("in Bristol participants knew the aim;", "in both studies participants were told the aim;")]},
   [anchor("harvey_2024", "sc_harvey_2024", "Method > Procedure, 1st paragraph",
           "where they were fully informed about the purpose of the study",
           "Bar patrons were invited to take part in a study of alcohol's effect on the perception of human faces and, at a reserved table, were fully informed about the purpose of the study before consenting; a debrief form explaining the full aims and rationale was given at the end.",
           "qualifies", "PMC HTML full text, PMC10944579 (all sections; figures not read)")],
   "Editor's full read: participants in both studies, not only in Bristol, were told the study's purpose (new anchor, Harvey, Method > Procedure, 1st paragraph); the plain keeps the authors' caution on the same-sex finding and marks the small effect of earlier studies as a review cited by the second paper; the but names bar and laboratory studies pooled in that review; Bristol's breath alcohol 'low on average', not 'mostly low'."),
 "cl_opi_misuse_motives": ("v65_w1252.json", {
   "plain": [("half had done it only to ease physical pain the last time.",
              "half fell in a statistical group who had done it only to ease physical pain the last time (about 2 in 100 of that group also named getting high).")]},
   [], "Editor's full read: the short answer, the plain, a how-point and the card give the half as a statistical group whose reason was pain relief alone (2.3% of that group also named getting high), not as what each person said."),
 "cl_gen_pregnancy_punishment": ("v65_w1252.json", {
   "plain": [("a crime, grounds for being held by a court for treatment, or child abuse or neglect,",
              "a crime, grounds for civil commitment (being held under a court order), or child abuse or neglect,")]},
   [], "Editor's full read: civil commitment explained without 'for treatment', which the paper does not say (plain and a how-point)."),
}

# lines: file -> claim -> field -> whole new value (str) or [(index, old, new)] for how, or [(old, new)] for str fields
LINES = {
 "w1251_simple.json": {
  "cl_nic_few_a_day": {
    "short": "No. Across 141 long-term studies, very light smoking was linked with about half the extra heart-disease risk of heavy smoking in men, and a third in women.",
    "but": [("and the figure for one a day comes from a curve fitted to light and heavy smoking groups.",
             "and the figure for very light smoking comes from a curve fitted to light and heavy smoking groups.")],
    "how": [(0, "one a day would carry about a twentieth of the extra heart risk.",
                "very light smoking would carry only about a twentieth of heavy smoking's extra heart risk."),
            (1, "For stroke, about one cigarette a day was linked with 41% of the extra risk in men and 34% in women.",
                "For stroke, very light smoking was linked with 41% of heavy smoking's extra risk in men and 34% in women."),
            (2, "the shares were higher, not lower: 53% for heart disease in men.",
                "the shares were higher, not lower: 53% of heavy smoking's extra heart-disease risk in men.")]},
  "cl_alc_beer_goggles": {
    "but": [("and some earlier laboratory studies found a small effect.",
             "and a review of earlier bar and laboratory studies found a small effect.")]},
 },
 "w1252_simple.json": {
  "cl_opi_misuse_motives": {
    "short": "No. Of people in a US survey who misused opioid painkillers, half were grouped as using only for pain last time; 6 in 100 as mainly after a high.",
    "how": [(1, "Half named only physical pain;", "Half fell in a group naming physical pain alone (about 2 in 100 of them also named a high);")]},
  "cl_gen_pregnancy_punishment": {
    "how": [(1, "grounds for being held by a court for treatment,", "grounds for civil commitment (being held under a court order),")]},
 },
}

# cards: file -> list of (claim, field, old, new); applied to every card of that claim (all pages) whose field holds old
TF = {
 "w1252_simple.json": [
  ("cl_opi_misuse_motives", "why", "Half had done it only to ease physical pain.",
   "Half were in a group who had done it only to ease physical pain."),
 ],
}

out = {}
for cid, (fn, fields, new, log) in C.items():
    p = INC / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs:
            if f.startswith("grade."):
                dom = c["grade"]["domains"][f.split(".", 1)[1]]
                dom["note"] = rep(dom["note"], o, n, f"{cid}.{f}")
            else:
                c[f] = rep(c[f], o, n, f"{cid}.{f}")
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
