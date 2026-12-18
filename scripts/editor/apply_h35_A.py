#!/usr/bin/env python3
"""h35 editor's full read, group A (18 December 2026): apply the fixes in data/verification/v65/h35/editor-full-A.md
to five answers (w1602: three; w1603: two), their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h35"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read A)"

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

C = {
 "cl_benzo_catatonia_awakening": ("v65_w1602.json", {
   "statement": [
    ("do not only sedate: in two kinds of hospital patients some people came out of catatonia",
     "do not only sedate: in two kinds of patients treated by doctors some people came out of catatonia"),
    ("In the 20 (sub)studies and single cases with rating-scale scores before and after, the Bush Francis Catatonia Rating Scale fell by 11.50 points",
     "Of the 20 (sub)studies and single cases with rating-scale scores before and after, the groups of three or more people with a known spread were pooled: the Bush Francis Catatonia Rating Scale fell by 11.50 points"),
    ("they also give d = −3.15).",
     "they also give d = −3.15; they add that these large within-group effects may partly reflect similar patients within each study, which makes the spread of scores small and the standardized effect large)."),
    ("in the records of 146 people admitted from 2014 to 2018 to one US rehabilitation programme",
     "in the records of 146 people admitted from 2014 to 2018 to one rehabilitation programme"),
    ("Both are hospital treatments under specialist care; neither paper studied these medicines outside hospital.",
     "Both papers report treatment given by doctors (the brain-injury trials in an inpatient rehabilitation programme); neither studied these medicines taken outside medical care.")],
   "plain": [
    ("In one US rehabilitation unit for people left in a low state of consciousness",
     "In one rehabilitation unit for people left in a low state of consciousness"),
    ("most did not respond, and some just became drowsy or fell asleep. These were hospital treatments watched by specialists.",
     "the rest showed no change, or became drowsy or fell asleep. These were treatments given and watched by doctors.")],
   "population": [("in one US inpatient rehabilitation programme", "in one inpatient rehabilitation programme")],
   "exposure": [("given in hospital", "given as medical treatment")]},
   [anchor("bot_2026", "Discussion > Lorazepam Is Effective in Treating Catatonia, 1st paragraph",
           "may partly be ascribed to the homogeneity of patient groups within the studies",
           "The authors write that the large within-group effect sizes may partly be ascribed to the homogeneity of patient groups within the studies, giving small standard deviations of symptom severity before treatment and so small standardizers for Cohen's d; high between-study heterogeneity and differences in baseline severity, treatment duration and somatic and psychiatric comorbidity, not accounted for, may have influenced outcomes and limit generalizability.",
           "qualifies", SRC)],
   "Editor's full read: the BFCRS change pooled only the groups of three or more with a known SD (not all 20); the authors' caution that homogeneous groups inflate Cohen's d added (new anchor, Discussion > Lorazepam Is Effective in Treating Catatonia, 1st paragraph); 'US' and 'hospital' taken out where no anchor carries them (treatment given by doctors; the brain-injury programme inpatient); the plain gives the non-responders as 'no change, or drowsy or asleep', not 'some became drowsy'."),
 "cl_fent_deaths_fall_2024": ("v65_w1602.json", {
   "statement": [
    ("had been falling since 2017 and 2016, and those involving fentanyl without stimulants since 2022;",
     "began to fall in 2017 and 2016, and the rate for fentanyl without stimulants in 2022;"),
    ("why deaths fell was not tested, and the authors list possible reasons from other research (a drop in fentanyl supply or purity,",
     "why deaths fell was not tested, and the authors list possible reasons from other research (fewer people at risk, which simulation models suggest may be the single most important driver, through more awareness of fentanyl's risks and many early deaths not replaced by people starting fentanyl; a drop in fentanyl supply or purity,")],
   "plain": [
    ("Deaths from fentanyl taken together with stimulants such as cocaine or methamphetamine fell for the first time.",
     "Deaths involving both fentanyl and stimulants such as cocaine or methamphetamine fell for the first time."),
    ("The study did not test why deaths fell,",
     "The study did not test why deaths fell (other research suggests fewer people at risk, partly because so many had already died, and to less or weaker fentanyl),")]},
   [anchor("friedman_2026", "DISCUSSION, 4th paragraph",
           "decreases in the at-risk population may be the single most important driver",
           "The authors write that the 2023-2024 decreases are likely multi-factorial; simulation models (other research) have suggested that decreases in the at-risk population may be the single most important driver, reflecting increased awareness of the risks of illicit fentanyl and extensive premature mortality not replaced by new individuals starting fentanyl use.",
           "qualifies", SRC)],
   "Editor's full read: the reason the authors put first (fewer people at risk, by simulation models, partly through many early deaths) added to the statement, plain and a how-point (new anchor, DISCUSSION, 4th paragraph); the waves' death rates 'began to fall' in 2017, 2016 and 2022 (not 'had been falling since'), in the statement and three cards; 'taken together' (not carried by death records) is 'involving both'; the heroin card keeps the authors' 'appear'."),
 "cl_can_worker_fatal_asthma": ("v65_w1602.json", {
   "statement": [
    ("A job in the legal cannabis industry can carry a serious health risk",
     "A job in the cannabis industry can carry a serious health risk"),
    ("Investigators judged her course consistent with occupational asthma, likely triggered by cannabis allergy.",
     "Investigators judged her course consistent with occupational asthma, and with fatal asthma triggered by cannabis allergy. The authors add that fatal asthma can occur even when asthma is considered mild, and list among her further risk factors the emergency visit, rising use of her reliever inhaler without an inhaled steroid, continued exposure and no doctor with expertise in occupational allergy."),
    ("A 2016 lung evaluation for a long-lasting cough had ruled out asthma",
     "A 2016 lung evaluation for a long-lasting cough, without the challenge test used to help diagnose asthma, had ruled out asthma"),
    ("it shows that handling cannabis at work can cause occupational asthma, not how often,",
     "it supports the authors' conclusion that work in cannabis production is a risk for occupational allergies, not how often they happen,")],
   "plain": [
    ("Investigators judged it to be asthma caused by her work, likely an allergy to cannabis dust, though allergy tests were never done.",
     "Investigators judged her illness consistent with asthma caused by her work and triggered by an allergy to cannabis, though allergy tests were never done."),
    ("it shows the risk is real, not how common it is,",
     "it points to a real risk, not how common it is,")]},
   [anchor("weaver_2023", "Public Health Investigation, 1st paragraph",
           "without a methacholine challenge (a bronchoprovocation test used to help diagnose asthma)",
           "The 2016 pulmonary evaluation for chronic cough included spirometry before and after a bronchodilator but no methacholine challenge (a bronchoprovocation test used to help diagnose asthma).",
           "qualifies", SRC),
    anchor("weaver_2023", "Discussion, 4th paragraph",
           "Fatal asthma can occur even with disease that is considered mild",
           "Fatal asthma can occur even with disease considered mild (cited); the authors list further risk factors for this employee: the emergency department visit, recent use of oral glucocorticoids, increased shortness of breath and bronchodilator inhaler use without inhaled glucocorticoids, continued exposure, and lack of a provider with expertise in occupational allergies.",
           "qualifies", SRC)],
   "Editor's full read: 'likely triggered by cannabis allergy' is the report's 'consistent with' (statement, plain, card); 'legal' (not in the report) taken out of the statement and a card; the 2016 evaluation had no challenge test for asthma (new anchor, Public Health Investigation, 1st paragraph); fatal asthma even when mild and her further risk factors added (new anchor, Discussion, 4th paragraph); 'can cause occupational asthma' is the authors' conclusion that the work is a risk for occupational allergies."),
 "cl_ket_treatment_bladder": ("v65_w1603.json", {
   "statement": [
    ("the bladder damage known from heavy use of street ketamine has not shown up in the studies so far,",
     "the bladder damage known from long-term recreational use of ketamine has not clearly shown up in the studies so far (the authors conclude, from limited data, that treatment does not appear to be linked with a raised risk of urinary symptoms),"),
    ("and the authors say a link between more ketamine and more such symptoms cannot be ruled out.",
     "and the authors write that these differences were not significant but that a link between a higher dose (in the flexible-dose arm) and more such side effects cannot be ruled out."),
    ("17.0 in 100 had kidney or urinary side effects, mostly mild to moderate and gone within 2 weeks;",
     "17.0 in 100 had kidney or urinary side effects, mostly mild to moderate and gone within 2 weeks; four people had six serious ones, none judged related to esketamine;"),
    ("13.3 in 100 had urinary infections and 2.7 in 100 painful urination.",
     "13.3 in 100 had urinary infections, 2.7 in 100 painful urination, 1.3 in 100 kidney stones, and 1.0 in 100 each blood in the urine and incontinence."),
    ("median follow-up of urinary symptoms was 4 weeks, too short for damage to appear,",
     "median follow-up of urinary symptoms was 4 weeks, a time in which symptoms are unlikely to develop in people starting treatment,"),
    ("The authors note that many people now take ketamine at home, outside trials, possibly for long periods without monitoring.",
     "The authors note that many patients, especially in the United States, now get ketamine outside trial protocols, increasingly for use at home through telemedicine, and may take it for long periods without adequate safety monitoring. Second-hand, from reports the review cites: severe urinary symptoms have also been documented in patients prescribed ketamine for pain, in one report after as little as 9 days and in another after 5 months, at higher doses than are used for depression."),
    ("The heavy street use behind the known bladder damage is a different exposure,",
     "The long-term recreational use behind the known bladder damage is a different exposure,")],
   "plain": [
    ("Ketamine given as a medicine for depression has not shown the bladder damage seen with heavy street use, at least in the studies so far.",
     "Ketamine given as a medicine for depression has not clearly shown the bladder damage seen with long-term recreational use, at least in the studies so far."),
    ("and in most of the trials that had a comparison they were no more common",
     "and in most of the randomised trials they were no more common"),
    ("Follow-up was short: about 4 weeks in the middle study, too short for damage to show,",
     "Follow-up was short: about 4 weeks in the middle study, too soon for symptoms to be likely in people starting treatment,"),
    ("The authors worry about people taking ketamine at home for long periods without checks.",
     "Severe bladder symptoms have also been reported in people given ketamine for pain. The authors warn that many people, especially in the US, now get ketamine outside trials, some at home, possibly for long periods without checks.")]},
   [anchor("kerrgaffney_2025", "Discussion, 3rd paragraph",
           "have reported symptoms developing after as little as 9 days",
           "Second-hand: no studies have assessed the relationship between duration of ketamine treatment and urinary symptoms; case reports of patients receiving ketamine for pain described symptoms developing after as little as 9 days in one and after 5 months in another, albeit at higher doses than are used for depression and other psychiatric conditions.",
           "qualifies", SRC)],
   "Editor's full read: the lead is 'has not clearly shown up', with the authors' own hedged conclusion; 'heavy street use' is the paper's 'long-term recreational use'; the 'not significant' and the dose link placed as the authors place them (the flexible-dose arm); the long open-label trials' serious events, kidney stones, blood in the urine and incontinence added; '4 weeks too short for damage' is the authors' 'symptoms unlikely to develop'; at-home use worded as the paper words it; severe symptoms in patients given ketamine for pain added (anchor 12 and a new anchor, Discussion, 3rd paragraph); 'most randomised trials' in the short, plain and card."),
 "cl_aya_memory": ("v65_w1603.json", {
   "statement": [
    ("and people's sense of how good their memory was did not change.",
     "and how well people judged their own memory (metamemory) did not change.")]},
   [],
   "Editor's full read: metamemory is how well people judged their own memory, not their sense of how good it was; the short gives the average of over 500 ceremonies (not 'hundreds', as some had 50) and 'not significantly more' false memories."),
}

LINES = {
 "w1602_simple.json": {
  "cl_benzo_catatonia_awakening": {
   "short": "Not always. In small studies of people treated for catatonia (a state of not moving or speaking), the average study found about 3 in 4 improved on them.",
   "how": [(2, "In one US brain-injury rehabilitation unit,", "In one brain-injury rehabilitation unit,")]},
  "cl_fent_deaths_fall_2024": {
   "how": [(3, "such as less or weaker fentanyl for sale, more naloxone and the pandemic's effects fading.",
            "such as fewer people at risk (partly because so many had already died), less or weaker fentanyl for sale, more naloxone and the pandemic's effects fading.")]},
 },
 "w1603_simple.json": {
  "cl_ket_treatment_bladder": {
   "short": "Not so far: in 27 studies of ketamine treatment, urine problems were mostly mild and, in most randomised trials, no more common than with a dummy or another drug.",
   "how": [(1, "In three nasal spray trials, urine problems were slightly more common than with a dummy spray.",
            "In three nasal spray trials, urine problems were slightly more common than with a dummy spray, a difference the authors call not significant.")],
   "rate": "A review of 27 studies, but only about 15 in 100 were rated as unlikely to be biased, many had no comparison group, and follow-up was short. It cannot show that years of treatment are safe for the bladder."},
  "cl_aya_memory": {
   "short": "Not in one small study: 24 church members, with over 500 ayahuasca ceremonies on average, recognised things they had seen better on ayahuasca than sober, without significantly more false memories."},
 },
}

TF = {
 "w1602_simple.json": [
  ("benzodiazepines", "In small hospital studies of catatonia, the average study found that most people improved on a benzodiazepine, usually lorazepam.",
   {"statement": ("In small hospital studies of catatonia,", "In small studies of people treated for catatonia,")}),
  ("benzodiazepines", "In a US brain-injury unit, most people in a low state of consciousness given zolpidem or lorazepam became more alert.",
   {"statement": ("In a US brain-injury unit,", "In one brain-injury rehabilitation unit,")}),
  ("heroin", "In 2024, US overdose deaths from heroin without fentanyl were still in decline, as they had been since 2016.",
   {"statement": ("In 2024, US overdose deaths from heroin without fentanyl were still in decline, as they had been since 2016.",
                  "In US death records, the overdose death rate from heroin without fentanyl began to fall in 2016, years before the overall fall."),
    "why": ("The authors conclude that all four waves of the crisis, heroin's included, appear to be declining. Heroin deaths without fentanyl had been falling since 2016.",
            "National death records show it turning down in 2016; the authors conclude that by 2024 all four waves of the crisis, heroin's included, appear to be declining.")}),
  ("heroin", "In 2024, the fall in US overdose deaths came mainly from fewer heroin deaths without fentanyl.",
   {"why": ("Heroin deaths without fentanyl had been falling since 2016.", "Heroin death rates without fentanyl began to fall in 2016.")}),
  ("prescription-opioids", "In 2024, the fall in US overdose deaths came mainly from fewer prescription painkiller deaths.",
   {"why": ("Prescription opioid deaths without fentanyl had been falling since 2017.", "Prescription opioid death rates without fentanyl began to fall in 2017.")}),
  ("cannabis", "A legal cannabis worker in Massachusetts had a fatal asthma attack at work in 2022 that investigators judged consistent with occupational asthma, likely triggered by cannabis allergy.",
   {"statement": ("A legal cannabis worker in Massachusetts had a fatal asthma attack at work in 2022 that investigators judged consistent with occupational asthma, likely triggered by cannabis allergy.",
                  "A cannabis production worker in Massachusetts had a fatal asthma attack at work in 2022 that investigators judged consistent with occupational asthma triggered by cannabis allergy.")}),
 ],
 "w1603_simple.json": [
  ("ketamine", "In most randomised trials of ketamine for depression and other psychiatric conditions, urine problems were no more common than with a dummy treatment or comparison drug.",
   {"statement": ("In most randomised trials of ketamine", "A review found that in most randomised trials of ketamine")}),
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

for fn in ("w1602_simple.json", "w1603_simple.json"):
    for cid, L in out[H / fn]["claims"].items():
        print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words; how", len(L["how"]), "how_src", len(L["how_src"]))

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
