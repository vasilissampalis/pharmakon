"""Writer 1556, fix pass after checker 1566 (batch h34): carries the checker's trims and the editor's points through
cl_ghb_alcohol_medicine (data/claims/ghb-gbl.json), cl_gen_recovery_workers and cl_coc_crack_pipes (_incoming/v65_w1556.json),
and the lines file. Run once from the repository root: python3 -I data/verification/v65/h34/w1556_fix.py"""
import json
D = "2026-12-18"; LB = "AI reader 1556 (v65 writer), from the PDF"
SG = "PMC HTML full text of Guiraud et al. (2022), PMC9548946 (open access), read as prepared text (pmc.txt)"
SGo = "PMC HTML full text of Goplerud et al. (2017), PMC5671784 (open access), read as prepared text (pmc.txt)"

def A(ref, loc, locate, ext, role, sr):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": loc, "locate": locate, "extracted": ext,
            "role": role, "anchor_status": "ai-located", "located_by": LB, "located_on": D, "source_read": sr}

def rep(c, field, old, new):
    assert c[field].count(old) == 1, (c["id"], field, old[:60], c[field].count(old))
    c[field] = c[field].replace(old, new)

def bump(c, change):
    a, b, p = (int(x) for x in c["version"].split("."))
    c["version"] = f"{a}.{b}.{p + 1}"
    c["changelog"].append({"version": c["version"], "date": D, "change": change})

# ---- GHB (published file)
F = "data/claims/ghb-gbl.json"
cs = json.load(open(F, encoding="utf-8"))
g = [c for c in cs if c["id"] == "cl_ghb_alcohol_medicine"][0]
assert g["version"] == "0.3.0"
g["evidence"] += [
    A("guiraud_2022", "Methods > Treatments/interventions, 1st paragraph",
      "The study medications (SMO and placebo) were supplied by the sponsor of the study",
      "The study medications, sodium oxybate and placebo, were supplied by the sponsor of the study in identical numbered bottles; sponsor, investigators and patients were blind to treatment assignment during the full study period.",
      "qualifies", SG),
    A("guiraud_2022", "Methods > Statistical methods, 5th paragraph",
      "were considered as relapse to alcohol for CAD, CAR, and time to first relapse",
      "Dropout and missing data were assumed to be missing not at random and were considered as relapse to alcohol for days without alcohol, continuous abstinence and time to first relapse; a sensitivity analysis used multiple imputation.",
      "qualifies", SG),
]
rep(g, "statement", "314 adults with alcohol dependence (80 in 100 men, by the abstract; aged 21 to 75;", "314 adults with alcohol dependence (aged 21 to 75;")
rep(g, "population", " (80% men by the abstract, aged 21 to 75,", " (aged 21 to 75,")
rep(g, "plain", "those on the medicine had about 32 to 43 more days without alcohol, depending on the analysis,",
    "those on the medicine had about 28 to 43 more days without alcohol, depending on the analysis,")
rep(g, "plain", "Side effects were about as common as with the dummy; one overdose and one case of suicidal depression on the medicine were judged linked to it, no side effect linked to misuse was reported,",
    "Side effects were about as common as with the dummy (29 of 154 people against 32 of 160); the investigators linked one overdose and one case of suicidal depression on the medicine to it, and one drug toxicity on the dummy; no side effect linked to misuse was reported,")
rep(g, "plain", "An older review of 13 small trials, mostly in Italy, found some short-term help with withdrawal and with staying off alcohol, but called the evidence too thin to be sure; its authors say GHB should be given only under strict medical supervision and not to people who use several drugs, because it can be misused and craved.",
    "An older review of 13 small trials, mostly in Italy, found some short-term help with withdrawal and with staying off alcohol, but called the evidence too thin to be sure; dizziness was its most common side effect, in nearly 20 in 100 people, and one trial saw craving for GHB in 2 of its patients.")
bump(g, "Fix pass after checker 1566 (AI reader 1556): '80 in 100 men' dropped; new anchors for the sponsor supplying the medicines and for dropouts counted as drinking; plain gives 28 to 43 days, the side-effect counts, the placebo-side toxicity and the review's dizziness; the reviewers' advice on supervision and polydrug use now stands in the statement only.")
json.dump(cs, open(F, "w", encoding="utf-8"), indent=1, ensure_ascii=False); open(F, "a").write("\n")

