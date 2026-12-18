#!/usr/bin/env python3
"""h36 editor's full read, group B (18 December 2026): apply the fixes in data/verification/v65/h36/editor-full-B.md
to three new answers (w1653: cl_mph_brain_disease; w1654: cl_psi_parkinsons_pilot, cl_psi_lifespan_mice), to what this
batch's patches added to cl_mdma_social_functioning (data/claims/mdma.json, wunderli_2018) and cl_gen_deaths_excited_delirium
(data/claims/general.json, walsh_2023 and fritz_2024), and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; CL = R / "data/claims"; H = R / "data/verification/v65/h36"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read B)"
SRC = "PMC HTML full text (all sections; figures not read)"


def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)


def anchor(ref, loc, locate, extracted, role):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": SRC}


def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"


C = {
 "cl_mph_brain_disease": (INC / "v65_w1653.json", {
   "statement": [
    ("(1,369 participants aged 10.7 to 78; traumatic brain injury",
     "(1,369 participants; ages given as 10.7 to 78, which the review's table shows are the average ages of its youngest and oldest trial groups; traumatic brain injury"),
    ("found more falls on methylphenidate but no major heart or blood-vessel events.",
     "found more falls on methylphenidate but no major heart or blood-vessel events. Single trials in the table also recorded a rise in systolic blood pressure (in children after brain injury, where mild weight loss and appetite changes were also seen, and in two single-dose trials in other dementias), a trend towards higher blood pressure in another brain-injury trial, and sleeplessness and headaches in two brain-injury trials; the review's bias test was also significant for systolic blood pressure (p = 0.005)."),
    ("follow-up was at most 7.5 months and under 2 months in most trials;",
     "follow-up was 7.5 months or less in many trials and under 2 months in most;")],
   "plain": [
    ("and in single trials some people stopped because of hallucinations or an irregular heartbeat, or had more falls.",
     "and in single trials blood pressure rose, some people stopped because of hallucinations or an irregular heartbeat, or there were more falls.")],
   "population": [("Children and adults (aged 10.7 to 78)", "Children and adults (trial groups' average ages 10.7 to 78)")]},
   [anchor("park_2025", "Table 1, rows 'Kurowski et al. [22] (2019)', 'Dymowski et al. [16] (2017)', 'McDonald et al. [24] (2017)', 'Plenger et al. [25] (1996)', 'Leijenaar et al. [41] (2020)' and 'Rahman et al. [42] (2006)'",
           "Methylphenidate included mild weight loss (~1 kg), increased systolic BP (~3–6 points)",
           "Single trials in the review's Table 1: Kurowski 2019, children after traumatic brain injury (26, crossover): mild weight loss (about 1 kg), increased systolic blood pressure (about 3 to 6 points) and mild appetite changes; Dymowski 2017, brain injury: a trend of increased blood pressure; McDonald 2017 and Plenger 1996, brain injury: insomnia and headaches; Leijenaar 2020 (30, crossover) and Rahman 2006 (8, crossover), other dementias, single doses: systolic blood pressure increased (with pulse in Leijenaar, not pulse in Rahman).",
           "qualifies"),
    anchor("park_2025", "RESULTS > Study identification and characteristics, 2nd paragraph; Table 1, rows 'Mahalick et al. [14] (1998)' and 'Rosenberg et al. [15] (2013)'",
           "ages ranged from 10.7 [14] to 78 years [15]",
           "The review gives participants' ages as ranging from 10.7 to 78 years, citing two trials whose Table 1 rows give these figures as group averages: Mahalick 1998, 10.7 ± 2.9 years (brain injury, 14 in a crossover), and Rosenberg 2013, 78 ± 8 years (methylphenidate group, Alzheimer's disease).",
           "qualifies")],
   "Editor's full read: harms the review's own table records added (systolic blood pressure rises in single trials, in children after brain injury and in two single-dose trials; a trend in another; headaches and sleeplessness), with the significant bias test for systolic blood pressure (new anchor, Table 1 rows); '10.7 to 78' marked as the trial groups' average ages (new anchor, Results ¶2 and Table 1); follow-up 'at most 7.5 months' is the paper's '7.5 months or less in many' (Table 1 lists a 9-month follow-up); how-points: the stroke movement gain is below the smallest change thought to matter, single trials saw blood pressure rise."),
 "cl_mdma_social_functioning": (CL / "mdma.json", {
   "statement": [
    ("though more of the MDMA group had used cannabis in the past six months (76.3% against 53.5%).",
     "though more of the MDMA group had used cannabis in the past six months (76.3% against 53.5%) and they reported a larger lifetime amount of cannabis; 12 of the 38 also had amphetamine or cocaine in their hair above the usual cut-offs, in each case well below their MDMA."),
    ("while saying that causal readings from such a study are speculative;",
     "while saying that causal readings from such a study are speculative; they also cannot rule out that the better cognitive empathy is in fact a consequence of at least light or moderate use, and the possible harm rests only on hair levels reflecting the past 3 to 6 months set against empathy measured once;")],
   "plain": [
    ("and more often chose a fair split in a point-sharing game.",
     "and more of them chose the only fair split in a point-sharing game.")]},
   [anchor("wunderli_2018", "Discussion, 5th paragraph",
           "cannot rule out that the superior cognitive empathy of MDMA users is in fact",
           "Limits named by the authors: they cannot rule out that the MDMA group's superior cognitive empathy is in fact a consequence of at least light or moderate MDMA use; the suggested harmful effect of MDMA on cognitive empathy rests only on the correlation between drug use over the past 3 to 6 months (hair analyses) and current cognitive empathy; they suggest a longitudinal study.",
           "qualifies"),
    anchor("wunderli_2018", "Results > Demographic Characteristics and Drug Use, 2nd paragraph",
           "MDMA users reported a larger lifetime dose of cannabis",
           "26 of the 38 MDMA users had amphetamine and cocaine hair levels below the commonly accepted cut-offs; the other 12 had amphetamine and/or cocaine above them, but in each case considerably higher MDMA levels. MDMA users did not differ from controls in weekly cannabis use in the past half-year, duration of use, time since last use or positive urine tests, but reported a larger lifetime dose of cannabis; they did not differ in any tobacco or alcohol measure.",
           "qualifies")],
   "Editor's full read (h36, group B; wunderli_2018 part only; verification status unchanged, draft): two limits the authors name added (the better cognitive empathy could follow from light or moderate use; the possible harm rests on 3 to 6 months of hair against one measurement; new anchor, Discussion, 5th paragraph); the larger lifetime cannabis amount and the 12 people with other stimulants above cut-offs added (new anchor, Results > Demographic Characteristics and Drug Use, 2nd paragraph); plain: 'more of them chose the only fair split' for 'more often'; LSD and mescaline cards give odds as 'more/less likely to report', not 'more/less difficulty'."),
 "cl_psi_parkinsons_pilot": (INC / "v65_w1654.json", {
   "statement": [
    ("two of five computer thinking tasks improved at both time points and a third at one month only, as did a task of mental flexibility.",
     "two of five computer thinking tasks and a task of mental flexibility improved at both time points, and a third computer task at one month only."),
    ("Care partners also reported fewer neuropsychiatric symptoms,",
     "Care partners also reported less severe neuropsychiatric symptoms,")],
   "plain": [
    ("and hope can explain some gains.", "and hope may explain some gains.")]},
   [anchor("bradley_2025", "Abstract, 1st paragraph",
           "as safety concerns have excluded people with neurodegenerative disease from previous trials",
           "The authors write that psilocybin's potential in Parkinson's disease is unknown, as safety concerns have excluded people with neurodegenerative disease from previous trials, and that this study gives the first data on psilocybin's effects in any neurodegenerative disease.",
           "qualifies")],
   "Editor's full read: the earlier trials' exclusion of people with neurodegenerative disease now anchored (new anchor, Abstract); the thinking tasks worded as the Results give them (Paired Associates Learning, Spatial Working Memory and reversal learning at both time points, Match to Sample at one month only); care partners reported less severe, not fewer, neuropsychiatric symptoms (NPI-Q severity); plain: hope 'may', not 'can', explain some gains."),
 "cl_psi_lifespan_mice": (INC / "v65_w1654.json", {
   "statement": [
    ("were alive when the study ended at ten months,",
     "were alive when the study ended at ten months (as its protocol required, once half of one group had died),"),
    ("nothing here is about mushrooms or about taking psilocybin repeatedly.",
     "nothing here is about mushrooms or about people taking psilocybin.")],
   "plain": [
    ("Old female mice given psilocybin were more often still alive ten months later:",
     "More of the old female mice given psilocybin were still alive ten months later:"),
    ("Mouse and dish findings often do not hold in people, and no person was studied.", "No person was studied.")]},
   [],
   "Editor's full read: the study's end (once half of one group had died, per protocol) stated; 'nothing about taking psilocybin repeatedly' corrected (the mice were given it ten times) to 'nothing about people taking psilocybin'; plain and card: 'more of the mice' / 'a larger share' for 'more often'; the plain's unanchored general sentence about mouse findings taken out."),
 "cl_gen_deaths_excited_delirium": (CL / "general.json", {
   "statement": [
    ("written by emergency physicians (Walsh et al., 2023; Western Journal of Emergency Medicine; no conflicts or funding declared), reports that",
     "written by emergency physicians (Walsh et al., 2023; Western Journal of Emergency Medicine; no conflicts or funding declared), who write that severe agitation carries a heightened risk of significant harm to the patient, to staff or both, reports that"),
    ("a meta-analysis finding that being Black was an independent risk factor for death among people given the label.",
     "a meta-analysis finding that being Black was an independent risk factor for death among people given the label. They note the reading of a 2021 report by another task force of the same college, that people of colour more often have dangerous encounters with police, so Black men may be given the label more often because they meet police more often; they add that they may also be suspected of being dangerous more often because of a biased idea of the label."),
    ("They recommend that emergency medicine avoid the concept and that renaming alone is not enough,",
     "Finding little medical evidence for a distinct condition, growing evidence that the label goes with health inequities, and evidence that the term is associated with patient harm, they recommend that emergency medicine avoid the concept and that renaming alone is not enough,"),
    ("against 5 of 20 revised in 2023 or 2024 (P = .01). Its limits:",
     "against 5 of 20 revised in 2023 or 2024 (P = .01). The authors add, citing others, that the term has been used to justify inappropriate restraint based on race and ethnicity, gender and mental illness. Its limits:")],
   "plain": [
    ("Apart from US medical examiners, no leading medical body has adopted it,",
     "Apart from the US National Association of Medical Examiners, no leading medical body had adopted it by 2023,"),
    ("though a US survey they cite found fewer Black than White adults had ever used powder cocaine or meth.",
     "though a US survey they cite found that a smaller share of Black than White adults had ever used powder cocaine or meth (and a slightly larger share had used crack)."),
    ("Severe agitation itself is real and risky.",
     "Severe agitation itself is real and carries a heightened risk of serious harm, they write.")]},
   [anchor("walsh_2023", "Introduction > Excited Delirium Is a Health Equity Issue, 4th paragraph",
           "It may be that Black men are labeled with ExD more often because they interact",
           "The authors note that the 2021 ACEP task force report suggests differential assessment may occur because persons of color more frequently have dangerous encounters with law enforcement; they write that Black men may be labelled with the term more often because they interact with law enforcement more frequently, but may also be more often suspected of being dangerous because of an inherently biased conception of it.",
           "qualifies"),
    anchor("walsh_2023", "Introduction, 1st paragraph",
           "given the heightened risk of significant harm to the patient, the healthcare worker",
           "The authors, emergency physicians, write that evaluating a patient with severe agitation or 'excited delirium' requires balancing humane treatment with staff safety, given the heightened risk of significant harm to the patient, the healthcare worker, or both.",
           "qualifies"),
    anchor("fritz_2024", "Discussion, 1st paragraph",
           "It has been used to justify inappropriate restraint based on race and ethnicity",
           "The authors write, citing others, that the term has been characterized as lacking medical accuracy and historically subject to misapplication, and that it has been used to justify inappropriate restraint based on race and ethnicity, gender, and mental illness.",
           "qualifies")],
   "Editor's full read (h36, group B; walsh_2023 and fritz_2024 parts only; verification back to metadata-verified until the new anchors are checked): the other reading Walsh et al. name for the racial gap (more police encounters, from the 2021 task force report) added beside theirs (new anchor, Health Equity ¶4); their reasons for avoiding the term (little evidence for a distinct condition, inequities, patient harm; anchor 28) added; Fritz et al.'s cited harm (the term used to justify inappropriate restraint) added (new anchor, Discussion ¶1); 'severe agitation is risky' anchored (new anchor, Introduction ¶1); 'US medical examiners' is the National Association of Medical Examiners, as of 2023 (plain, how-point, card); 'fewer Black adults' is a smaller share, with crack slightly the other way; 'studies they cite' for the one city's figures is one study; the survey cards name the 2020 survey."),
}

LINES = {
 "w1653_simple.json": {
  "cl_mph_brain_disease": {
   "how": [(1, "the gain in movement after stroke was smaller than patients would be expected to notice.",
            "the gain in movement after stroke was smaller than the smallest change thought to matter to patients."),
           (2, "Pulse rose slightly, and trials reported stomach upset, poor sleep and less appetite.",
            "Pulse rose slightly, and trials reported stomach upset, poor sleep and less appetite; in single trials blood pressure rose.")]},
 },
 "w1654_simple.json": {
  "cl_gen_deaths_excited_delirium": {
   "how": [(0, "Apart from US medical examiners, no leading medical body adopted it;",
            "Apart from the US National Association of Medical Examiners, no leading medical body had adopted it by 2023;"),
           (1, "studies they cite found Black people were 56% of cases given it in one city, against 35% White.",
            "a study they cite found Black people were 56% of cases given it in one city, against 35% White.")]},
 },
}

TF = {
 "w1653_simple.json": [
  ("lsd", "In a large US survey, people who had ever taken LSD reported slightly more difficulty dealing with strangers than people who had not.",
   {"statement": ("reported slightly more difficulty dealing with strangers than people who had not.",
                  "were slightly more likely to report difficulty dealing with strangers than people who had not.")}),
  ("lsd", "In a large US survey, people who had ever taken ecstasy reported slightly less social difficulty, while people who had taken LSD reported slightly more.",
   {"statement": ("people who had ever taken ecstasy reported slightly less social difficulty, while people who had taken LSD reported slightly more.",
                  "people who had ever taken ecstasy were slightly less likely to report social difficulty, while people who had taken LSD were slightly more likely.")}),
  ("mescaline", "In a large US survey, people who had ever taken mescaline reported slightly less difficulty dealing with strangers.",
   {"statement": ("reported slightly less difficulty dealing with strangers.", "were slightly less likely to report difficulty dealing with strangers.")}),
 ],
 "w1654_simple.json": [
  ("psilocybin", "In one lab study, old female mice given psilocybin were more often alive ten months later than mice given salt water.",
   {"statement": ("old female mice given psilocybin were more often alive ten months later than mice given salt water.",
                  "a larger share of old female mice given psilocybin were alive ten months later than of mice given salt water.")}),
  ("general", "Apart from US medical examiners, no leading US medical body has adopted 'excited delirium' as a diagnosis.",
   {"statement": ("Apart from US medical examiners, no leading US medical body has adopted 'excited delirium' as a diagnosis.",
                  "Apart from the US National Association of Medical Examiners, no leading medical body had adopted 'excited delirium' as a diagnosis by 2023."),
    "why": ("The US psychiatrists' and doctors' associations opposed it,",
            "Emergency doctors reported this in 2023; the US psychiatrists' and doctors' associations opposed it,")}),
  ("cocaine", "Black adults in the US are more likely than White adults to have ever used powder cocaine.",
   {"statement": ("Black adults in the US are more likely than White adults to have ever used powder cocaine.",
                  "In a 2020 US survey, a larger share of Black than White adults had ever used powder cocaine."),
    "why": ("Yet studies they cite found", "Yet a study they cite found")}),
  ("methamphetamine", "Black adults in the US are more likely than White adults to have ever used meth.",
   {"statement": ("Black adults in the US are more likely than White adults to have ever used meth.",
                  "In a 2020 US survey, a larger share of Black than White adults had ever used meth."),
    "why": ("Yet studies they cite found", "Yet a study they cite found")}),
 ],
}

# "--only ID [ID ...]": apply only these claims' fields and anchors (used once, when another reader's script rewrote
# data/claims/general.json between this script's read and write; lines and cards are then left as they are)
# "--root DIR": apply to another copy of the repository (used to build the commit from HEAD without other readers' edits)
argv = sys.argv[1:]
if "--root" in argv:
    R = pathlib.Path(argv[argv.index("--root") + 1]); INC = R / "data/claims/_incoming"; CL = R / "data/claims"; H = R / "data/verification/v65/h36"
    for k, v in list(C.items()):
        C[k] = (R / v[0].relative_to(pathlib.Path(__file__).resolve().parents[2]),) + v[1:]
if "--only" in argv:
    only = []
    for x in argv[argv.index("--only") + 1:]:
        if x.startswith("--"): break
        only.append(x)
    C ={k: v for k, v in C.items() if k in only}; LINES = {}; TF = {}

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
    if new and c.get("verification", {}).get("status") == "ai-anchored":
        c["verification"]["status"] = "metadata-verified"  # back until the new anchors are checked
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors", c.get("verification", {}).get("status"))

for fn, claims in LINES.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for cid, fs in claims.items():
        L = d["claims"][cid]
        for f, v in fs.items():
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

for fn in LINES:
    for cid, L in out[H / fn]["claims"].items():
        print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words; how", len(L["how"]), "how_src", len(L["how_src"]))

for p, d in out.items():
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("wrote", p.relative_to(R))
