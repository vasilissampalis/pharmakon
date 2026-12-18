#!/usr/bin/env python3
"""h36 editor's full read, group A (18 December 2026): apply the fixes in data/verification/v65/h36/editor-full-A.md
to three new answers (w1651: one; w1652: two), to the part of cl_alc_heart_heavy_days that writer 1651's patch added
(Bala et al., 2014), and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h36"; CL = R / "data/claims"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read A)"
SRC = "PMC HTML full text (all sections; figures not read)"
T = pathlib.Path("/home/claude/v65-scratch/h36/text")


def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)


def anchor(ref, loc, locate, extracted, role):
    txt = (T / ref / "pmc.txt").read_text(encoding="utf-8")
    if locate not in txt: sys.exit(f"locate not in {ref}: {locate!r}")
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": SRC}


def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"


DAY105_AA = "Day 105 | 12 | 16.7 (12.26) | –7.8 (13.63) | −0.59 | 41.7"

C = {
 "cl_gen_psa_legal_highs_deaths": (INC / "v65_w1651.json", {
   "statement": [
    ("Deaths in which synthetic cannabinoids were found went from 38 to 157 and with anxiolytics or sedatives (the rise mostly etizolam) from 39 to 76, while those with novel stimulants fell from 36 to 8.",
     "Detections of synthetic cannabinoids went from 38 to 157 and of anxiolytics or sedatives (the rise mostly etizolam) from 39 to 76, while those of novel stimulants fell from 36 to 8 (the paper's Table 1 heads these counts as numbers of deaths, but by class they add up to its 363 detections, and one death can hold several; editors' sums)."),
    ("of 15 years of the same register (Rock et al., 2026; Frontiers in Pharmacology; renamed the National Programme on Substance Use Mortality;",
     "of 15 years of the same register (Rock et al., 2026; Frontiers in Pharmacology; here called the National Programme on Substance Use Mortality, its database still named NPSAD in the methods;"),
    ("found that substances under international control before 2007 ('classical' drugs such as heroin, cocaine and cannabis) were found in the vast majority of deaths throughout.",
     "found that, in the deaths with opioids, stimulants or cannabinoids it studied, substances under international control before 2007 ('classical' drugs such as heroin, cocaine and cannabis) were found in the vast majority throughout."),
    ("peaking at 87 detections in 2018 and 112 in 2021, and fell to",
     "peaking at 87 detections in 2018 and 112 in 2021 (by the editors' sum of the paper's Table 3, 2020 had 89, more than 2018: 2018 was a first peak and 2021 the highest), and fell to"),
    ("They conclude that laws in producer countries are the most effective way to cut NPS in the UK,",
     "They write that UK controls, though mostly enacted earlier, appear to have had limited impact on NPS in deaths, while falls matched Chinese controls more closely, and conclude that laws in producer countries are the most effective way to reduce the NPS available in the UK,")],
   "plain": [
    ("Not in UK death records.", "Not in death records from England, Wales and Northern Ireland."),
    ("which the authors think may partly be people going back to older drugs;",
     "which the authors think may partly be people turning or returning to older stimulants;"),
    ("found that synthetic cannabinoids were found in deaths most often in 2018 and 2021, years after the UK ban,",
     "found that detections of synthetic cannabinoids in deaths peaked in 2018 and again in 2021, years after the UK ban,")],
   "magnitude": [
    ("By class: synthetic cannabinoids 38 and 157;", "By class (detections; the paper's Table 1 heads them as deaths): synthetic cannabinoids 38 and 157;"),
    ("synthetic cannabinoid detections 87 (2018), 112 (2021),", "synthetic cannabinoid detections 87 (2018), 89 (2020, editors' sum of Table 3), 112 (2021),")],
   "population": [("(later Substance Use Mortality)", "(called Substance Use Mortality in the second study)")]},
   [anchor("deen_2021", "Results > Types of NPS, 1st paragraph; Table 1, drug-class rows",
           "SCRAs (53.7% of detections, n = 195/363)",
           "Detections by class over the six years: SCRAs 195 of 363 (53.7%), anxiolytics/sedatives 115 (31.7%), stimulants 44 (12.1%), opioids 7 (1.9%), hallucinogens 2 (0.6%). Table 1's counts by class before and after the Act, headed 'Number of deaths', add up to these detection totals (38 + 157 = 195; 39 + 76 = 115; 36 + 8 = 44; editors' sums), so they count detections, and one death can hold several.",
           "qualifies"),
    anchor("rock_2026", "Table 3, synthetic cannabinoid rows",
           "Detections of cannabinoids in deaths reported to the NPSUM 2007–2022",
           "Table 3 gives synthetic cannabinoid detections by year from 2012 to 2022; by the editors' sum of its rows they total 488 and run 2, 3, 12, 18, 19, 69, 87, 63, 89, 112 and 14 from 2012 to 2022, so 2020 (89) had more than the first peak the text names in 2018 (87).",
           "qualifies"),
    anchor("rock_2026", "Introduction > Chinese legislative control of NPS, 1st paragraph",
           "a set of generic controls on many SCRA structural families in May 2021",
           "China enacted controls on many specified NPS, a broad generic ban on fentanyl derivatives in May 2019 and a set of generic controls on many synthetic cannabinoid structural families in May 2021.",
           "supports"),
    anchor("rock_2026", "Methods > National programme on substance use mortality (NPSUM), 2nd paragraph",
           "All drugs detected by toxicological testing of post-mortem samples are entered on the NPSAD database",
           "All drugs detected by toxicological testing of post-mortem samples, except caffeine and nicotine, are entered on the programme's database, which the methods call the NPSAD database.",
           "qualifies")],
   "Editor's full read: Deen et al.'s counts by class are detections (they add up to the 363 detections; new anchor, Results > Types of NPS, 1st paragraph), not deaths, in the statement, magnitude and a card; Rock et al.'s synthetic cannabinoid detections were not highest in 2018 (2020 had 89 by the editors' sum of Table 3; new anchor), so the plain says 'peaked in 2018 and again in 2021'; 'renamed' (no anchor) is the register as the second paper calls it, its database still NPSAD (new anchor); 'classical' substances dominated in the deaths with opioids, stimulants or cannabinoids studied; Rock et al.'s finding that UK controls appear to have had limited impact added beside their conclusion, which is about the NPS available; China's May 2021 date anchored (new anchor); the short, plain and two cards name England, Wales and Northern Ireland, not the UK, for Deen et al.'s records; 'going back to older drugs' is the authors' 'turning or returning' to established stimulants (plain, a how-point, a card)."),
 "cl_alc_heart_heavy_days": (CL / "alcohol.json", {
   "statement": [("funded by the US National Institutes of Health; one group, not randomised)",
                  "funded by the US National Institutes of Health; one drinking group with matched controls given juice, not randomised)")],
   "plain": [
    ("in healthy US adults, after one heavy session,", "in healthy adults at one US medical school, after one heavy session,"),
    ("women had higher levels than men.", "women had higher blood alcohol and toxin levels than men (the toxin significantly so at 4 hours).")],
   "population": [("25 healthy US adults without alcohol use disorder in one laboratory study (Bala et al., 2014)",
                   "25 healthy adults without alcohol use disorder in one laboratory study at a US medical school (Bala et al., 2014)")]},
   [],
   "Editor's full read of the part added from Bala et al. (2014): the study had matched controls given juice (not 'one group'); the paper names a US medical school, not where the volunteers came from; women's higher levels were of blood alcohol and the toxin, the toxin significantly only at 4 hours (plain and a how-point); the test-tube toxin levels are the ones 'the authors call comparable', in blood from 4 people (a how-point)."),
 "cl_can_metals_blood": (INC / "v65_w1652.json", {
   "statement": [
    ("than the 4,666 adults who used neither (no marijuana in the past 30 days and no tobacco),",
     "than the 4,666 adults who used neither (no marijuana in the past 30 days and no tobacco; 47% of them had used marijuana at some time),"),
    ("but no longer significantly so once seafood eating was allowed for.",
     "but no longer significantly so once seafood eating was allowed for, though still higher.")],
   "plain": [
    ("against 4,666 who used neither.", "against 4,666 who had used neither in the past month (about half of them had used cannabis at some time)."),
    ("compared with people who had not used for over a year.", "compared with people who had never used or not for over a year.")]},
   [anchor("mcgraw_2023", "Results, 1st paragraph; Table 1, row 'Ever marijuana use'",
           "used neither marijuana nor tobacco currently, 47% had used marijuana in their lifetime",
           "Of the reference group, who used neither marijuana nor tobacco currently (4,666), 47% had used marijuana in their lifetime (Table 1: 1,816, weighted 47.0%).",
           "qualifies")],
   "Editor's full read: the comparison group included people who had used marijuana before (47% in their lifetime; new anchor, Results, 1st paragraph), now said in the statement and plain; the recency comparison group includes people who never used marijuana (plain, a how-point); the mercury estimate stayed positive after the seafood adjustment; the question no longer says 'smoking', as the survey did not record how cannabis was taken."),
 "cl_dmt_depression_iv_trial": (INC / "v65_w1652.json", {
   "statement": [
    ("had 47 side effects judged possibly related to treatment, 15 of them mild and 10 moderate,",
     "had 47 side effects judged possibly related to treatment, mild in 15 people and moderate in 10,"),
    ("46.7% met the response mark (30 assessed);",
     "46.7% met the response mark (30 assessed), while in the group given DMT first the fall at three months (7.8 points, 12 assessed) was smaller than at two weeks (11.0);")],
   "plain": [("and people with psychosis in the family or serious past suicide attempts were left out.",
              "and people with psychosis in themselves or close family, or serious past suicide attempts, were left out.")]},
   [anchor("erritzoe_2026", "Table 2, row 'Day 105' (AA group, stage 2, DMT after active)", DAY105_AA,
           "In the group given DMT first and offered a second dose (AA), at day 105: 12 assessed, mean MADRS 16.7, mean change from baseline −7.8, response 41.7%; at day 14 the same group's change was −11.0.",
           "qualifies")],
   "Editor's full read: the 15 and 10 are people with mild and moderate side effects, not side effects; the group given DMT first fell 7.8 points at three months against 11.0 at two weeks (new anchor, Table 2); the exclusion was psychosis in the person or close family (plain, a how-point); a card names the trial's group (depression that earlier treatments had not eased)."),
}

LINES = {
 "w1651_simple.json": {
  "cl_gen_psa_legal_highs_deaths": {
   "short": "No. In coroners' records for England, Wales and Northern Ireland, deaths with 'legal highs' found more than doubled in the three years after the 2016 ban: 202 against 91.",
   "how": [(1, "the authors think the ban may have pushed some people back to older drugs,",
            "the authors think the ban may have led some people to turn or return to older stimulants,")]},
  "cl_alc_heart_heavy_days": {
   "how": [(2, "women had higher levels than men.", "women had higher levels than men, significantly at 4 hours."),
           (3, "In test tubes, blood exposed to similar toxin levels made more inflammation signals;",
            "In test tubes, blood from 4 people, exposed to toxin levels the authors call comparable, made more inflammation signals;")]},
 },
 "w1652_simple.json": {
  "cl_can_metals_blood": {
   "q": "Is weed free of toxic metals like lead?",
   "how": [(1, "compared with people who had not used it for over a year,", "compared with people who had never used it or not for over a year,")]},
  "cl_dmt_depression_iv_trial": {
   "how": [(3, "people with psychosis in the family or serious past suicide attempts were left out,",
            "people with psychosis in themselves or close family, or serious past suicide attempts, were left out,")]},
 },
}

TF = {
 "w1651_simple.json": [
  ("general", "After the UK banned all 'legal highs' in 2016, UK deaths in which they were found fell.",
   {"statement": ("UK deaths in which they were found fell.", "deaths in which they were found fell in England, Wales and Northern Ireland.")}),
  ("synthetic-cannabinoids", "In UK death records, synthetic cannabinoids found in deaths fell soon after the UK's 2016 ban on 'legal highs'.",
   {"why": ("Deaths with them found rose after the ban,", "Detections of them in deaths rose after the ban,")}),
  ("synthetic-cathinones", "When new stimulants such as cathinones turned up less in UK drug deaths, fewer deaths involved stimulants of any kind.",
   {"why": ("The authors think the ban may have pushed some people back to older drugs.",
            "The authors think the ban may have led some people to turn or return to older stimulants.")}),
  ("cocaine", "In UK death records, deaths in which cocaine was found rose after the 2016 ban on 'legal highs'.",
   {"statement": ("In UK death records, deaths in which cocaine was found rose after the 2016 ban on 'legal highs'.",
                  "In death records from England, Wales and Northern Ireland, deaths in which cocaine was found rose after the UK's 2016 ban on 'legal highs'.")}),
 ],
 "w1652_simple.json": [
  ("dmt-ayahuasca", "In a small trial in adults with depression, one DMT session with therapy lowered depression scores more than a dummy session did.",
   {"statement": ("In a small trial in adults with depression,", "In a small trial in adults whose depression earlier treatments had not eased,")}),
 ],
}

out = {}
for cid, (p, fields, new, log) in C.items():
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    hits = [x for x in d if x["id"] == cid]
    if len(hits) != 1: sys.exit(f"{cid}: {len(hits)} claims")
    c = hits[0]
    for f, pairs in fields.items():
        for o, n in pairs:
            c[f] = rep(c[f], o, n, f"{cid}.{f}")
    c["evidence"].extend(new)
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

for fn, claims in LINES.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for cid, fs in claims.items():
        L = d["claims"][cid]
        for f, v in fs.items():
            if isinstance(v, str):
                L[f] = v
            else:
                for i, o, n in v:
                    L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")

for fn, items in TF.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for page, st, fs in items:
        hits = [i for i, t in enumerate(d["tf"][page]) if t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
        for f, (o, n) in fs.items():
            d["tf"][page][hits[0]][f] = rep(d["tf"][page][hits[0]][f], o, n, f"card {page}.{f}")

for fn in ("w1651_simple.json", "w1652_simple.json"):
    for cid, L in out[H / fn]["claims"].items():
        print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words")

for p, d in out.items():
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("wrote", p.relative_to(R))