# ---- staged claims
F2 = "data/claims/_incoming/v65_w1556.json"
st = json.load(open(F2, encoding="utf-8"))
r = [c for c in st if c["id"] == "cl_gen_recovery_workers"][0]
k = [c for c in st if c["id"] == "cl_coc_crack_pipes"][0]
r["evidence"].append(A("goplerud_2017", "Notes (conflicts of interest)", "The authors have no conflicts of interest",
                       "The authors state that they have no conflicts of interest.", "qualifies", SGo))
rep(r, "statement", "analysed to build a free cost calculator for employers", "analysed to build a cost calculator for employers")
rep(r, "statement", "; elsewhere the paper says their rate of staying with one employer was nearly identical to other workers' in their sector. ", ". ")
rep(r, "statement", "; and they were less likely to smoke than workers who never had a disorder. ", ". ")
rep(r, "statement", "Untreated disorders did go with real costs: workers with a current disorder", "Current disorders did go with real costs: workers with one")
rep(r, "statement", "the comparisons are not adjusted for age or anything else, and people with past treatment and no current disorder were older (10 in 100 under 25, against 27 in 100 of people with no disorder and 35 in 100 of people with a disorder)",
    "the comparisons are not adjusted for age or anything else, and in the general population people who reported past treatment and no current disorder were older (10 in 100 under 25, against 27 in 100 of people with no disorder and 35 in 100 of people with a disorder)")
rep(r, "statement", "and the paper describes a tool built for employers, meant to show the costs they can avoid when workers get treatment.",
    "and the paper describes a tool for employers, meant to show the savings they can make when workers with a disorder get treatment.")
rep(r, "plain", "Untreated problems did cost more: workers with a current substance use disorder said they missed about 15 days a year, and 29 with a pain medicine problem. ",
    "Current problems did go with more missed work: workers with a current substance use disorder said they missed about 15 days a year, and 29 with a pain medicine problem. ")
rep(r, "plain", "people in recovery were older, the groups were not matched,",
    "the comparisons were not adjusted for age or anything else, in the wider population people with past treatment were older,")
r["grade"]["domains"]["risk_of_bias"]["note"] = ("Self-reported survey answers without tests; comparisons not adjusted for age or anything else (in the general population, "
    "people with past treatment and no current disorder were older); 'in recovery' defined by the authors; two different shares of workers with past "
    "treatment in the paper; most figures in tables not available in the text read.")
bump(r, "Fix pass after checker 1566 (AI reader 1556): 'nearly identical rates', smoking and 'free' dropped; 'no conflicts' anchored anew; the age gap said to be from the general population; 'untreated' replaced by 'current'.")

rep(k, "plain", "Does handing out free crack pipes do any good? Probably some. In Vancouver, as the health authority started giving out free safer smoking kits from 2011, the share of people who smoke crack getting",
    "Does handing out free crack pipes do any good? Possibly. In Vancouver, among people who had injected drugs and smoked crack, as the health authority started giving out free safer smoking kits from 2011, the share getting")
rep(k, "plain", "they were less likely to report these problems", "they were a little less likely to report these problems")
rep(k, "plain", "getting pipes from both showed no such link.", "getting pipes from both did not go with fewer problems.")
bump(k, "Fix pass after checker 1566 (AI reader 1556): plain says 'Possibly', names the group (people who had injected drugs), 'a little less likely', and that mixed sources did not go with fewer problems.")
json.dump(st, open(F2, "w", encoding="utf-8"), indent=1, ensure_ascii=False)

# ---- lines: replacement card for the removed shared-pipe card
F3 = "data/verification/v65/h34/w1556_simple.json"
s = json.load(open(F3, encoding="utf-8"))
coc = s["tf"]["cocaine"]
assert len(coc) == 1, len(coc)
coc.append({"claim": "cl_coc_crack_pipes",
            "statement": "In the Vancouver study, by 2014 most people who had injected drugs and smoked crack got their crack pipes only from health services.",
            "answer": True,
            "why": "62 in 100 did, up from 7 in 100 in 2005, after free safer smoking kits were handed out from 2011. Pipe sources were self-reported."})
json.dump(s, open(F3, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("done")
