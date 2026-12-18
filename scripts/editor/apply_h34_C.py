#!/usr/bin/env python3
"""h34 editor's full read, group C (18 December 2026): apply the fixes in data/verification/v65/h34/editor-full-C.md
to the answers of writers 1555 and 1556, to the part of cl_ghb_alcohol_medicine that writer 1556's patch added
(guiraud_2022), and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h34"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read C)"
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

W5, W6, GHB = INC / "v65_w1555.json", INC / "v65_w1556.json", R / "data/claims/ghb-gbl.json"

C = {
 "cl_gen_georgia_street_testing": (W5, {
   "statement": [
     ("which the authors estimate as about 1 in 20 men aged 15–64 in the country,",
      "which the authors estimate as about 1 in 20 men aged 15–64 in the country (their division of about 60,000 testing episodes by 1.4 million men),"),
     ("they suggest, from their earlier report, that buprenorphine and, at first, the home-made stimulants spread partly because police urine tests did not detect them, and that",
      "they suggested in an earlier report that buprenorphine spread partly because police urine tests did not detect it, and write that the home-made stimulants, at first, also passed police tests undetected, and that"),
     ("the authors also argue that the policing drove people underground and away from prevention and treatment.",
      "the authors also argue that the policing drove people underground and away from prevention and treatment, and that the punitive measures caused the harmful criminalization of thousands of otherwise law-abiding people; they also write that switching to the new drugs was in many cases linked with higher risks of blood-borne infections, as groups of 3 to 5 people prepared and injected them together, often sharing containers, filters and the syringes used to divide the drug.")],
   "plain": [
     ("The authors found little or no effect on how many people had problem drug use,",
      "The authors concluded there was little or no effect on how many people had problem drug use,"),
     ("among people using home-made drugs.",
      "among people using home-made drugs, and the authors link the switch to higher risks of infections passed through shared injecting equipment.")]},
   [anchor("otiashvili_2016", "Discussion > New drugs – new harms, 1st paragraph",
           "Georgia was in many cases associated with increased risks for blood-borne infections",
           "The authors write that switching to new drugs in Georgia was in many cases associated with increased risks for blood-borne infections and other harms often related to the toxic ingredients of self-made injection solutions; buprenorphine, home-made stimulants and home-made opioids were obtained, processed and injected in groups of 3–5 people who inject, with apparently little direct sharing but frequent indirect sharing via a common container, cotton filters and a large syringe used to divide the drug.",
           "supports"),
    anchor("otiashvili_2016", "Discussion > Legal and ethical aspects of massive street drug testing, 2nd paragraph",
           "such measures caused the harmful criminalization of thousands of otherwise law-abiding individuals",
           "The authors write that punitive measures, including massive street drug testing, did not result in any measurable reduction in drug use in Georgia and instead caused the harmful criminalization of thousands of otherwise law-abiding individuals.",
           "supports")],
   "Editor's full read: the 1 in 20 is the authors' division of testing episodes by men aged 15–64 (said so); the earlier report's suggestion covers buprenorphine, the stimulants passing police tests is this paper's own statement (scoped); two harms the paper names added with new anchors (higher risk of blood-borne infections from group injecting with shared equipment, New drugs ¶1; the criminalization of thousands of law-abiding people, Legal ¶2); plain: 'concluded' for the authors' reading of trends, not 'found', and the infection risk; lines: the short answer says a review concluded it and gives the 1 in 20 as its estimate; a card says a review concluded it."),
 "cl_opi_overdose_occupations": (W5, {
   "plain": [
     ("Do overdose deaths mostly hit people who are out of work? Not in this CDC study.",
      "Do overdose deaths mostly hit people who are out of work? This CDC study cannot say who was out of work when they died, but by their usual job most were workers."),
     ("The authors think injuries and pain at work,", "The authors speculate that injuries and pain at work,"),
     ("The data end in 2012, before fentanyl spread.", "The data end in 2012, before illegally made fentanyl surged in 2013 and 2014.")]},
   [],
   "Editor's full read: the plain and the short answer no longer answer 'not' to a question the death certificates cannot settle (they give the usual job, not work at death: Discussion ¶4); they lead with the 72 in 100 with a paid usual job; the authors 'speculate' (Discussion ¶3: 'leads to speculation'); 'illegally made fentanyl surged in 2013 and 2014' (Table 2 note), not 'fentanyl spread'."),
 "cl_opi_krokodil_spread": (W5, {
   "statement": [
     ("and the frequent injecting its short action brings.", "and, likely, to the frequent injecting its short action brings.")],
   "plain": [
     ("Has krokodil, the 'flesh-rotting' drug, spread across the US and western Europe?", "Has krokodil spread across the US and western Europe?"),
     ("The review found it common in parts of Eastern Europe,", "The review describes it as common in parts of Eastern Europe,"),
     ("Where people do use it, the harms are severe: dead skin, damaged jaw bones, amputations and deaths, much worse than with black-market heroin, the review says.",
      "Where people do use it, the harms reported are severe: dead skin, damaged jaw bones, amputations and deaths, and the review calls the harms of home-made drugs like it very severe compared with black-market heroin."),
     ("People often reach doctors late, fearing stigma and the police.", "People who inject it reportedly often reach doctors late, fearing stigma and the police.")]},
   [],
   "Editor's full read: alarm wording ('flesh-rotting') taken out of the plain; the comparison with black-market heroin is the review's, for home-made drugs in general (Abstract), not 'much worse' for krokodil; harms 'reported', late presentation 'reportedly' (Harms ¶3); the frequent injecting only 'likely' explains the harms (Harms ¶1); a scoping review 'describes', not 'found' (statement wording kept, plain and short answer)."),
 "cl_gen_recovery_workers": (W6, {
   "statement": [
     ("estimated from what they reported, was $91 lower than that of peers who never had a disorder.",
      "estimated from what they reported, was nearly identical, $91 lower than that of peers who never had a disorder."),
     ("the comparisons are not adjusted for age or anything else, and in the general population",
      "the comparisons are not adjusted for age or anything else, and the text gives no confidence intervals or tests for the differences between groups; in the general population")]},
   [],
   "Editor's full read: health care costs of workers in recovery are 'nearly identical' to peers', in the paper's word (Cost of Avoidable Health Care Use ¶2), beside the $91; the limits add that the text gives no intervals or tests for the group differences; a card stands on its own ('In a large US survey', not 'In that survey')."),
 "cl_coc_crack_pipes": (W6, {
   "statement": [
     ("did not go with fewer problems (1.17, 1.00 to 1.36, p = 0.051).",
      "did not go with fewer problems (1.17, 1.00 to 1.36, p = 0.051; unadjusted it went with more, 1.23, 1.06 to 1.43).")],
   "plain": [
     ("But the study followed the same people over time and only shows a link:", "But the study followed people in one city over time and only shows a link:")]},
   [],
   "Editor's full read: getting pipes from both kinds of source went with more problems before adjustment (Table 2: 1.23, 1.06 to 1.43), now stated beside the adjusted borderline result; the cohorts are open (people joined over the years), so not 'the same people' (plain, but, rate); a how-point says what 1 in 5 still reported in 2014."),
 "cl_ghb_alcohol_medicine": (GHB, {
   "statement": [
     ("the serious side effects that the investigators linked to the medicine were one overdose",
      "the serious side effects that the investigators linked to the study medication were one overdose"),
     ("a death the authors judge unrelated to the medicine.",
      "a death the authors judge unrelated to the medicine. Two people on sodium oxybate and none on placebo had delirium tremens (severe alcohol withdrawal) in the medication-free follow-up; neither case was judged serious or related to the medicine.")],
   "plain": [
     ("took it or a dummy medicine for six months: those on the medicine had", "took it or a dummy medicine: during treatment, those on the medicine had"),
     ("and the gap was still there six months after they stopped taking it.", "and the gap was still there months after they stopped taking it."),
     ("stayed off alcohol for the whole six months in both groups", "stayed off alcohol throughout treatment in both groups"),
     ("the company that supplied the medicine sponsored the trial and helped analyse it.",
      "the company that supplied the medicine sponsored the trial, helped analyse it and employs one of its authors."),
     ("and one drug toxicity on the dummy; no side effect linked to misuse was reported,",
      "and one drug toxicity on the dummy; two people on the medicine had severe alcohol withdrawal (delirium tremens) months after stopping it, judged unrelated to it; no side effect linked to misuse was reported,")]},
   [anchor("guiraud_2022", "Table 3, row 'Delirium tremens' and note c",
           "These events occurred during the follow-up (e.g., untreated) period",
           "Delirium tremens was reported in 2 of 154 people (1.3%) on sodium oxybate and in none of 160 on placebo (p = 0.29); neither case was considered serious or related to the study medication, and both occurred during the medication-free follow-up period (day 224 and day 291).",
           "qualifies")],
   "Editor's full read (h34, group C; guiraud_2022 part only): the serious side effects judged related are linked to the study medication (one was on placebo); the two cases of delirium tremens on sodium oxybate in the medication-free follow-up, judged neither serious nor related, added (new anchor, Table 3); plain: no treatment length (no schedule), and one author is employed by the company that sponsored the trial and supplied the medicine (Supplemental Material, conflicts note); lines and cards: no treatment length, the employed author in the but, two cards stand on their own ('In a 2022 trial', not 'In that trial')."),
}

LINES = {
 "w1555_simple.json": {
  "cl_gen_georgia_street_testing": {
    "short": "Not in Georgia, a review concluded: police tested about 1 in 20 men in 2013, by its estimate, with little or no effect on problem drug use."},
  "cl_opi_overdose_occupations": {
    "short": "Most had a paid usual job: in a CDC study of 21 US states, about 72 in 100 people who died of overdose did, by our count."},
  "cl_opi_krokodil_spread": {
    "short": [(None, "A 2016 review found it common in Eastern Europe;", "A 2016 review describes it as common in Eastern Europe;")]},
 },
 "w1556_simple.json": {
  "cl_gen_recovery_workers": {},
  "cl_coc_crack_pipes": {
    "but": [(None, "The study followed the same people over time", "The study followed people in one city over time")],
    "rate": [(None, "one long study of the same 1,718 people in one city", "one long study of 1,718 people in one city")],
    "how": [(2, "did not go with fewer problems.", "did not go with fewer problems, and before adjusting went with slightly more."),
            (3, "even in 2014 about 1 in 5 still reported one.", "even in 2014 about 1 in 5 still reported a crack-related health problem.")]},
  "cl_ghb_alcohol_medicine": {
    "short": "No, it is also a medicine: in a 2022 trial of 314 adults dependent on alcohol, people on it had 28 to 43 more alcohol-free days than on a dummy.",
    "but": [(None, "The company supplying the medicine sponsored the trial and helped analyse it;",
             "The company supplying the medicine sponsored the trial, helped analyse it and employs one author;")],
    "how": [(0, "was still there six months after people stopped taking the medicine.", "was still there months after people stopped taking the medicine."),
            (1, "stayed off alcohol for all six months,", "stayed off alcohol throughout treatment,")]},
 },
}

# cards: file -> [(page, exact old statement, {field: (old, new)})]
TF = {
 "w1555_simple.json": [
  ("general", "In Georgia, police tested tens of thousands of people for drugs each year, yet this had little or no effect on problem drug use.",
   {"statement": ("yet this had little or no effect", "and a review concluded this had little or no effect"),
    "why": ("So the authors of a review of 2002 to 2014 concluded. The review also describes",
            "The review covered 2002 to 2014, from surveys of people who inject drugs and official reports. It also describes")}),
 ],
 "w1556_simple.json": [
  ("general", "In that survey, most US adults aged 18 to 64 with a substance use disorder were in the workforce.",
   {"statement": ("In that survey, most US adults", "In a large US survey, most adults")}),
  ("ghb-gbl", "In a trial published in 2022, people with alcohol dependence had more alcohol-free days on GHB's medicine form than on a dummy medicine.",
   {"why": ("About 28 to 43 more days over six months,", "About 28 to 43 more days during treatment,")}),
  ("ghb-gbl", "In that trial, people on GHB's medicine form craved it more than people on the dummy medicine.",
   {"statement": ("In that trial, people on GHB's medicine form craved it more than people on the dummy medicine.",
                  "In a 2022 trial for alcohol dependence, people on GHB's medicine form craved it more than people on a dummy medicine.")}),
  ("alcohol", "In a trial published in 2022, far more people stayed completely off alcohol for six months on GHB's medicine form than on a dummy.",
   {"statement": ("stayed completely off alcohol for six months", "stayed completely off alcohol throughout treatment")}),
  ("alcohol", "In that trial, the benefit of GHB's medicine form for alcohol dependence vanished once people stopped taking it.",
   {"statement": ("In that trial,", "In a 2022 trial,"),
    "why": ("Counting the whole 12 months, the medicine group had 58 to 83 more alcohol-free days than the dummy group, so the gap was still there 6 months after treatment stopped.",
            "Counting the follow-up after treatment too, the medicine group had 58 to 83 more alcohol-free days than the dummy group; the authors report the effect was still there after treatment stopped.")}),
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
                    if i is None: L[f] = rep(L[f], o, n, f"{cid}.{f}")
                    else: L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")
        for f in ("q", "short"):
            print(cid, f, len(L[f].split()), "words")

for fn, items in TF.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for page, st, fs in items:
        hits = [t for t in d["tf"][page] if t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
        for f, (o, n) in fs.items():
            hits[0][f] = rep(hits[0][f], o, n, f"card {page}.{f}")

for p, d in out.items():
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("wrote", p.relative_to(R))
