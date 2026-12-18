#!/usr/bin/env python3
"""h34 editor's full read, group A (18 December 2026): apply the fixes in data/verification/v65/h34/editor-full-A.md
to the answers of writers 1551 and 1552 and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h34"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read A)"
SRC = "PMC full text (PubMed Central HTML, fetched by scripts/editor/v65_pmc.py into the h34 scratch folder), read in full"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, loc, locate, extracted, role):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE, "source_read": SRC}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

W1, W2 = INC / "v65_w1551.json", INC / "v65_w1552.json"

C = {
 "cl_alc_semaglutide_drinking": (W1, {
   "statement": [
     ("how much they crave alcohol, but not how often they drink (Hendershot",
      "how much they crave alcohol, with no sign of a change in how often they drink (Hendershot"),
     ("gave results for this test, because the others chose not to drink in it.",
      "had complete results for this test, partly because some chose not to drink in it.")],
   "plain": [
     ("Only about half took the lab test, because the rest chose not to drink in it.",
      "Only about half had full lab-test results, partly because some chose not to drink in it."),
     ("had half the rate of recorded alcohol intoxications, and people with an opioid problem",
      "had half the rate of recorded alcohol intoxications of those not prescribed one, after allowing for some differences, and people with an opioid problem")],
   "grade.risk_of_bias": [
     ("missing for 23 of 48 people, who chose not to drink in the test;",
      "missing for 23 of 48 people, partly because some chose not to drink in the test;")],
   "grade.reasoning": [
     ("craving, but not how often people drink.", "craving, with no sign of a change in how often people drink.")]},
   [],
   "Editor's full read: drinking days 'no sign of a change' (not 'not how often': no evidence of a difference, Results > Weekly Outcomes); only 25 had complete laboratory results 'partly because' some chose not to drink in the test (Statistical Analyses ¶2; 42 of 48 completed through week 9), in the statement, plain and a grade note; plain names the records study's comparison group (those not prescribed one, adjusted); lines: the short answer says 'small trial' (no study length), a how-point names the comparison and the 25 with lab results, another names the comparison for the intoxication rate; the opioid 'false' card no longer judges all trials from the two studies read."),
 "cl_ket_clinic_adverts": (W1, {
   "plain": [
     ("researchers read every web page of all 17 businesses", "researchers read every web page (blogs aside) of all 17 businesses"),
     ("Ten did not say that ketamine for mental health is used off-label,",
      "Ten did not say that their ketamine services were an off-label use,")]},
   [],
   "Editor's full read: plain says blogs were left out of the pages read (Methods) and that ten advertisers did not say their services were off-label use (Results ¶2; Table 2), not that 'ketamine for mental health' is; the matching how-point likewise."),
 "cl_lsd_resilience_job_loss": (W1, {}, [],
   "Editor's full read: the short answer now says it is a survey and gives the comparison without the odds figure (the answer itself unchanged)."),
 "cl_coc_river_shrimp": (W2, {
   "statement": [
     ("and sludge spread on farmland as an unlikely main source.",
      "and sludge spread on farmland as an unlikely main source; from the ratio of cocaine to its main breakdown product in London's river water (another study's figures), the authors propose that cocaine likely reaches UK rivers through combined sewer overflows, leaks from misconnected sewers and cesspit overflow."),
     ("ahead of lidocaine (95; a numbing medicine",
      "ahead of lidocaine (95 by the Conclusion, though the abstract says it too was in all samples; a numbing medicine")],
   "plain": [
     ("small sewage works along the rivers are one possible route.",
      "small sewage works along the rivers, sewer overflows and leaking sewers are possible routes.")]},
   [anchor("miller_2019b", "Results and discussion > Biomonitoring of emerging contaminants across Suffolk catchments > Illicit drugs, drugs of abuse and life-style related compounds, 1st paragraph",
           "input of cocaine into surface waters in the UK is likely due to combined sewer",
           "From the cocaine to benzoylecgonine (its main breakdown product) ratio in London river water over six weeks of daily monitoring, which resembled the ratio in sewage entering treatment works rather than the ratio leaving them (another study's figures), the authors propose that cocaine likely reaches UK surface waters through combined sewer overflow events or leakage from sewer misconnections and cesspit overflow. In the animals here, cocaine accumulated more than benzoylecgonine.",
           "qualifies"),
    anchor("miller_2019b", "Abstract, 1st paragraph",
           "with cocaine and lidocaine being the most frequently detected compounds present in all biota samples",
           "The abstract states that cocaine and lidocaine were the most frequently detected compounds, present in all animal samples (n = 66); the Conclusion gives lidocaine's detection frequency as 95%.",
           "qualifies")],
   "Editor's full read: the authors' own proposal for how cocaine reaches UK rivers (combined sewer overflows, misconnected sewers, cesspit overflow; Illicit drugs ¶1) added to the statement, plain and a how-point (new anchor); lidocaine's 95% named beside the abstract's 'all samples' (new anchor); lines: a cocaine card no longer starts 'That study'; two cards added where re-checks had removed them (ketamine in the river water; seven of the ten compounds found most often linked with illicit drugs or drugs of misuse)."),
 "cl_her_epigenetic_ageing": (W2, {
   "statement": [
     ("which the authors say may have contributed to their null findings;",
      "which the authors say may have contributed to their null findings; the authors add that the comparison group may have had illnesses or exposures, not assessed, that speed up the clock;"),
     ("which had no role in the analysis or publication).",
      "which had no role in the analysis or publication; two authors declare research funding from, salary support from or consulting for drug companies).")],
   "plain": [
     ("Does years of heroin use make your body age faster?", "Do years of heroin use make your body age faster?"),
     ("that opioids may not add to this kind of ageing.",
      "that opioids may not add to this kind of ageing beyond what smoking does (both groups had similar numbers of smokers)."),
     ("The clock also matched real age poorly here,",
      "The comparison group may also have had illnesses or experiences, not checked, that speed up the clock. The clock also matched real age poorly here,")]},
   [anchor("jones_2023c", "Discussion, 3rd paragraph",
           "the control group may have medical conditions or DNAm age-accelerating exposures/experiences that were not assessed",
           "Against the authors' hypothesis, greater age acceleration was found in the control group; the authors say acceleration may be driven by factors not related to opioid use, and that the control group may have had medical conditions or age-accelerating exposures or experiences that were not assessed.",
           "qualifies"),
    anchor("jones_2023c", "Back matter > Declaration of Competing Interest",
           "Dr. Comer has received research funding from BioXcel Therapeutics, Braeburn Pharmaceuticals",
           "Competing interests declared: in the past three years Dr Jones received partial salary support from studies supported by BioXcel Therapeutics and investigator-initiated grants from Merck Pharmaceuticals and the Peter McManus Charitable Trust; Dr Comer received research funding from several drug companies (including BioXcel, Braeburn, Janssen) and consulted for others (including Alkermes, Mallinckrodt, Otsuka); both received honoraria from the World Health Organization; the other authors declare none.",
           "qualifies")],
   "Editor's full read: the authors' own caveat that the comparison group may have had illnesses or exposures, not assessed, that speed the clock (Discussion ¶3) added to the statement and plain (new anchor); the authors' hedge 'beyond what smoking confers' kept in the plain (Discussion ¶4); the authors' declared ties to drug companies named (new anchor); question 'Do years'; lines: a card names its comparison group, another no longer starts 'That study'."),
 "cl_fent_teen_overdose_deaths": (W2, {
   "statement": [
     ("toxicology varies, so new fentanyls may be missed;",
      "toxicology varies, so new fentanyls may be missed; where the evidence could not tell illicit from prescription fentanyl (16% of deaths involving fentanyl), it was counted as illicitly made;")]},
   [anchor("tanz_2022", "Main text, footnote ** (classification of illicitly manufactured fentanyls)",
           "In the absence of sufficient evidence to classify fentanyl as illicit or prescription",
           "Fentanyl was classified as likely illicitly manufactured from toxicology, scene and witness evidence; where the evidence was not enough to classify it as illicit or prescription (16% of deaths involving fentanyl), it was classified as illicit, because the vast majority of fentanyl overdose deaths involve illicit fentanyl; all fentanyl analogs except alfentanil, remifentanil and sufentanil were counted as illicitly manufactured.",
           "qualifies")],
   "Editor's full read: how fentanyl was counted as illicitly made (unclear cases, 16% of deaths involving fentanyl, counted as illicit; footnote **) added to the limits (new anchor); lines: two cards no longer point to 'these records'."),
}

LINES = {
 "w1551_simple.json": {
  "cl_alc_semaglutide_drinking": {
    "short": [(None, "Possibly: in a 9-week trial,", "Possibly: in a small trial,")],
    "how": [
      (0, "People with a drinking problem who were not trying to cut down drank less in a lab drinking test after 8 weeks on semaglutide than on dummy injections.",
          "In a lab drinking test near the end, people with a drinking problem who were not trying to cut down drank less on semaglutide than people on dummy injections; only 25 of the 48 had full results for this test."),
      (3, "had half the rate of recorded alcohol intoxications;", "had half the rate of recorded alcohol intoxications of those not prescribed one, after adjusting;")]},
  "cl_ket_clinic_adverts": {
    "how": [(2, "10 did not say that ketamine for mental health is off-label,", "10 did not say that their ketamine services were off-label use,")]},
  "cl_lsd_resilience_job_loss": {
    "short": "No sign of it: in a US survey of adults out of work, those who had used LSD before had higher odds of severe distress than those who hadn't."},
 },
 "w1552_simple.json": {
  "cl_coc_river_shrimp": {
    "how": [(2, "small sewage works along the rivers are one possible route.",
                "small sewage works along the rivers, sewer overflows and leaking sewers are possible routes.")]},
  "cl_her_epigenetic_ageing": {
    "q": "Do years of heroin use make your body age faster?"},
 },
}

# cards: file -> [(page, exact old statement, {field: (old, new)} | "DELETE" | ("ADD", item))]
TF = {
 "w1551_simple.json": [
  ("prescription-opioids", "A trial has shown that Ozempic-type medicines prevent opioid overdoses.",
   {"statement": ("A trial has shown that Ozempic-type medicines prevent opioid overdoses.",
                  "US health records showing fewer recorded overdoses prove that Ozempic-type medicines prevent opioid overdoses."),
    "why": ("The overdose finding comes from health records, which show only a link. The trial read here was about drinking.",
            "Records show only a link: those prescribed were older, mostly had diabetes and fewer had overdosed before. The authors call for the medicines to be tested as a treatment.")}),
 ],
 "w1552_simple.json": [
  ("cocaine", "That study showed that cocaine in the rivers harms the shrimp.",
   {"statement": ("That study showed that cocaine in the rivers harms the shrimp.",
                  "An English study showed that cocaine in rivers harms river shrimp.")}),
  ("heroin", "In a small New York study, a DNA ageing clock ran no faster in 64 people of African ancestry who had long used heroin.",
   {"statement": ("who had long used heroin.", "who had long used heroin than in 32 who had not.")}),
  ("heroin", "That study settled that heroin does not make the body age faster.",
   {"statement": ("That study settled", "A small New York DNA-clock study settled")}),
  ("fentanyl-and-analogues", "Most young people in these US records who died of an overdose had a known history of using opioids.",
   {"statement": ("Most young people in these US records who died of an overdose had a known history of using opioids.",
                  "In US records of overdose deaths of 10- to 19-year-olds from 2019 to 2021, most had a known history of using opioids."),
    "why": ("Only 35 in 100 had a known history of using opioids.",
            "Only 35 in 100 had a known history of using opioids, which the authors say suggests recent starting or that family and friends did not know.")}),
  ("general", "In 2 of 3 overdose deaths of US 10- to 19-year-olds in these records, someone else was nearby.",
   {"statement": ("In 2 of 3 overdose deaths of US 10- to 19-year-olds in these records, someone else was nearby.",
                  "In US records of overdose deaths of 10- to 19-year-olds, someone else was nearby in 2 of 3 deaths.")}),
  ("ketamine", None, ("ADD", {"claim": "cl_coc_river_shrimp",
     "statement": "In a Suffolk river study, ketamine turned up in the river water as well as in the tiny creatures living in it.",
     "answer": True,
     "why": "The authors found ketamine often in both the creatures and the water, at tiny levels. Harm to the creatures was not measured."})),
  ("benzodiazepines", None, ("ADD", {"claim": "cl_coc_river_shrimp",
     "statement": "In one English river study, 7 of the 10 chemicals found most often in tiny river creatures were linked with illegal drugs or drugs people misuse.",
     "answer": True,
     "why": "They included cocaine, ketamine and alprazolam, from 15 sites in Suffolk. The levels were tiny and harm was not measured."})),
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
            if f == "grade.reasoning":
                c["grade"]["reasoning"] = rep(c["grade"]["reasoning"], o, n, f"{cid}.{f}")
            elif f.startswith("grade."):
                dom = c["grade"]["domains"][f.split(".", 1)[1]]
                dom["note"] = rep(dom["note"], o, n, f"{cid}.{f}")
            else:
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
                    if i is None: L[f] = rep(L[f], o, n, f"{cid}.{f}")
                    else: L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")
        for f in ("q", "short"):
            print(cid, f, len(L[f].split()), "words")

for fn, items in TF.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for page, st, fs in items:
        if isinstance(fs, tuple) and fs[0] == "ADD":
            if any(t["statement"] == fs[1]["statement"] for t in d["tf"][page]): sys.exit(f"card {page}: already there")
            d["tf"][page].append(fs[1]); continue
        hits = [t for t in d["tf"][page] if t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
        if fs == "DELETE":
            d["tf"][page].remove(hits[0]); continue
        for f, (o, n) in fs.items():
            hits[0][f] = rep(hits[0][f], o, n, f"card {page}.{f}")

for p, d in out.items():
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("wrote", p.relative_to(R))
