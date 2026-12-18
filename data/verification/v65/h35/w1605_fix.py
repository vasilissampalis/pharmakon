#!/usr/bin/env python3
"""Writer 1605, batch h35, fix pass after checker 1615 (editor's points of 18 December 2026). Edits the applied files in place.
Run once from the repo root with python3 -I. Never re-run w1605_make.py (it would overwrite the checked anchors)."""
import json

D = "2026-12-18"
CL = "data/claims/_incoming/v65_w1605.json"
SI = "data/verification/v65/h35/w1605_simple.json"
claims = json.load(open(CL, encoding="utf-8"))
C = {c["id"]: c for c in claims}


def rep(obj, field, old, new):
    assert old in obj[field], (obj.get("id"), field, old[:60])
    obj[field] = obj[field].replace(old, new)


def anchor(ref, locator, locate, extracted, role, src):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate, "extracted": extracted,
            "role": role, "anchor_status": "ai-located", "located_by": "AI reader 1605 (v65 writer), from the PMC full text", "located_on": D,
            "source_read": src}


# ---------- ecstasy ----------
m = C["cl_mdma_party_risk"]
VS = "PMC full text PMC7249611"
rep(m, "statement",
    "Harms the paper states plainly: the authors conclude that ecstasy is not a safe substance and that its use still implies a considerable health "
    "risk; overheating is the most commonly reported harm, overheating and low blood sodium were the most severe signs in emergency reports, and a "
    "considerable number of deaths have been described after a single pill.",
    "Harms the paper states plainly: the authors conclude that ecstasy is not a safe substance and that its use still implies a considerable health "
    "risk that should not be underestimated; overheating (hyperthermia) is the most commonly reported harm in both non-fatal and fatal cases; in "
    "emergency-department reports the most severe signs were overheating and low blood sodium (hyponatraemia); and a considerable number of deaths "
    "have been described after a single pill, which may partly be due to circumstances leading to overheating; in case studies the amount taken "
    "predicted how severe the outcome was poorly, while how high and how long the overheating was predicted it.")
rep(m, "statement",
    "which the authors say does not by itself show that the combination caused the difference;",
    "which, the authors write, does not necessarily mean that the combination is more harmful than ecstasy alone;")
rep(m, "statement",
    "recorded deaths per person who used the drug in the past year were 0.35 in 100 for heroin and morphine, 0.05 in 100 for cocaine and 0.005 in 100 "
    "for amphetamine.",
    "recorded deaths per person who used the drug in the past year were 0.35 in 100 for heroin and morphine (1,164 deaths among about 335,000 people), "
    "0.05 in 100 for cocaine (432 among about 875,000) and 0.005 in 100 for amphetamine: in England and Wales, ecstasy's 1 in 10,000 was a fifth of "
    "cocaine's 1 in 2,000, and heroin and morphine's was about 35 times ecstasy's and 7 times cocaine's (editors' calculation); fewer people used "
    "heroin or morphine than ecstasy (about 335,000 against 550,000), yet about 21 times as many deaths were recorded (1,164 against 56, editors' "
    "calculation).")
rep(m, "statement",
    "and one per 95 doses of GHB (1.05 in 100), worked out the same way:",
    "and one per 95 doses of GHB (1.05 in 100), worked out the same way; for severe incidents alone, one per 3,400 ecstasy pills, one per 6,000 "
    "cocaine doses and one per 212 GHB doses:")
rep(m, "plain",
    "In British death records, deaths linked to ecstasy came to about 1 in 10,000 people who used it in a year in England and Wales (about 1 in 1,660 in "
    "Scotland), close to cocaine and far below heroin and morphine (about 1 in 290).",
    "In death records for England and Wales, deaths linked to ecstasy came to about 1 in 10,000 people who used it in a year (about 1 in 1,660 in "
    "Scotland), against about 1 in 2,000 for cocaine and about 1 in 290 for heroin and morphine.")
