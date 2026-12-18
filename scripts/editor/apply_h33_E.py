#!/usr/bin/env python3
"""h33 editor's full read, group E (18 December 2026): apply the fixes in data/verification/v65/h33/editor-full-E.md
to the three answers of writer 1509 (data/claims/_incoming/v65_w1509.json) and to their lines and myth-or-fact cards
(data/verification/v65/h33/w1509_simple.json).
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h33"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read E)"
CF = INC / "v65_w1509.json"


def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)


def anchor(ref, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE, "source_read": src}


def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"


SRC_HOB = "PMC full text of Hobin et al. (2020), every section and table, as /home/claude/v65-scratch/h33/text/hobin_2020/pmc.txt"
SRC_MIL = "PMC full text of Mills et al. (2017), every section and Table 1, as /home/claude/v65-scratch/h33/text/mills_2017/pmc.txt"

C = {
 "cl_alc_cancer_warning_labels": ({
   "statement": [
     ("Even so, drinkers surveyed at that store were far more likely",
      "Even so, drinkers recruited at that store were far more likely"),
     ("The authors say this is likely because of small samples, and that the shortened labelling and media contamination",
      "The authors say this is likely because of small samples, and think it reasonable to assume that the shortened labelling and media contamination"),
     ("were back on the bottles, so the change cannot be put on the cancer label alone, as the authors say;",
      "were back on the bottles, so, as the authors say, the change in knowledge is hard to put on the cancer label alone;"),
     ("so they represent people buying alcohol there, not the whole population;",
      "so they broadly represent people buying alcohol there, likely tilted toward heavier drinkers, not the whole population;")],
   "comparator": [
     ("(a pregnancy warning since 1991)",
      "(a warning on drinking while pregnant since 1991, with further warnings there on drinking and operating machinery and on general health)")],
   "plain": [
     ("after pressure from Canada's big alcohol makers.", "after pressure from Canada's national alcohol producers."),
     ("two months later about a quarter of the drinkers surveyed there", "two months later almost a quarter of the drinkers surveyed there"),
     ("far more than in a similar city without the labels, and six months later they still did more often.",
      "far more than in a comparison city without the cancer labels, and six months later more still did than in that city."),
     ("Knowing that alcohol can cause cancer rose in both cities, only a little more where the labels were, which the authors think likely came, in the city without labels, from news coverage of the industry's push.",
      "Knowing that alcohol can cause cancer rose in both cities, only a little more where the labels were, a difference too small to be sure of; the authors think news coverage of the industry's push likely raised it in the city without the labels."),
     ("and it did not measure whether people drank less.", "and it did not report whether people drank less.")]},
   [anchor("hobin_2020", "Method > Study design, 1st paragraph",
           "with an additional warning in Northwest Territories about drinking and operating machinery",
           "Yukon and Northwest Territories are the only Canadian jurisdictions to require any alcohol warning label: since 1991 both have used after-market labels on the risk of drinking while pregnant, with an additional warning in Northwest Territories (the comparison site) about drinking and operating machinery and general health concerns.",
           "qualifies", SRC_HOB)],
   "Editor's full read: the authors' 'reasonable to assume' kept for the shortened labelling and contamination; the three-label limit said, as the authors say it, of knowledge and as 'hard to' attribute; the liquor-store sample likely tilted toward heavier drinkers (anchor 9); the comparison city's own warnings named (new anchor); plain: 'national alcohol producers', 'almost a quarter', more still recalled at six months (a share, not how often), the knowledge difference too small to be sure of, drinking 'not reported' (alcohol use was measured as a covariate); lines and cards: 'not reported' for drinking, 'a city without the cancer labels' (Yellowknife had other labels)."),
 "cl_alc_drink_drive_limit": ({
   "statement": [
     ("or by people who changed their behaviour but cause only a small share of accidents,",
      "or by people who used to drive with blood alcohol between the old and new limits and changed their behaviour but cause only a small share of accidents,")],
   "exposure": [
     ("from 5 December 2014 (study conditions: 0.08 to 0.05 g/dL), without", "from 5 December 2014, without")],
   "plain": [
     ("police-recorded road accidents did not fall over the next two years,", "police-recorded road accidents did not detectably fall over the next two years,"),
     ("People bought slightly less alcohol in bars, under 1% less.",
      "Slightly less alcohol was sold in bars and restaurants, under 1% less, and sales in shops, about three quarters of all sales, did not change detectably.")]},
   [],
   "Editor's full read: the authors' second explanation names those who used to drive between the old and new limits; the limits in g/dL now stand only in the statement (taken out of the exposure field); plain: 'did not detectably fall' (rate ratio 1.01, 0.94 to 1.08), and shop sales, about three quarters of sales, unchanged; how[1] 'bars and restaurants'; the card says 'police-recorded'; the short answer cut to 30 words."),
 "cl_caf_withdrawal_belief": ({
   "statement": [
     ("that they carried a gene variant putting them at heightened risk of withdrawal symptoms",
      "that they carried a gene variant that may put them at heightened risk of withdrawal symptoms"),
     ("(3.77 points per step on a 7-point belief scale, p < 0.001).",
      "(3.77 points per step on a 7-point belief scale, p < 0.001); belief was rated on the exit questionnaire at the end, and some participants said they judged their coffee by how they felt, so feeling better may also have shaped belief (editors' note). Blood pressure and a concentration test, included mainly to make the study seem medical, showed no significant effects."),
     ("(4 mg or less per cup, which the authors judge too little to matter)",
      "(4 mg or less per cup, which the authors judge unlikely to have had any notable effect)")],
   "population": [
     ("(of 93 recruited; aged 18 to 64, average 29.9)", "(of 93 recruited, who were aged 18 to 64, average 29.9)")],
   "plain": [
     ("the better they said they felt.", "the better they said they felt, though belief was asked only at the end. Blood pressure and a concentration test showed no difference."),
     ("before and 45 minutes after one cup.", "before and soon after one cup.")]},
   [anchor("mills_2017", "Results > Effects of Belief in Caffeine Content of Beverage on CWSQ Difference Scores, 1st paragraph; Methods > Procedure > Test Session, 1st paragraph",
           "participants’ response to a question in the Exit Questionnaire",
           "The strength of belief that the coffee was caffeinated was taken from participants' response to a question in the Exit Questionnaire, which was given at the end of the test session, after the second round of tests and before the debriefing.",
           "qualifies", SRC_MIL),
    anchor("mills_2017", "Results > Secondary Outcomes: Blood Pressure and Concentration, 1st paragraph; Methods > Design, 1st paragraph",
           "No significant main-effects or interactions were observed for the two secondary outcome variables",
           "No significant main effects or interactions were observed for the two secondary outcomes, blood pressure and the RVIP concentration score; these were included primarily to heighten the impression of the 'medical/psychophysiological' nature of the study and were not its main focus.",
           "qualifies", SRC_MIL)],
   "Editor's full read: the fake test said participants 'may be' at heightened risk; belief was rated at the end, so the belief link may run both ways (editors' note; new anchor), and blood pressure and concentration showed no significant effects (new anchor); the authors judge the trace caffeine 'unlikely' to matter notably; age is of the 93 recruited; lines: the 45-minute timing taken out, how[1] says belief was given afterwards, how[2] 'might be prone'."),
}

LINES = {
 "cl_alc_cancer_warning_labels": {
   "short": "Yes, for remembering it. Two months after a month of cancer labels in one Canadian store, almost 1 in 4 drinkers recalled it unprompted, far more than in another city.",
   "but": [(None, "and the study did not measure drinking.", "and the study did not report drinking.")],
   "how": [(0, "Pressure from Canada's national alcohol producers stopped the labels after one month of a planned eight;",
               "The local government stopped the labels after one month of a planned eight, under pressure from Canada's national alcohol producers;")],
   "rate": [(None, "and recall was measured, not drinking.", "and recall was reported, not drinking.")]},
 "cl_alc_drink_drive_limit": {
   "short": "No, not in Scotland. When it lowered its limit in 2014, without extra police checks, police-recorded road accidents did not detectably fall over two years, compared with England and Wales.",
   "how": [(1, "Alcohol sold in bars fell by under 1%;", "Alcohol sold in bars and restaurants fell by under 1%;")]},
 "cl_caf_withdrawal_belief": {
   "but": [(None, "symptoms were self-reported, before and 45 minutes after one cup.", "symptoms were self-reported, before and soon after one cup.")],
   "how": [(1, "The surer people were that the cup held caffeine, the more their reported symptoms eased.",
               "The surer people said, at the end, that the cup held caffeine, the more their reported symptoms eased."),
           (2, "saying they were prone to bad withdrawal", "saying they might be prone to bad withdrawal")],
   "rate": [(None, "people rated their own symptoms, 45 minutes after a single cup,", "people rated their own symptoms, soon after a single cup,")]},
}

TF = [
 ("alcohol", "After a month of cancer labels in one Canadian liquor store, surveyed drinkers there recalled the warning far more than those in an unlabelled city.",
  {"statement": ("surveyed drinkers there recalled the warning far more than those in an unlabelled city.",
                 "far more drinkers surveyed there recalled the warning than in a city without the cancer labels."),
   "why": ("than in a city without the labels.", "than in a city without the cancer labels.")}),
 ("alcohol", "The Canadian cancer-label study showed that the labels made people drink less.",
  {"why": ("It measured whether people recalled the warning and knew alcohol can cause cancer, not how much they drank.",
           "It reported whether people recalled the warning and knew alcohol can cause cancer; it did not report whether they drank less.")}),
 ("alcohol", "When Scotland lowered its drink-drive limit without extra police checks, road accidents showed no detectable fall over the next two years compared with England and Wales.",
  {"statement": ("police checks, road accidents showed", "police checks, police-recorded road accidents showed")}),
]

d = json.load(open(CF, encoding="utf-8"))
for cid, (fields, new, log) in C.items():
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs:
            c[f] = rep(c[f], o, n, f"{cid}.{f}")
    c["evidence"].extend(new)
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

sp = H / "w1509_simple.json"
s = json.load(open(sp, encoding="utf-8"))
for cid, fs in LINES.items():
    L = s["claims"][cid]
    for f, v in fs.items():
        if isinstance(v, str):
            L[f] = v
        else:
            for i, o, n in v:
                if i is None:
                    L[f] = rep(L[f], o, n, f"{cid}.{f}")
                else:
                    L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")
for cid, L in s["claims"].items():
    print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words")
    if len(L["short"].split()) > 30: sys.exit(f"{cid}: short answer over 30 words")
for page, st, fs in TF:
    hits = [t for t in s["tf"][page] if t["statement"] == st]
    if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
    for f, (o, n) in fs.items():
        hits[0][f] = rep(hits[0][f], o, n, f"card {page}.{f}")

for p, obj in ((CF, d), (sp, s)):
    json.dump(obj, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
