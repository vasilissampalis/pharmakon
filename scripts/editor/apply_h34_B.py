#!/usr/bin/env python3
"""h34 editor's full read, group B (18 December 2026): apply the fixes in data/verification/v65/h34/editor-full-B.md
to six answers (w1553: three; w1554: three), their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h34"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read B)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

SRC = "PMC HTML full text (all sections; figures not read)"

# claim id -> (file, {field: [(old, new)]}, new anchors, changelog); "grade.<domain>" edits that domain's note, "grade.reasoning" the reasoning
C = {
 "cl_aya_church_alcohol_tobacco": ("v65_w1553.json", {
   "statement": [
    ("Members of a Brazilian church that drinks ayahuasca in its rituals had alcohol and tobacco use disorders several times less often than people in a national survey, although more of them had ever drunk or smoked;",
     "Alcohol and tobacco use disorders were several times less common among members of a Brazilian church that drinks ayahuasca in its rituals than in a national survey, although more members aged 25 and over had ever drunk or smoked;"),
    ("open to self-selection and recall bias, as the authors say;",
     "open to self-selection and recall bias, as the authors say; the church's own Scientific Committee and medical department contacted the temples, gathered the lists of volunteers and told members about the survey;")],
   "plain": [
    ("Members over 25 were more likely than other Brazilians to have ever drunk or smoked,",
     "Members aged 25 and over were more likely than other Brazilians to have ever drunk or smoked,")]},
   [anchor("barbosa_2018", "Methods > Recruitment procedures, 1st paragraph",
           "contacted local UDV temples to explain the study goals and gather a list of volunteers",
           "The researchers obtained authorization from the UDV central leadership and approval from the UDV Scientific Committee; the UDV's Scientific Committee and Medical Scientific Department (DEMEC) then contacted local temples to explain the study goals and gather a list of volunteers, and local DEMEC officers informed members about the survey, explaining that participation was voluntary.",
           "qualifies", SRC)],
   "Editor's full read: use disorders 'less common', not 'less often' (a share of members, not how often), in the statement and a card; lifetime drinking and smoking higher only from age 25 (statement, plain); the church's committees recruited the volunteers, now a stated limit (new anchor, Methods > Recruitment procedures, 1st paragraph); a how-point gives the editors' 9 in 100, not 1 in 10."),
 "cl_alc_wine_glass_size": ("v65_w1553.json", {
   "statement": [
    ("the glass changed every fortnight over eight fortnights (standard 300 mL, larger 370 mL and smaller 250 mL glasses of the same design, each of the larger and smaller used for two fortnights, in a fixed order, not at random),",
     "the glass changed every fortnight over eight fortnights, in repeated periods with the standard 300 mL glass and periods in which a larger 370 mL or a smaller 250 mL glass of the same design replaced it,"),
    ("The design is at higher risk of bias than a randomized experiment, as the authors say;",
     "The design is at higher risk of bias than an experimental design, as the authors say;"),
    ("measurements of 411 wine glasses used or sold in England from 1700 to 2017,",
     "measurements of 411 wine glasses available or sold in England from 1700 to 2017,"),
    ("(Zupan et al., 2017, BMJ; two authors shared with the bar study;",
     "(Zupan et al., 2017, BMJ; by authors who call the bar study their own earlier study;")],
   "population": [("411 wine glasses used or sold in England from 1700 to 2017", "411 wine glasses available or sold in England from 1700 to 2017")],
   "plain": [
    ("found they now hold about seven times as much, most of the growth since the 1990s.",
     "found they now hold about seven times as much, growing fastest since the 1990s."),
    ("But this was one venue, the glasses were not switched at random, one big-glass fortnight fell at Easter,",
     "But this was one venue, the authors say swapping glasses this way is less reliable than a true experiment, one big-glass fortnight fell at Easter,")],
   "grade.risk_of_bias": [("Glass sizes switched in a fixed order, not at random, in one venue,",
                           "A reversal design the authors rate at higher risk of bias than an experimental design, in one venue,")],
   "grade.reasoning": [("A non-randomized field study and a descriptive series start low;",
                        "A field study with a reversal design and a descriptive series start low;")]},
   [],
   "Editor's full read: the statement names only what the design anchor carries (eight fortnights, standard-glass periods and larger- or smaller-glass periods); the order and 'not at random' are gone from the statement, plain, rate and grade note, which give the authors' own limit (higher risk of bias than an experimental design); glasses 'available or sold', as in the paper; the second paper's authors call the bar study their own (no count of shared authors); 'most of the growth since the 1990s' is 'growing fastest since the 1990s'; a card no longer points to 'that' study."),
 "cl_opi_ambulance_race_pain": ("v65_w1553.json", {
   "statement": [
    ("agencies that never recorded a pain score or never gave an opioid or ketamine were left out.",
     "agencies that never recorded a pain score or never gave an opioid or ketamine were left out. The authors add that limiting the study to injuries may bias the results toward no difference, since gaps seem smaller in emergency departments when pain is easy to see, and that the American Indian and Alaska Native results may partly reflect a small group that may be clustered where race is often not recorded.")],
   "plain": [
    ("American Indian and Alaska Native patients also got these medicines less often, and were the least likely to have their pain recorded at all.",
     "American Indian and Alaska Native patients also had about half the odds of getting these medicines, and the lowest odds of having their pain recorded at all.")]},
   [anchor("brunson_2023", "Methods, 1st paragraph",
           "The prespecified statistical analysis plan was registered at Open Science Foundation.",
           "The study followed the STROBE reporting guideline; its prespecified statistical analysis plan was registered at the Open Science Foundation; the Stanford University institutional review board approved the protocol and a waiver of informed consent.",
           "qualifies", SRC),
    anchor("brunson_2023", "Discussion, 1st paragraph",
           "This may bias our results toward the null",
           "To reduce bias in subjectively painful conditions the authors limited the study to acute traumatic injuries, which they say may bias the results toward the null, as racial and ethnic disparities seem less apparent in the emergency department when fractures and conditions more easily identified as painful are present.",
           "qualifies", SRC),
    anchor("brunson_2023", "Discussion, 4th paragraph",
           "but also statistical bias in that they comprise a small percentage of the US population",
           "American Indian or Alaskan Native patients appear most disadvantaged relative to White patients in both pain score recording and pain medication; the authors say this may be due to many factors, including racial bias, but also statistical bias, as they are a small share of the US population and may be clustered in areas with low rates of recording race.",
           "qualifies", SRC)],
   "Editor's full read: odds as odds for American Indian and Alaska Native patients (plain); two limits the authors name added (limiting the study to injuries may bias toward no difference; the American Indian and Alaska Native results may partly reflect a small group clustered where race is often not recorded), with the registered analysis plan, as three new anchors (Methods ¶1; Discussion ¶1 and ¶4); three cards no longer point to 'that' study or speak of all US paramedics, and one carries the authors' caveat."),
 "cl_mdma_meth_connection": ("v65_w1554.json", {
   "statement": [
    ("then had a 45-minute casual 'small talk' conversation", "then had a 45-minute casual small-talk conversation"),
    ("the other methamphetamine (19 people, almost none with past MDMA use);", "the other methamphetamine (19 people, few with past MDMA use);"),
    ("while 'how close did you feel to your partner' (6.4 against 4.9, p = 0.08)", "while how close they felt to their partner (6.4 against 4.9, p = 0.08)"),
    ("The authors had expected the effect only after MDMA and call the methamphetamine result surprising.",
     "The authors had expected the effect only after MDMA and call the methamphetamine result surprising, since methamphetamine is known mainly as a treatment for ADHD and obesity and for its potential for misuse."),
    ("ratings of feeling 'high', of disliking the drug", "ratings of feeling high, of disliking the drug")],
   "plain": [
    ("Methamphetamine, better known as a stimulant than as a 'love drug', made people",
     "Methamphetamine, known mainly as a medicine for ADHD and obesity and for its potential for misuse, made people"),
    ("ecstasy's rise in feeling close was smaller and not clear.", "ecstasy's rise in feeling close was not clear.")]},
   [],
   "Editor's full read: the statement and plain hold no quotation (three quoted item names and 'love drug' reworded); 'few', the paper's word, for past MDMA use in the methamphetamine study; what methamphetamine is known for, as the paper says (anchor 19), in the statement and plain; the plain no longer compares the two drugs' closeness rises across separate studies; the short answer no longer implies MDMA clearly raised closeness; a how-point says 'more or better talk'; the oxytocin card (weak, pointing to 'that' study) is replaced by one on methamphetamine and closeness."),
 "cl_benzo_who_prescribes": ("v65_w1554.json", {
   "statement": [
    ("Among visits to psychiatrists the share did not change (29.6% to 30.2%),",
     "Among visits to psychiatrists the share showed no clear change (29.6% to 30.2%),"),
    ("and did not change for insomnia (26.9% to 25.6%).", "and showed no clear change for insomnia (26.9% to 25.6%, with a wide interval)."),
    ("The authors set these findings beside a rise in deaths from benzodiazepine overdose (0.6 to 4.4 per 100 000 adults from 1999 to 2016) and the greater risks",
     "The authors set these findings beside a rise in deaths from benzodiazepine overdose (0.6 to 4.4 per 100 000 adults from 1999 to 2016), benzodiazepines' part in emergency department visits, falls and fractures, road crashes and problems with thinking, and the greater risks")],
   "plain": [
    ("At psychiatrists the share stayed the same;", "At psychiatrists the share showed no clear change;"),
    ("at visits for sleep problems it did not change;", "at visits for sleep problems it showed no clear change;"),
    ("a mix that the authors, citing other studies, say carries greater risks.",
     "a mix that the authors, citing other studies, say carries greater risks; they also cite a rise in deaths from benzodiazepine overdose.")]},
   [],
   "Editor's full read: 'showed no clear change', not 'did not change', for psychiatrists and insomnia (statement, plain, how-points); the harms the paper cites second-hand (emergency visits, falls and fractures, road crashes, thinking problems; anchor 8) added to the statement, and the overdose deaths to the plain; how_src now has one entry per how-point."),
 "cl_psi_cocaine": ("v65_w1554.json", {
   "statement": [
    ("Further: people with other current psychiatric disorders,",
     "Further: as the methods state, no power calculation was done before the trial and no correction was made for testing several outcomes; people with other current psychiatric disorders,")],
   "plain": [
    ("No serious treatment-related side effects happened, though more people on psilocybin had high blood pressure, distress or crying during the session.",
     "No serious treatment-related side effects were recorded, but 13 of 20 people given psilocybin had a side effect, against 2 of 20 on the comparison pill, most often high blood pressure, distress or crying, mostly during the session; one had passive suicidal thoughts more than a month later, after going back to cocaine, which the team did not count as related to the drug.")]},
   [anchor("hendricks_2026", "Methods > Statistical Analysis, 1st paragraph",
           "No power calculations were conducted before study initiation.",
           "No power calculations were conducted before the study began, and no multiplicity adjustments were applied; unadjusted 2-sided P values of .05 or lower were considered significant.",
           "qualifies", SRC)],
   "Editor's full read: the harms stated plainly in the plain (13 of 20 against 2 of 20, the most common, and the later passive suicidal thoughts the team did not count as related); 'were recorded', not 'happened'; no power calculation and no correction for several outcomes added as a limit (new anchor, Methods > Statistical Analysis, 1st paragraph); three cards stand alone (no 'the trial' without context)."),
}

# lines: file -> claim -> field -> whole new value (str) or [(index, old, new)] for lists
LINES = {
 "w1553_simple.json": {
  "cl_aya_church_alcohol_tobacco": {
    "how": [(2, "About 1 in 10 members who answered said", "About 9 in 100 members who answered said")]},
  "cl_alc_wine_glass_size": {
    "rate": "Very low: one venue, glasses swapped every two weeks rather than in a true experiment, and sales counted rather than drinking."},
 },
 "w1554_simple.json": {
  "cl_mdma_meth_connection": {
    "short": "No, not in one lab: methamphetamine, like ecstasy, made healthy young adults like a stranger more after small talk, and it made them feel closer, in two small studies.",
    "how": [(3, "The authors suggest more talking, not a deeper bond, may explain the closeness.",
                "The authors suggest more or better talk, not a deeper bond, may explain the closeness.")]},
  "cl_benzo_who_prescribes": {
    "how": [(0, "at psychiatrists the share did not change.", "at psychiatrists the share showed no clear change."),
            (1, "and for sleep problems it did not change.", "and for sleep problems it showed no clear change.")],
    "how_src": [["agarwal_2019"], ["agarwal_2019"], ["agarwal_2019"], ["agarwal_2019"]]},
 },
}

# cards: file -> list of (page, current statement, {field: (old, new)} or {"_whole": new card})
TF = {
 "w1553_simple.json": [
  ("dmt-ayahuasca", "In a big Brazilian survey, members of an ayahuasca church had drink problems far less often than people nationally.",
   {"statement": ("members of an ayahuasca church had drink problems far less often than people nationally.",
                  "far fewer members of an ayahuasca church had a drink problem than people nationally.")}),
  ("alcohol", "In that bar-restaurant study, smaller wine glasses clearly cut the wine sold.",
   {"statement": ("In that bar-restaurant study,", "In a study in one English bar-restaurant,")}),
  ("prescription-opioids", "In that study, Black patients missed out on opioids mainly because paramedics did not record their pain.",
   {"statement": ("In that study, Black patients missed out on opioids mainly because paramedics did not record their pain.",
                  "In US ambulance records, Black patients in severe pain missed out on an opioid or ketamine mainly because paramedics did not record their pain.")}),
  ("ketamine", "In US ambulances, most injured people in severe pain were given an opioid or ketamine.",
   {"statement": ("In US ambulances,", "In US ambulance records,")}),
  ("general", "American Indian and Alaska Native patients were the least likely to have their pain recorded by US paramedics.",
   {"statement": ("American Indian and Alaska Native patients were the least likely to have their pain recorded by US paramedics.",
                  "In US ambulance records of injuries, American Indian and Alaska Native patients were the least likely to have their pain recorded."),
    "why": ("Records show the gap, not its cause.",
            "The authors say a small group, possibly clustered where race is often not recorded, may partly explain it.")}),
  ("general", "That US ambulance study shows why the gap in pain medicine happened.",
   {"statement": ("That US ambulance study shows why the gap in pain medicine happened.",
                  "A big study of US ambulance records shows why Black patients got less pain medicine.")}),
 ],
 "w1554_simple.json": [
  ("mdma", "In a lab study, only ecstasy (MDMA), not methamphetamine, made healthy adults feel closer to a stranger after small talk.",
   {"statement": ("In a lab study,", "In two small lab studies,")}),
  ("methamphetamine", "In that lab study, a link between oxytocin and feeling closer was found after methamphetamine.",
   {"_whole": {"claim": "cl_mdma_meth_connection",
               "statement": "In a small lab study, methamphetamine made healthy young adults feel closer to a stranger after small talk than a dummy pill did.",
               "answer": True,
               "why": "Feeling close rose from 5.1 to 6.7 out of 9. The researchers had expected this only from ecstasy and called it surprising; it was 19 people in one lab."}}),
  ("psilocybin", "The trial of psilocybin for cocaine use showed that psilocybin works without therapy.",
   {"statement": ("The trial of psilocybin for cocaine use showed", "A small trial of psilocybin for cocaine use showed")}),
  ("cocaine", "6 of 20 on psilocybin, against 0 of 20 on a comparison pill, reported no cocaine use up to six months after treatment.",
   {"statement": ("6 of 20 on psilocybin, against 0 of 20 on a comparison pill, reported",
                  "In a small trial, 6 of 20 people given psilocybin with therapy, against 0 of 20 given a comparison pill, reported")}),
  ("cocaine", "In the trial of psilocybin for cocaine use, the researchers recorded serious treatment-related side effects in people given psilocybin.",
   {"statement": ("In the trial of psilocybin for cocaine use, the researchers recorded",
                  "In a small trial of psilocybin for cocaine use, researchers recorded")}),
 ],
}

out = {}
for cid, (fn, fields, new, log) in C.items():
    p = INC / fn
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
            if isinstance(v, str) or f == "how_src":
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
        if "_whole" in fs:
            d["tf"][page][hits[0]] = fs["_whole"]; continue
        for f, (o, n) in fs.items():
            d["tf"][page][hits[0]][f] = rep(d["tf"][page][hits[0]][f], o, n, f"card {page}.{f}")

for fn in ("w1553_simple.json", "w1554_simple.json"):
    for cid, L in out[H / fn]["claims"].items():
        print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words; how", len(L["how"]), "how_src", len(L["how_src"]))

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