rep(m, "plain",
    "That does not make ecstasy safe, and the authors say so: about 1 in 70 people who used it had some incident in a year, mostly mild; overheating is "
    "the commonest harm; deaths have followed a single pill; and incidents involving other drugs too, mostly alcohol and GHB, were more often serious.",
    "That does not make ecstasy safe, and the authors say so: an estimated 1 in 70 people who used it had some incident in a year, mostly mild; "
    "overheating is the harm reported most often; deaths have followed a single pill; and incidents involving other drugs too, mostly alcohol and GHB, "
    "were more often moderate or severe, though the authors say this does not necessarily mean the mix was more harmful.")
rep(m, "magnitude", "heroin and morphine 0.35% (1 in 290),",
    "heroin and morphine 0.35% (1 in 290; 1164 deaths among 335,000),")
m["grade"]["reasoning"] = m["grade"]["reasoning"].replace(
    "recorded ecstasy-related deaths per person were near cocaine's and far below heroin and morphine's",
    "recorded ecstasy-related deaths per person in England and Wales were a fifth of cocaine's and far below heroin and morphine's")
assert "a fifth of cocaine's" in m["grade"]["reasoning"]
m["evidence"] += [
    anchor("vanamsterdam_2020", "Conclusion, 1st paragraph",
           "the use of ecstasy still implies a considerable health risk that should not be underestimated",
           "The Conclusion states that ecstasy use can be harmful and fatalities have been reported; the estimated risk of any acute adverse event is about one in 70 people who used ecstasy or one in 340 pills, and about one in 900 pills for moderate to severe incidents; given its widespread use the number of deaths is relatively low and per person comparable to amphetamine, cocaine and alcohol-specific deaths but substantially lower than opiate deaths; however, ecstasy use still implies a considerable health risk that should not be underestimated.",
           "qualifies", VS),
    anchor("vanamsterdam_2020", "Discussion > Data quality, 1st paragraph",
           "hyperthermia is the most commonly reported adverse effect of ecstasy use",
           "Hyperthermia is the most commonly reported adverse effect of ecstasy use in both non-fatal and fatal cases, but reports generally fail to document the circumstances and doses that induced it; ecstasy-related emergency attendances are poorly registered because ecstasy lacks a unique ICD-10 code.",
           "qualifies", VS),
    anchor("vanamsterdam_2020", "Introduction, 4th paragraph",
           "The most severe clinical signs were hyperthermia and hyponatraemia",
           "Numerous MDMA-related deaths have been reported world-wide in emergency-department reports; most patients had used ecstasy in a large variety of doses and often with other substances, and the most severe clinical signs were hyperthermia and hyponatraemia.",
           "qualifies", VS),
]
m["changelog"].append({"version": "0.1.2", "date": D, "change": "Fix pass after checker 1615 (AI reader 1605): harms re-anchored at their own paragraphs (Conclusion; Discussion > Data quality; Introduction), dose 'poorly predictive', England and Wales gap stated as a fifth of cocaine's, the mixing caution as the authors' own; heroin, cocaine and severe-incident figures added from checked anchors."})
m["version"] = "0.1.2"

# ---------- psilocybin shops ----------
p = C["cl_psi_canada_dispensaries"]
MS = "PMC full text PMC11962669"
rep(p, "statement",
    "19 of 22 gave at least one warning, but 7 (31.8 in 100) warned",
    "Of the 22, 12 (54.5 in 100) warned about use by specific groups at risk: 7 (31.8 in 100) warned")
rep(p, "statement",
    "would breach the rules for advertising prescription drugs and for promoting cannabis,",
    "would breach the standards for advertising prescription drugs to the public, and that the rules for promoting cannabis similarly prohibit "
    "health claims,")
rep(p, "statement",
    "and raise concern, not measured here, that snack look-alikes could be eaten by accident, as with cannabis edibles.",
    "and call for research on whether accidental eating of psilocybin products will rise, as it has with cannabis edibles; this was not measured.")
