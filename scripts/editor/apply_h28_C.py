#!/usr/bin/env python3
"""h28 editor's full read, group C (18 December 2026): apply the fixes in data/verification/v65/h28/editor-full-C.md
to six answers (w1255: three; w1256: three), their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h28"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read C)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, card, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

C = {
 "cl_caf_coffee_suicide_link": ("v65_w1255.json", {
   "statement": [("or less anxiety, since people prone to panic often avoid caffeine)",
                  "or less anxiety, since people with panic attacks often avoid caffeine)")],
   "plain": [("These studies measured one thing, deaths by suicide, not mood or mental health in general. Three large US studies followed about 208,000 nurses and other health workers for up to 20 years and asked about their coffee every four years. Suicide was rare: 277 deaths in all. People who drank a few cups of coffee a day died by suicide about half as often as people who drank almost none, once smoking was taken into account; drinking more than that showed little further drop,",
              "In three large US studies of about 208,000 nurses and other health workers, followed for up to 20 years, people who drank a few cups of coffee a day died by suicide about half as often as people who drank almost none, once smoking was taken into account. The studies measured one thing, deaths by suicide, not mood or mental health in general; they asked about coffee every four years, and suicide was rare: 277 deaths in all. Drinking more than that showed little further drop,"),
             ("coffee drinkers may differ in other ways, and people prone to anxiety or panic often avoid caffeine.",
              "coffee drinkers may differ in other ways, and people with panic attacks often avoid caffeine.")]},
   [], "Editor's full read: the plain leads with the finding; 'people prone to anxiety or panic' narrowed to the paper's 'people with panic attacks' (Discussion, 6th paragraph); the question asks about mental health, as people ask it, and the short answer says suicide was the one thing measured (the question 'mood' was answered beside the point)."),
 "cl_opi_newborn_withdrawal_esc": ("v65_w1255.json", {
   "plain": [("and puts calm surroundings, skin-to-skin contact, breastfeeding and the family's care first.",
              "and puts calm surroundings, skin-to-skin contact and breastfeeding first and involves the family in care.")]},
   [], "Editor's full read: non-drug care comes first and families are involved (Introduction, 3rd paragraph), not 'the family's care first'; the card on the hospital stay no longer limits it to 'babies whose results could be measured' (that is the readiness measure, 837 babies; length of stay is a secondary outcome reported for the trial)."),
 "cl_opi_world_morphine_gap": ("v65_w1255.json", {
   "plain": [("and they note the harm over-prescribing has done in the United States.",
              "and, citing other work, they note the harm that over-consumption of opioids has done in the United States.")]},
   [], "Editor's full read: the harm in the United States is the authors' citation of other work (Introduction, 2nd paragraph) and their word is over-consumption, not over-prescribing."),
 "cl_nic_quit_after_lung_cancer": ("v65_w1256.json", {
   "plain": [("These studies say no.", "These studies suggest not."),
             ("about 70 in 100 people aged 65 who quit would be alive five years on,",
              "about 70 in 100 people aged 65 with early non-small cell lung cancer who quit would be alive five years on,")]},
   [], "Editor's full read: 'These studies say no' hedged to 'suggest not' (no causal inference, preliminary evidence by the authors' words); the modelled 70 against 33 in 100 named as early non-small cell lung cancer; card: the risk comes from the studies that counted deaths, not all 10."),
 "cl_can_arrests_use": ("v65_w1256.json", {
   "plain": [("The link with seeing more risk vanished when the two states that legalised in 2012 were left out.",
              "The link with seeing more risk vanished when 2013, the year after Colorado and Washington legalised, was left out for those two states.")]},
   [], "Editor's full read: the second model left out only Colorado's and Washington's 2013 data (Results, 3rd paragraph; Table 3), not the two states (plain, how)."),
 "cl_can_legal_youth_arrests": ("v65_w1256.json", {
   "statement": [("among young people neither group showed a change.",
                  "among young people neither group showed a change. Before legalisation the gap was large: in the year before, mean adult possession arrest rates were 5.49 per 1,000 for Black against 1.35 for White adults where there had been no decriminalisation, and 3.14 against 0.90 where there had (Table 1; about 4 and 3.5 times, editors' calculation), and the authors conclude that legalisation did not seem to change the Black-White disparity in arrest rates.")],
   "plain": [("and Black and White adults' arrests fell by similar percentages, with no detectable difference between them.",
              "and Black and White adults' arrests fell by similar percentages, so the gap between them did not detectably narrow: in the year before legalising, Black adults' possession arrest rates were about 3.5 to 4 times White adults'.")]},
   [anchor("gunadi_2022", "sc_gunadi_2022",
           "Table 1, rows 'Among adults', 'Black' and 'White' (RCL states, year before legalization); Discussion, 3rd paragraph; Conclusions, 1st paragraph",
           "RCL might not provide additional benefits in terms of reducing racial disparities",
           "In the year before legalization, mean adult cannabis possession arrest rates per 1000 population were 5.49 for Black and 1.35 for White adults in RCL states without decriminalization, and 3.14 and 0.90 in RCL states with decriminalization (Table 1). The authors say RCL might not provide additional benefits in reducing racial disparities compared with decriminalization, while the decrease was substantial for both Black and White adults, and conclude that RCL did not appear to be associated with changes in disparities in arrest rates among Black and White individuals. Editors' calculation: Black adults' rates were about 4.1 and 3.5 times White adults'.",
           "qualifies", "PMC open-access full text (PMC9855298), every section, table and note as fetched to pmc.txt; figures not read")],
   "Editor's full read: 'no detectable difference between them' (plain) and 'no clear difference' (how) could read as Black and White adults being arrested alike; the gap is stated (Black adults' rates about 3.5 to 4 times White adults' in the year before legalising, Table 1; new anchor) with the authors' conclusion that legalisation did not change the disparity."),
}

LINES = {
 "w1255_simple.json": {
  "cl_caf_coffee_suicide_link": {
    "q": "Is coffee bad for your mental health?",
    "short": "On the one thing measured, suicide: among 208,000 US health workers, those drinking a few cups of coffee a day died by suicide about half as often as near non-drinkers.",
    "but": [("These studies only watched people, so they show a link, not that coffee is the reason;",
             "These studies only watched people and measured suicide, not mood, so they show a link, not that coffee is the reason;")]},
  "cl_opi_newborn_withdrawal_esc": {"how": [(0, "with comfort and family care first.", "with comfort first and the family involved in care.")]},
 },
 "w1256_simple.json": {
  "cl_can_arrests_use": {"how": [(1, "but that link vanished without the two states that legalised in 2012.",
                                     "but that link vanished when the two states that legalised in 2012 had their next year left out.")]},
  "cl_can_legal_youth_arrests": {"how": [(1, "Black and White adults' arrests fell by similar percentages; the tests found no clear difference between them.",
                                             "Black and White adults' arrests fell by similar percentages, so the gap did not clearly narrow; Black adults had been arrested at about 3.5 to 4 times White adults' rate.")]},
 },
}

TF = {
 "w1255_simple.json": [
  ("cl_opi_newborn_withdrawal_esc", "statement",
   "Among babies whose results could be measured, the eat, sleep, console approach went with about six days less in hospital than usual care.",
   "In a large US trial, babies cared for with the eat, sleep, console approach stayed in hospital about six days less on average than with usual care."),
 ],
 "w1256_simple.json": [
  ("cl_nic_quit_after_lung_cancer", "why",
   "A 2010 review of 10 studies found about two to three times the risk, after other differences were allowed for.",
   "A 2010 review found about two to three times the risk in the studies that counted deaths, after other differences were allowed for."),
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
