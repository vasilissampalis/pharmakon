#!/usr/bin/env python3
"""h35 editor's full read, group E (18 December 2026): apply the fixes in data/verification/v65/h35/editor-full-E.md
to the three answers of writer 1610 (cl_meth_precursor_rules, cl_can_prosocial, cl_lsd_reading_emotions), their lines
and their myth-or-fact cards. Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h35"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read E)"
FN = "v65_w1610.json"; SIMPLE = "w1610_simple.json"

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

# claim id -> ({field: [(old, new)]}, {anchor index: [(old, new)]} for checked anchors, new anchors, changelog)
C = {
 "cl_meth_precursor_rules": ({
   "statement": [
    ("Neither overall methamphetamine arrests nor non-fatal methamphetamine poisonings changed right after the 2009 rules: their breaks came only in 2013 (arrests from February 2013, poisonings from November 2013),",
     "Neither overall methamphetamine arrests nor non-fatal methamphetamine poisonings changed right after the 2009 rules, by the author's reading: in the years after the rules their breaks came only in 2013 (arrests from February 2013, the second break in that series, the first not dated in the text read; poisonings from November 2013, that series' only break),"),
    ("and in the organised-crime series of foreign and Vietnamese nationals, followed by further rises between 2012 and 2014.",
     "and, by the confidence intervals of breaks dated 2013 (September and January), in the organised-crime series of foreign and Vietnamese nationals, followed by further rises between 2012 and 2014."),
    ("and concludes that the rules plausibly did not lower arrests or poisonings and were not necessarily effective in suppressing the market.",
     "and concludes that overall arrests and poisonings plausibly did not increase in relation to the rules, that such rules might lead to more international and organised crime groups, which impose significant costs on society, and that they are not necessarily effective in suppressing the market or non-fatal poisonings."),
    ("and the shift to organised groups had been suggested earlier from official reports (the paper's reference 29).",
     "and the shift to organised groups had been suggested earlier from official reports in the author's own earlier review (the paper's reference 29).")],
   "magnitude": [
    ("overall methamphetamine arrests, break 2013/2 (interval 2012/8 to 2013/5), higher mean after;",
     "overall methamphetamine arrests, second break 2013/2 (interval 2012/8 to 2013/5; the first break not dated in the text read), higher mean after;")]},
   {},
   [],
   "Editor's full read: the conclusion given in the author's words (overall arrests and poisonings 'plausibly did not increase' in relation to the rules, not 'did not lower'), with the cost to society of more organised crime groups the author names; February 2013 is the overall arrest series' second break (the first not dated in the text read), and 'no change right after the rules' is the author's reading; the foreign and Vietnamese organised-crime breaks are dated 2013, only their confidence intervals reach back to 2009 and 2010; reference 29 is the author's own earlier review; a card's why links the 2013 rise to the police priorities as the author does; a second card added (foreign nationals' arrests)."),
 "cl_can_prosocial": ({
   "statement": [
    ("The groups did not differ on trust in peers,", "The groups showed no significant differences in trust in peers,"),
    ("More recent use went with higher empathy, harm-avoidance and fairness scores",
     "Across the whole sample, more recent use went with higher empathy, harm-avoidance and fairness scores"),
    ("Men who used cannabis scored higher on agreeableness (d = 0.91).",
     "Men who used cannabis scored higher on agreeableness (d = 0.91). Before adjustment, the users as a whole, women and men together, also scored higher on overall aggression (Table 2: 35.49 against 33.03, d = 0.35); in the analysis by sex the difference was found only in women. The authors read their results as suggesting a positive effect of cannabis on prosociality with no rise in antisocial motives in the overall sample; that is their reading, not a measurement."),
    ("The study was funded by donors to the University of New Mexico Medical Cannabis Research Fund.",
     "The authors thank the donors to the University of New Mexico Medical Cannabis Research Fund for making the research possible.")],
   "plain": [
    ("not an effect of cannabis, but that is their reading.",
     "not an effect of cannabis, but that is their reading. Before other differences were allowed for, the students who used cannabis, women and men together, also scored a little higher on aggression overall."),
    ("The study was funded by donors to a medical cannabis research fund.",
     "The authors thank donors to a medical cannabis research fund for making the study possible.")]},
   {5: [("Controlling for age, sex, income and ethnicity, the text states", "Controlling for age, sex, income and ethnicity among the entire sample, the text states")]},
   [anchor("vigil_2022", "Results, 1st paragraph; Table 2, row 'Aggression (overall score)'",
           "Aggression (overall score) | 33.03 (6.96) | 35.49 (7.01) | − 2.08* | .35",
           "Raw mean overall Aggression score, non-users against cannabis users (women and men together, before adjustment): 33.03 (6.96) against 35.49 (7.01), t = −2.08, marked significant, Cohen's d = .35.",
           "qualifies", SRC)],
   "Editor's full read: a harm the paper's own table reports added (before adjustment, users as a whole scored higher on overall aggression, Table 2; new anchor), beside the authors' reading of no rise in antisocial motives; non-significant differences said as 'no significant differences', not 'did not differ'; the recency correlations are across the whole sample (anchor narrowed to the paper's words); the research fund as the paper states it (donors thanked for making the research possible); a card leads with helping and caring for others (clear before and after adjustment), not empathy (clear only after)."),
 "cl_lsd_reading_emotions": ({
   "statement": [
    ("and also reported small rises in 'bad drug effect' and fear.",
     "and also reported small rises in 'bad drug effect' and fear (the paper adds that the fear effect was significant only with both studies together)."),
    ("findings need replicating with other tests.",
     "findings need replicating with other tests. The authors, with psychotherapy in mind, expect the lower recognition of negative emotions to help the bond between patient and therapist, which is their reading, not a finding, and say the relevance of the drop in cognitive empathy for therapy is unclear.")],
   "plain": [
    ("Some effects showed only at the larger amount or only when both studies were combined.",
     "Some effects showed in only one of the two studies or only when both studies were combined."),
    ("LSD also raised blood pressure, heart rate and body temperature,",
     "LSD also brought small rises in fear and in feeling a bad drug effect, raised blood pressure, heart rate and body temperature,")]},
   {5: [("small dose-dependent increases in bad drug effect and fear;",
         "small dose-dependent increases in bad drug effect and fear (a significant main effect of LSD on fear, but no significant effects in the individual studies);")]},
   [anchor("dolder_2016b", "DISCUSSION, 7th paragraph; DISCUSSION, 2nd paragraph",
           "can be expected to reduce the perception of negative emotions and facilitate the therapeutic alliance",
           "The authors conclude that these effects of LSD in healthy participants likely have translational relevance to LSD-assisted psychotherapy and can be expected to reduce the perception of negative emotions and facilitate the therapeutic alliance; they add that the relevance of deficits in cognitive empathy for the therapeutic process is unclear.",
           "qualifies", SRC)],
   "Editor's full read: the small rises in fear and in a bad drug effect added to the plain and a how-point (a harm the paper reports), with the paper's hedge that the fear effect held only with both studies together (anchor narrowed to the paper's words); lines and plain say 'in only one of the two studies', not 'at the larger amount'; the authors' therapeutic reading of the lower recognition of negative emotions, and their note that the drop in cognitive empathy is of unclear relevance, added as their reading (new anchor, Discussion 7th and 2nd paragraphs); a card says two small lab studies."),
}

LINES = {
 "cl_lsd_reading_emotions": {
   "how": [(2, "clearly so only in the study given more LSD and mainly", "clearly so in only one of the two studies and mainly"),
           (3, "LSD raised blood pressure, heart rate and body temperature,", "LSD brought small rises in fear, raised blood pressure, heart rate and body temperature,")]},
}

TF = [
 ("methamphetamine", "In Czech records, after the country tightened rules on medicines used to make meth, meth arrests and hospital poisonings did not fall.",
  {"why": ("Both were higher from 2013, after a change in police priorities put drug markets among them.",
           "Both were higher from 2013, which the author links mainly to a change in police priorities that year.")}),
 ("cannabis", "In one study of psychology students in New Mexico, those with THC in their urine rated themselves as more empathic than those without.",
  {"statement": ("rated themselves as more empathic than those without.", "rated themselves higher on helping and caring for others than those without."),
   "why": ("It shows a link, not that cannabis causes empathy.", "It shows a link, not that cannabis makes people kinder.")}),
 ("lsd", "In a lab study, people on LSD were worse at recognising fearful faces than on a dummy pill.",
  {"statement": ("In a lab study,", "In two small lab studies,")}),
]
NEW_TF = [
 ("methamphetamine", {"claim": "cl_meth_precursor_rules",
   "statement": "In Czech police records, arrests of foreign nationals over meth and its chemicals rose soon after the country tightened rules on cold medicines used to make meth.",
   "answer": True,
   "why": "The author reads this as the trade moving to organised and foreign groups. Arrests show who was caught, not how big the trade was."}),
]

p = INC / FN; d = json.load(open(p, encoding="utf-8"))
for cid, (fields, aedits, new, log) in C.items():
    hits = [x for x in d if x["id"] == cid]
    if len(hits) != 1: sys.exit(f"{cid}: {len(hits)} claims")
    c = hits[0]
    for f, pairs in fields.items():
        for o, n in pairs:
            c[f] = rep(c[f], o, n, f"{cid}.{f}")
    for i, pairs in aedits.items():
        for o, n in pairs:
            c["evidence"][i]["extracted"] = rep(c["evidence"][i]["extracted"], o, n, f"{cid}.evidence[{i}]")
    c["evidence"].extend(new)
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

ps = H / SIMPLE; s = json.load(open(ps, encoding="utf-8"))
for cid, fs in LINES.items():
    L = s["claims"][cid]
    for f, v in fs.items():
        if isinstance(v, str): L[f] = v
        else:
            for i, o, n in v: L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")
for page, st, fs in TF:
    hits = [i for i, t in enumerate(s["tf"][page]) if t["statement"] == st]
    if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
    for f, (o, n) in fs.items():
        s["tf"][page][hits[0]][f] = rep(s["tf"][page][hits[0]][f], o, n, f"card {page}.{f}")
for page, item in NEW_TF:
    if any(t["statement"] == item["statement"] for t in s["tf"][page]): sys.exit("card already there")
    s["tf"][page].append(item)

for cid, L in s["claims"].items():
    print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words; how", len(L["how"]), "how_src", len(L["how_src"]))
for page, items in s["tf"].items(): print("cards", page, len(items))

json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
json.dump(s, open(ps, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(ps, "a").write("\n")
print("wrote", p.relative_to(R), ps.relative_to(R))