rep(p, "statement", "the setting of most trials,", "the setting of most depression trials, the authors note,")
rep(p, "plain",
    "Nearly all had websites, most offered delivery, fewer than half had even a tick-box age check, and none asked for ID.",
    "Nearly all had websites; of the 50 with websites, most offered delivery, fewer than half had even a tick-box age check, and none asked for ID.")
rep(p, "plain",
    "Warnings that matter were rare: about a third warned people with a history of psychosis or bipolar disorder, and fewer warned about pregnancy or driving.",
    "Specific warnings were rare: about a third warned people with a history of psychosis or bipolar disorder, and fewer warned about pregnancy or driving.")
rep(p, "plain",
    "Two in three shops sold mushroom sweets made to look like famous snack brands.",
    "Of the 46 shops whose products could be listed, two in three sold at least one product made to look like a brand-name snack.")
p["evidence"].append(anchor("matsukubo_2025", "Introduction, 2nd paragraph",
    "In Canada, psilocybin products remain unlicensed. However, there are 2 primary pathways",
    "In Canada psilocybin products remain unlicensed; there are 2 primary pathways to obtain authorization from Health Canada to access psilocybin legally: participation in clinical trials and the Special Access Program, which since regulatory amendments in January 2022 lets health care practitioners request restricted drugs such as psilocybin.",
    "supports", MS))
p["evidence"].append(anchor("matsukubo_2025", "Results > Health Warnings, 1st paragraph; Table 3, row 'Cautions about use in specific populations'",
    "Only 54.5% of the websites warned about psilocybin use in specific risk populations",
    "Only 54.5% of the 22 unique websites warned about use in specific risk populations (12 of 22, Table 3); 31.8% warned about use in children, 13.6% in pregnancy or breastfeeding, 31.8% with a history of psychosis, bipolar disorder or schizophrenia, and 50.0% with a history of other mental health conditions.",
    "supports", MS))
p["changelog"].append({"version": "0.1.2", "date": D, "change": "Fix pass after checker 1615 (AI reader 1605): unsupported '19 of 22 gave a warning' removed; cannabis rules stated as similarly prohibiting health claims; legal routes re-anchored (Introduction); denominators named in the plain paragraph."})
p["version"] = "0.1.2"

# ---------- kratom ----------
k = C["cl_kra_metabolic_syndrome"]
rep(k, "statement",
    "people who used kratom had metabolic syndrome less often than neighbours who did not,",
    "people who used kratom had smaller waists on average, fewer of them had low HDL ('good') cholesterol, and they had metabolic syndrome less often "
    "than neighbours who did not,")
rep(k, "statement", "More kratom leaves a day did not go with less metabolic syndrome", "More kratom leaves a day did not clearly go with less metabolic syndrome")
rep(k, "statement",
    "The authors' abstract calls this a potential protective effect and the Discussion attributes it to kratom's effects, with suggested mechanisms that "
    "were not tested, but",
    "The authors' abstract calls this a potential protective effect and the Discussion attributes it to kratom's effects on waist, triglycerides and HDL, "
    "but")
rep(k, "statement", "and that diet and other possible confounders were not adjusted for.",
    "and that diet and other possible confounders were not accounted for.")
rep(k, "statement",
    "Limits: one community, one point in time, traditional use of fresh leaves (chewing is the traditional method), registered people who used kratom;",
    "Limits: one community, one point in time, traditional use, registered people who used kratom;")
rep(k, "plain",
    "Is kratom bad for your waistline and cholesterol? In one community in southern Thailand where people use kratom leaves by tradition, it went the other way.",
    "Is kratom bad for your waistline and cholesterol? In one community in southern Thailand where people use kratom leaves by tradition, it went the "
    "other way: people who used kratom had smaller waists on average (83 against 86 cm), and fewer had low 'good' HDL cholesterol (18 against 33 in 100).")
