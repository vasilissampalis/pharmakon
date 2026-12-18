#!/usr/bin/env python3
"""h31 editor's full read, group D (18 December 2026): apply the fixes in data/verification/v65/h31/editor-full-D.md
to the answers of writers 1407 and 1408, their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h31"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read D)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

# claim id -> (file, {field: [(old, new)]}, new anchors, changelog, {anchor index: [(old, new)]} narrowing only)
C = {
 "cl_alc_beer_mosquitoes": ("v65_w1407.json", {
   "statement": [("Men differed a good deal in how strongly they drew mosquitoes, but beer raised the pull consistently across them, as the authors state.",
                  "Men differed in how strongly they drew mosquitoes, but despite these differences, the authors state, beer consistently increased the men's pull on mosquitoes.")]},
   [], "Editor's full read: the men's differences are given as the paper does ('varied with the volunteer tested'), without 'a good deal', and the consistent rise after beer as the authors' statement despite those differences, not as a rise in every man.",
   {}),
 "cl_caf_doping_samples": ("v65_w1407.json", {
   "statement": [("which the authors suggest could reflect women's lower body weight, not tested here.",
                  "which, in the authors' opinion, could come from women taking in more caffeine for their body weight without meaning to, as women athletes tend to weigh less; this was not tested here.")],
   "plain": [("Levels were highest in cycling, rowing, triathlon and athletics, and lowest",
              "In 2015, levels were highest in cycling, rowing, triathlon and athletics, and lowest"),
             ("it can come from everyday coffee, tea, cola or medicines.",
              "it can come from everyday food, drinks or medicines.")]},
   [anchor("aguilarnavarro_2019", "1. Introduction, 1st paragraph",
           "artificially included in dietary and sports supplements, over-the-counter medications, and beverages",
           "Caffeine is naturally present in a variety of foods and drinks, and is also added to dietary and sports supplements, over-the-counter medicines and drinks.",
           "qualifies", "PMC full text PMC6412495")],
   "Editor's full read: the women's share at the highest levels keeps the authors' own reading (in their opinion, larger amounts for body weight taken without meaning to; anchor 8 narrowed to the paper's 'unintended'); the everyday sources of caffeine are those the paper names (foods, drinks, medicines; new anchor, Introduction, 1st paragraph), not coffee, tea or cola (plain, but); the plain dates the sports ranking to 2015.",
   {8: [("the authors' opinion is that this could result from larger doses relative to body weight,",
         "the authors' opinion is that this could result from the unintended intake of larger doses relative to body weight,")]}),
 "cl_gen_antipsychotics_no_psychosis": ("v65_w1407.json", {
   "statement": [("except those with dementia or ADHD, who received them for relatively long periods (amounts not given here).",
                  "except those with dementia or ADHD, who received them for relatively long periods; the authors add that people with depression, anxiety, personality or sleep disorders still received substantial amounts for relatively long periods, and elsewhere that amounts and durations did not differ greatly by the likely reason (amounts not given here).")],
   "plain": [("Prescribing was more common among women, people over 80 and people in the most deprived areas.",
              "Prescribing was more common among women, people over 80 and people in the most deprived areas. The authors note that people with depression, anxiety, personality or sleep problems still got substantial amounts for fairly long periods.")]},
   [anchor("marston_2014", "Discussion, 4th and 6th paragraphs",
           "people with depression, anxiety, personality and sleep disorders still received substantial doses",
           "The authors write that median daily doses and durations tended to be slightly greater in people with a serious mental illness diagnosis (especially schizophrenia), but that people with depression, anxiety, personality and sleep disorders still received substantial doses for relatively long periods; they also write that there were no major differences in median doses and duration of treatment according to the likely indication.",
           "qualifies", "PMC full text PMC4281533")],
   "Editor's full read: the harm the authors name was left out: people with depression, anxiety, personality or sleep disorders still received substantial amounts for relatively long periods, and amounts and durations did not differ greatly by likely reason (Discussion, 4th and 6th paragraphs; new anchor), in the statement and the plain; no amounts are given.",
   {}),
 "cl_opi_leftover_after_surgery": ("v65_w1408.json", {
   "statement": [("Bicket et al., 2017, read as the author manuscript in PubMed Central)",
                  "Bicket et al., 2017, read as the author manuscript in PubMed Central; one author, Dr Alexander, reports chairing a US Food and Drug Administration advisory committee, paid consulting for PainNavigator, a pain-management start-up, and for QuintilesIMS, and a seat on a QuintilesIMS scientific advisory board; the other four declare no conflict of interest)")],
   "plain": [("Most people who stopped early said their pain was under control.",
              "Where people were asked why, most said their pain was under control."),
             ("and few said they got rid of them in a recommended way.",
              "and in the five studies that asked about getting rid of them, few said they used, or even considered, a recommended way.")]},
   [anchor("bicket_2017", "Acknowledgments, 1st paragraph; Supplementary Material, Conflict of Interest note",
           "serves as a paid consultant to PainNavigator, a mobile startup",
           "Dr Alexander is Chair of the FDA's Peripheral and Central Nervous System Advisory Committee, a paid consultant to PainNavigator (a mobile start-up to improve patients' pain management) and to QuintilesIMS, and serves on a QuintilesIMS Health scientific advisory board; Mark Bicket, Jane Long, Peter Pronovost and Christopher Wu declare no conflict of interest related to the manuscript.",
           "qualifies", "PMC full text PMC5701659 (author manuscript; tables and figures not in the text)")],
   "Editor's full read: the disposal figures come from five studies, not from the two that described storage, and 4 to 9 in 100 'considered or employed' a recommended method (plain, but, a how-point, a card); reasons were asked in three types of operation only (plain); the storage card speaks of people's opioid pills, not only leftovers; the statement names one author's declared consulting and advisory roles (new anchor, Acknowledgments).",
   {}),
 "cl_can_legal_pressure_treatment": ("v65_w1408.json", {
   "plain": [("So the study shows that people under legal pressure did not do worse here, not that the pressure itself helped.",
              "So the study shows that people under legal pressure finished treatment more often here, not that the pressure itself helped.")]},
   [], "Editor's full read: the plain no longer says people under legal pressure 'did not do worse': they were more often discharged for breaking rules and slightly less often abstinent in their last month of treatment; it says they finished treatment more often.",
   {}),
}

LINES = {
 "w1407_simple.json": {
  "cl_caf_doping_samples": {
    "but": [("it can come from everyday coffee, tea or cola, and the samples come from one country.",
             "it can come from everyday food, drinks or medicines, and the samples come from one country.")]},
 },
 "w1408_simple.json": {
  "cl_opi_leftover_after_surgery": {
    "but": [("In the two studies that asked, most people kept leftover pills somewhere not locked, and few got rid of them in a recommended way;",
             "In the two studies that asked, most people kept their pills somewhere not locked, and in five studies few used, or even considered, a recommended way to get rid of them;")],
    "how": [(2, "73 to 77 in 100 said they kept their opioids somewhere not locked; only 4 to 9 in 100 said they used or considered",
                "73 to 77 in 100 said they kept their opioids somewhere not locked; in five studies, only 4 to 9 in 100 said they used or considered")]},
 },
}

TF = {
 "w1408_simple.json": [
  ("cl_opi_leftover_after_surgery", "statement", "most people kept their leftover opioid pills from surgery locked away.",
   "most people kept their opioid pills from surgery locked away."),
  ("cl_opi_leftover_after_surgery", "why", "Few said they got rid of leftover pills in a recommended way.",
   "In five studies, few said they used, or even considered, a recommended way to get rid of leftover pills."),
 ],
}

out = {}
for cid, (fn, fields, new, log, narrow) in C.items():
    p = INC / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs:
            c[f] = rep(c[f], o, n, f"{cid}.{f}")
    for i, pairs in narrow.items():
        for o, n in pairs:
            c["evidence"][i]["extracted"] = rep(c["evidence"][i]["extracted"], o, n, f"{cid}.evidence[{i}]")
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
                    L["how"][i] = rep(L["how"][i], o, n, f"{cid}.how[{i}]")
            else:
                for o, n in v: L[f] = rep(L[f], o, n, f"{cid}.{f}")
        if len(L["short"].split()) > 30: sys.exit(f"{cid}: short has {len(L['short'].split())} words")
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
