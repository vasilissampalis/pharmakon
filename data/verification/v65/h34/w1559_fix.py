#!/usr/bin/env python3
"""Writer 1559, batch h34: fix pass after checker 1569 (run with python3 -I from the repo root). Checked anchors are not touched."""
import json, pathlib

D = "2026-12-18"
CL = pathlib.Path("data/claims/_incoming/v65_w1559.json")
SI = pathlib.Path("data/verification/v65/h34/w1559_simple.json")
CK = pathlib.Path("data/study-cards/_incoming/ketamine/sc_lecornec_2024.json")


def sub(s, old, new):
    assert old in s, old[:60]
    return s.replace(old, new)


claims = json.load(open(CL, encoding="utf-8"))
lee, ket = claims

# Anchor 3 (corrected): a fixed premium AND being listed as a dependant together count as no job salary.
lee["statement"] = sub(lee["statement"],
    "A job was judged from national health insurance records (a premium paid on a salary), so work without a declared salary is not counted.",
    "A job was judged from national health insurance premiums, used as a stand-in for employment: people paying a fixed premium (people on "
    "social welfare, including low-income people and veterans) who were also listed as a dependant counted as having no job salary, so "
    "work without a declared salary is not counted.")
lee["changelog"].append({"version": "0.1.1", "date": D,
    "change": "Fix pass after checker 1569 (AI reader 1559): how a job salary was judged follows the corrected anchor (a fixed premium "
              "together with being listed as a dependant counts as no job salary); one myth-or-fact card replaced."})
lee["version"] = "0.1.1"

# Anchor 16 (corrected): the paper calls ketamine's fall in pain faster and prints both an interval and a P value that do not match.
ket["statement"] = sub(ket["statement"],
    "the trial was built to show ketamine is not worse, and it was not shown better on any secondary measure (its faster fall in pain was not "
    "significant, P = .14);",
    "the trial was built to show ketamine is not worse, and the authors say it did not show ketamine better on secondary clinical end points; "
    "the paper reports a faster fall in pain with ketamine (difference 0.02 points a minute, 95% CI 0.01 to 0.04) but prints P = .14, which "
    "does not match that interval;")
ket["grade"]["reasoning"] = sub(ket["grade"]["reasoning"],
    "and brought more short-lived side effects. Not shown better;",
    "and brought more side effects, none needing treatment. Not shown better (the authors' own limitation);")
ket["changelog"].append({"version": "0.1.1", "date": D,
    "change": "Fix pass after checker 1569 (AI reader 1559): the faster fall in pain is given as the paper prints it (interval and a P value "
              "that do not match), with no significance call of our own; 'short-lived' cut from the grade reasoning; two myth-or-fact cards "
              "replaced."})
ket["version"] = "0.1.1"
CL.write_text(json.dumps(claims, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

card = json.load(open(CK, encoding="utf-8"))
for k in card["key_findings"]:
    if k["finding"].startswith("Rescue analgesia"):
        k["finding"] = ("Rescue analgesia 4.2% vs 3.5%; faster pain fall with ketamine reported (difference 0.02, 95% CI 0.01 to 0.04) with a "
                        "printed P = .14 that does not match the interval.")
card.setdefault("reporting_issues", []).append({"issue": "Faster pain fall: the 95% CI (0.01 to 0.04) excludes zero but P = .14 is printed.",
                                                 "page": "PMC HTML", "locator": "Results > Secondary Outcomes, 1st paragraph"})
CK.write_text(json.dumps(card, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# Cards: replace the three removed ones with new facts the statements carry.
si = json.load(open(SI, encoding="utf-8"))
si["tf"]["general"].append({
    "claim": "cl_her_prison_jobs_taiwan",
    "statement": "In a Taiwan study, even a short observation stay for heroin use went with more joblessness than methadone treatment at home.",
    "answer": True,
    "why": "About 18 in 100 against 16 in 100 had no salaried job two years later; adjusted odds 1.31 times as high. A records study shows a link, not proof."})
si["tf"]["prescription-opioids"] = [
    {"claim": "cl_ket_ambulance_injury_pain",
     "statement": "In a French ambulance trial, few people needed extra pain relief, whether they were given morphine or ketamine.",
     "answer": True,
     "why": "4 of 113 people given morphine and 5 of 120 given ketamine needed it. It was one trial, in ambulances with a doctor."},
    {"claim": "cl_ket_ambulance_injury_pain",
     "statement": "In a French ambulance trial, morphine brought more unpleasant feelings, agitation or hallucinations than ketamine.",
     "answer": False,
     "why": "It was the other way: 24 of 120 people given ketamine had them, against 1 of 113 given morphine. None needed treatment."},
]
SI.write_text(json.dumps(si, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("fixed")