rep(k, "plain", "Even after allowing for sex, age, smoking, drinking and exercise, their odds were about half.",
    "Even after allowing for sex, age, smoking, drinking and exercise, their odds were about half, though only just clearly so.")
rep(k, "plain", "diet was not measured, and more leaves a day did not mean less syndrome.",
    "diet was not accounted for, and more leaves a day did not clearly go with less syndrome.")
rep(k, "plain", "it covers fresh leaves in one place,", "it covers traditional leaf use in one place,")
k["grade"]["reasoning"] = k["grade"]["reasoning"].replace("with no dose-response;", "with no clear dose-response;")
k["grade"]["domains"]["dose_response"]["note"] = "No clear dose-response: more leaves a day did not clearly go with less metabolic syndrome (p = 0.363)."
k["grade"]["domains"]["risk_of_bias"]["note"] = k["grade"]["domains"]["risk_of_bias"]["note"].replace("diet and physical work not measured", "diet not accounted for")
assert "no clear dose-response" in k["grade"]["reasoning"] and "diet not accounted for" in k["grade"]["domains"]["risk_of_bias"]["note"]
k["changelog"].append({"version": "0.1.2", "date": D, "change": "Fix pass after checker 1615 (AI reader 1605): waist and HDL put first; untested mechanisms and the unanchored chewing of fresh leaves removed; diet 'not accounted for'; dose-response 'not clear'."})
k["version"] = "0.1.2"

json.dump(claims, open(CL, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------- lines and cards ----------
s = json.load(open(SI, encoding="utf-8"))
s["claims"]["cl_kra_metabolic_syndrome"]["short"] = ("Not in one Thai community: people who used kratom leaves had smaller waists on average, and fewer had low 'good' HDL "
                                                       "cholesterol (18 against 33 in 100).")
h = s["claims"]["cl_kra_metabolic_syndrome"]["how"]
assert h[2].startswith("After allowing for sex, age, smoking, drinking and exercise, their odds were still about half")
h[2] = ("After allowing for sex, age, smoking, drinking and exercise, their odds of metabolic syndrome (12 against 22 in 100 before that) were still "
        "about half, though only just clearly so; more leaves a day did not clearly go with less syndrome.")
tf = s["tf"]
for c in tf["cocaine"]:
    if c["answer"] is False:
        c["why"] = "In England and Wales cocaine's figure was higher: about 1 in 2,000 people who used it, against 1 in 10,000 for ecstasy."
tf["ghb-gbl"].append({"claim": "cl_mdma_party_risk",
    "statement": "In Dutch estimates, a severe health incident followed about 1 in 212 GHB doses, against about 1 in 3,400 ecstasy pills.",
    "answer": True,
    "why": "Severe meant the person was not responsive, by the monitor's grading. These are rough figures from partial Dutch records for 2017."})
tf["heroin"] = [
    {"claim": "cl_mdma_party_risk",
     "statement": "In England and Wales in 2017, fewer people used heroin or morphine than ecstasy, yet about 21 times as many deaths were linked to them.",
     "answer": True,
     "why": "About 335,000 people used heroin or morphine and 550,000 ecstasy; 1,164 deaths were recorded against 56. The numbers of people are survey estimates."},
    {"claim": "cl_mdma_party_risk",
     "statement": "In England and Wales, recorded deaths per person who used heroin or morphine were about 7 times those for cocaine.",
     "answer": True,
     "why": "About 1 in 290 against 1 in 2,000 in 2017. Both rest on survey estimates of how many people use each drug."}]
tf["kratom"].append({"claim": "cl_kra_metabolic_syndrome",
    "statement": "In one Thai community, fewer people who used kratom leaves had low 'good' HDL cholesterol than neighbours who did not.",
    "answer": True,
    "why": "About 18 in 100 against 33 in 100. The groups also differed in sex, smoking and drinking, so it is a link, not proof."})
json.dump(s, open(SI, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
