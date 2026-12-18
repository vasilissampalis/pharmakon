#!/usr/bin/env python3
"""h35 editor's full read, group B (18 December 2026): apply the fixes in data/verification/v65/h35/editor-full-B.md
to five answers (w1604: two; w1605: three), their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h35"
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

# claim id -> (file, {field: [(old, new)]}, new anchors, changelog)
# "grade.<domain>" edits that domain's note, "grade.reasoning" the reasoning, "evidence.<i>" anchor i's extracted text
C = {
 "cl_psi_ocd_trial": ("v65_w1604.json", {
   "statement": [
    ("In an exploratory analysis, the 6 people who had been taking a serotonin reuptake inhibitor, a standard OCD medicine they had to stop to take part, responded less often (2 of 6, against 9 of 9 who had not).",
     "In a post hoc exploratory analysis, fewer of the 6 people who had been taking a serotonin reuptake inhibitor (a standard OCD medicine they had to stop to take part) responded: 2 of 6, against 9 of 9 who had not."),
    ("no significant difference between session types in changes of suicidal-thought scores, and no change in blood tests;",
     "no significant difference between session types in changes of suicidal-thought scores, and no significant change in blood counts or blood chemistry;"),
    ("headache in 29% to 40% of sessions of every kind, nervousness or anxiety in 20% to 23%,",
     "headache in 29% to 40% of sessions of every kind, tiredness in 25% to 30% and nervousness or anxiety in 20% to 23%, dizziness in 12% and 15% of psilocybin sessions against 5% with lorazepam,")],
   "magnitude": [
    ("headache 29 / 40 / 30%;", "headache 29 / 40 / 30%; fatigue 27 / 25 / 30%; dizziness 12 / 15 / 5%;")],
   "plain": [
    ("In the first month, people given psilocybin had lower scores than people given a calming medicine instead,",
     "In the first month, scores the day after each session were lower in people given psilocybin than in people given a calming medicine instead,"),
    ("Side effects were common in some sessions: nausea, headaches, anxiety and low mood;",
     "Side effects were common in some sessions: nausea, headaches, tiredness, anxiety and low mood;"),
    ("People with a family history of psychosis,", "People with a personal or family history of psychosis or mania,")]},
   [anchor("moreno_2026", "Methods > Participants, 2nd and 3rd paragraphs",
           "The present study was not powered to adequately detect between-group differences",
           "A power analysis estimated that 15 participants would give 80% power to detect a pre-to-post treatment effect; the study was not powered to adequately detect between-group differences in the Phase 1 randomized trial. Participants came through referrals from treatment providers, family members, self-referral and ClinicalTrials.gov; enrollment ran from Spring 2019 to Spring 2022, with a 17-month pause during the COVID pandemic.",
           "qualifies", SRC),
    anchor("moreno_2026", "Methods > Intervention procedure, 2nd and 3rd paragraphs",
           "conducted in a specially adapted room at the Clinical and Translational Sciences Research Center",
           "Each administration day was an on-site visit of about 10 hours (12 hours for sessions 4 and 8) in a specially adapted room at the Clinical and Translational Sciences Research Center at the University of Arizona; two trained facilitators, with at least a bachelor's degree and training in mental health, were in the room at all times, in an observational and supportive role, without psychotherapy.",
           "supports", SRC),
    anchor("moreno_2026", "Results > Safety and tolerability of the intervention > Clinical laboratory assessments, 1st paragraph",
           "yielded no significant change in any variable",
           "The complete blood count and comprehensive metabolic panel at baseline against the end of sessions 4 and 8 showed no significant change in any variable.",
           "supports", SRC),
    anchor("moreno_2026", "Funding note (after the Conclusion)",
           "The Usona Institute Inc. provided all psilocybin required for the study free of charge",
           "Funding: the Usona Institute Inc. provided all psilocybin required for the study free of charge.",
           "supports", SRC)],
   "Editor's full read: blood tests 'no significant change' (new anchor, Clinical laboratory assessments); tiredness and dizziness added to the harms (Table 2); the SRI analysis says fewer responded, post hoc; 'not powered to compare groups', the setting and the free psilocybin now carried by new anchors (Methods > Participants 2nd and 3rd paragraphs; Intervention procedure 2nd and 3rd paragraphs; funding note); plain: next-day scores, personal or family history, tiredness; how-points: suicidal-thought rises of every kind (none with a plan or intent), 8 of 14 at six months without 'still', 2 of 6 against 9 of 9."),
 "cl_gen_researchers_drug_use": ("v65_w1604.json", {
   "statement": [
    ("The drugs listed, ever and in the past 3 months: cannabis 81.8% and 35.0%, hallucinogens and psychedelics 50.2% and 9.9%, cocaine 46.2% and 6.7%, ecstasy 42.3% and 4.9%, CBD products",
     "Among the drugs listed, ever and in the past 3 months: cannabis 81.8% and 35.0%, hallucinogens and psychedelics 50.2% and 9.9%, cocaine 46.2% and 6.7%, ecstasy 42.3% and 4.9%, inhalants 34.8% and 3.6%, CBD products")],
   "magnitude": [("ecstasy 42.3 / 4.9%; methamphetamine", "ecstasy 42.3 / 4.9%; inhalants 34.8 / 3.6%; methamphetamine")],
   "plain": [
    ("most of them university staff with advanced degrees,", "most of them working in academia, with graduate degrees,"),
    ("Few were open about it: only about 1 in 6 saw themselves as 'out', and of those who had used drugs, about 1 in 10 had said so in their research or published work.",
     "About 6 in 10 of those who had used drugs had told a colleague, but few were open in public: only about 1 in 6 of all who answered saw themselves as 'out', and about 1 in 10 of those who had used drugs had said so in their research or published work.")]},
   [],
   "Editor's full read: the drug list is 'among the drugs listed' and adds inhalants (Table 5, 34.8% and 3.6%), which the list had left out; the plain and a how-point give the 6 in 10 who had told a colleague before the few who were open in public ('Few were open about it' read as if almost nobody had told anyone); 'university staff' is 'working in academia'; the short answer gives the past-three-month share of everyone (47 in 100), not 'nearly half' of those who had used."),
 "cl_mdma_party_risk": ("v65_w1605.json", {
   "statement": [
    ("Finding no usable data in peer-reviewed studies, it used government monitoring reports,",
     "Finding no usable data in peer-reviewed studies, it used reports from governmental and non-governmental organisations,"),
    ("worked out the same way; for severe incidents alone, one per 3,400 ecstasy pills, one per 6,000 cocaine doses and one per 212 GHB doses: per dose, the estimated risk after GHB was about 10 times that after an ecstasy pill, and after cocaine about half.",
     "worked out the same way: per dose, the estimated risk of a moderate or severe incident after GHB was about 10 times that after an ecstasy pill, and after cocaine about half; for severe incidents alone, one per 3,400 ecstasy pills, one per 6,000 cocaine doses and one per 212 GHB doses."),
    ("counting only deaths in which MDMA was the only drug named (35 and 3), the estimate",
     "counting only deaths in which MDMA was the only drug named (35 and 3; in England and Wales alcohol could also be named), the estimate"),
    ("while how high and how long the overheating was predicted it.",
     "while how high and how long the overheating was predicted it. The authors add that unfavourable conditions such as crowding, poor ventilation and hard physical exertion may raise the risk, as may high-dose pills (whether such pills have raised the rate of incidents is unclear), and that the MDMA content of pills varies.")],
   "evidence.6": [
    ("with MDMA solely implicated in 35.",
     "with MDMA solely implicated in 35 (MDMA the only drug on the certificate, though alcohol may also have been mentioned).")],
   "plain": [
    ("though the authors say this does not necessarily mean the mix was more harmful.",
     "though the authors say this does not necessarily mean the mix was more harmful; they add that stimulants such as amphetamine and cocaine may make ecstasy substantially more toxic.")]},
   [anchor("vanamsterdam_2020", "Discussion > Non-fatal incidents, 2nd and 3rd paragraphs",
           "may be increased by consumption of the drug under unfavourable or risky conditions",
           "The authors write that the risk of an ecstasy-related incident may be increased by use under unfavourable or risky conditions (crowding, insufficient drinking, poor ventilation, excessive physical exertion), which may lower the safe-dose level, and by high-dose pills, which may lead to incidents through overdosing; it remains unclear whether high-dose pills have increased the rate of incidents. They also name the variability of MDMA content in ecstasy pills.",
           "qualifies", SRC)],
   "Editor's full read: the sources are governmental and non-governmental reports, not only government ones; the '10 times' and 'about half' comparison is placed with the moderate-or-severe figures it belongs to, not after the severe-only ones; the MDMA-only deaths keep the paper's hedge that alcohol could also be named (anchor 6 restored); the risk conditions and variable pill content the authors name are added (new anchor, Discussion > Non-fatal incidents); mixing stated as risk: the plain and a how-point add the authors' warning that stimulants may make ecstasy more toxic; a card's 'British death records' narrowed to England and Wales, where the comparison holds."),
 "cl_psi_canada_dispensaries": ("v65_w1605.json", {
   "statement": [
    ("legal access is only through clinical trials or Health Canada's Special Access Program,",
     "the two main legal routes are clinical trials and Health Canada's Special Access Program,"),
    ("Of the 22, 12 (54.5 in 100) warned about use by specific groups at risk: 7 (31.8 in 100) warned people with a history of psychosis, bipolar disorder or schizophrenia, 3 (13.6 in 100) warned about pregnancy or breastfeeding, and 2 (9.1 in 100) about driving or other risky activities;",
     "Of the 22, 12 (54.5 in 100) warned about use by specific groups at risk: 7 (31.8 in 100) about children, 7 (31.8 in 100) about people with a history of psychosis, bipolar disorder or schizophrenia, and 3 (13.6 in 100) about pregnancy or breastfeeding; only 2 (9.1 in 100) warned about driving or other risky activities;")],
   "grade.risk_of_bias": [
    ("stores without web or media presence may be missed, which would undercount, not overcount",
     "stores without web or media presence may be missed and some closed stores may have looked open, as the authors say")],
   "plain": [
    ("Specific warnings were rare: about a third warned people with a history of psychosis or bipolar disorder, and fewer warned about pregnancy or driving.",
     "Most websites gave some warning, but key ones were rare: about a third warned about children or about people with a history of psychosis or bipolar disorder, and fewer warned about pregnancy or driving.")]},
   [],
   "Editor's full read: clinical trials and the Special Access Program are the 'two main' legal routes (the paper: '2 primary pathways'), not the only ones; the children warning (7 of 22) added and driving no longer listed as a group at risk; the plain and a how-point say most websites gave some warning before saying key ones were rare; the risk-of-bias note no longer says the method could only undercount (closed stores may have looked open)."),
 "cl_kra_metabolic_syndrome": ("v65_w1605.json", {
   "statement": [
    ("and they had metabolic syndrome less often than neighbours who did not,",
     "and fewer of them had metabolic syndrome than neighbours who did not,"),
    ("and less often exercised actively (28.1 against 38.5 in 100);", "and fewer exercised actively (28.1 against 38.5 in 100);")],
   "plain": [
    ("They less often had a large waist or low HDL, and fewer were above the cut-off for blood fats, though average blood fats did not clearly differ, and their blood sugar and blood pressure were about the same.",
     "Fewer had a large waist or low HDL, and fewer were above the cut-off for blood fats, though average blood fats did not clearly differ; the shares with high blood sugar or high blood pressure did not clearly differ, and their average lower (diastolic) blood pressure was slightly higher.")]},
   [anchor("laup_2022", "Declarations > Funding statement, 1st paragraph; Declarations > Declaration of interests statement, 1st paragraph",
           "This work was supported by the Centre for Addiction Studies (CADS)",
           "Funded by the Centre for Addiction Studies (CADS), the Office of the Narcotics Control Board, Walailak University and its New Strategic Research (P2P) project; the authors declare no conflict of interest.",
           "supports", SRC)],
   "Editor's full read: shares, not how often ('fewer had metabolic syndrome', 'fewer exercised actively', in the statement, a how-point and a card); the plain no longer says blood sugar was 'about the same' (23.9 against 29.7 in 100, not significant) and adds the slightly higher diastolic blood pressure (Table 1, p = 0.049), also in a how-point; the funders named in the statement now carried by a new anchor (Funding statement)."),
}

LINES = {
 "w1604_simple.json": {
  "cl_psi_ocd_trial": {
   "how": [
    (0, "after six months, 8 of 14 still counted as improved a lot", "after six months, 8 of 14 counted as improved a lot"),
    (1, "Side effects were common in some sessions: nausea, headaches and anxiety, and low mood in about one psilocybin session in six against none on the comparison medicine, a difference that was not clear. Nobody had a serious adverse event.",
        "Side effects came up in some sessions: nausea, more often with psilocybin; headaches, tiredness and anxiety, about as often with the comparison medicine; and low mood in about one psilocybin session in six against none with it, a difference that was not clear. Nobody had a serious adverse event."),
    (2, "In a few psilocybin sessions passive thoughts of suicide were higher at the end of the day than at the start, and in more sessions they were lower.",
        "In a few psilocybin sessions thoughts of suicide were higher at the end of the day than at the start, never with a plan or intent, and in more sessions they were lower."),
    (3, "People with a personal or family history of psychosis or mania, a suicide attempt in the past year or an active drug problem could not take part, and some had to stop their usual OCD medicine first; in a side analysis of those 6 people, they improved less often.",
        "People with a personal or family history of psychosis or mania, a suicide attempt in the past year or an active drug problem could not take part; 6 had to stop their usual OCD medicine first, and in a side analysis fewer of them improved a lot (2 of 6, against 9 of 9 others).")]},
  "cl_gen_researchers_drug_use": {
   "short": "Mostly not: in a 2021 survey of 669 drug researchers, 86 in 100 said they had ever used drugs, and 47 in 100 in the past three months.",
   "how": [
    (1, "Few were open about it: only about 1 in 6 saw themselves as 'out', and of those who had used drugs, about 1 in 10 had said so in their research or published work.",
        "About 6 in 10 of those who had used drugs had told a colleague, but only about 1 in 6 of all who answered saw themselves as 'out', and about 1 in 10 who had used drugs had said so in their research or published work.")]},
 },
 "w1605_simple.json": {
  "cl_mdma_party_risk": {
   "how": [
    (2, "though the authors say this does not show the mix caused it.",
        "though the authors say this alone does not show the mix was more harmful; they add that stimulants such as cocaine may make ecstasy more toxic.")]},
  "cl_psi_canada_dispensaries": {
   "how": [
    (2, "Few websites gave specific warnings: 7 of 22 warned people with a history of psychosis, bipolar disorder or schizophrenia, and 2 warned about driving.",
        "Most websites gave some warning, but key ones were rare: of 22, 7 warned people with a history of psychosis, bipolar disorder or schizophrenia, 3 warned about pregnancy and 2 about driving.")]},
  "cl_kra_metabolic_syndrome": {
   "how": [
    (1, "People who used kratom less often had a large waist", "Fewer people who used kratom had a large waist"),
    (3, "The paper cites other researchers who found",
        "Their average lower (diastolic) blood pressure was slightly higher, and the paper cites other researchers who found")]},
 },
}

TF = {
 "w1605_simple.json": [
  ("cocaine", "In British death records, deaths per person who used cocaine were far lower than for ecstasy.",
   {"statement": ("In British death records,", "In death records for England and Wales,")}),
  ("kratom", "In one Thai community, people who used kratom leaves had metabolic syndrome less often than neighbours who did not.",
   {"statement": ("people who used kratom leaves had metabolic syndrome less often than neighbours who did not.",
                  "fewer people who used kratom leaves had metabolic syndrome than neighbours who did not.")}),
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
            elif f.startswith("evidence."):
                e = c["evidence"][int(f.split(".")[1])]
                e["extracted"] = rep(e["extracted"], o, n, f"{cid}.{f}")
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
                    L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")

for fn, items in TF.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for page, st, fs in items:
        hits = [i for i, t in enumerate(d["tf"][page]) if t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
        for f, (o, n) in fs.items():
            d["tf"][page][hits[0]][f] = rep(d["tf"][page][hits[0]][f], o, n, f"card {page}.{f}")

for fn in ("w1604_simple.json", "w1605_simple.json"):
    for cid, L in out[H / fn]["claims"].items():
        print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words; how", len(L["how"]), "how_src", len(L["how_src"]))

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
