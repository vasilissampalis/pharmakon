#!/usr/bin/env python3
"""Writer 1608 (v65 h35) fix pass after checker 1618 and the editor's points. Run once from the repository root."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[4]
DAY = "2026-12-18"
LOC = "AI reader 1608 (v65 writer), from the PMC full text"
SRC_J = "PMC full text PMC12976795 (all sections and tables; supplements not read)"


def rep(obj, field, old, new):
    assert obj[field].count(old) == 1, (field, old[:60])
    obj[field] = obj[field].replace(old, new)


def log(c, change):
    ma, mi, pa = (int(x) for x in c["version"].split("."))
    c["version"] = f"{ma}.{mi}.{pa + 1}"
    c["changelog"].append({"version": c["version"], "date": DAY, "change": change})


# ---------------------------------------------------------------- cl_psi_smoking, in data/claims/psilocybin.json
pf = ROOT / "data/claims/psilocybin.json"
cs = json.load(open(pf, encoding="utf-8"))
c = next(x for x in cs if x["id"] == "cl_psi_smoking")
rep(c, "statement", "(Johnson, Naudé, Hendricks & Garcia-Romeu, 2026; JAMA Network Open; registered NCT01943994; data January 2015 to May 2023)",
    "(Johnson, Naudé, Hendricks & Garcia-Romeu, 2026; JAMA Network Open; data January 2015 to May 2023)")
rep(c, "statement", "(recruited through advertisements for a novel research approach to quitting, unpaid; mean age 47.6;",
    "(recruited through advertisements seeking smokers interested in a novel research approach to quitting, and unpaid; mean age 47.6;")
rep(c, "statement", "to one psilocybin session on the quit date in week 5 (trial conditions: 30 mg/70 kg once, in a session typically lasting 8 to 9 hours)",
    "to one psilocybin session on the quit date in week 5 (a session typically lasting 8 to 9 hours)")
rep(c, "statement", "Psilocybin participants spent a median of 29.6 hours in treatment visits against 16.8 hours, and the authors say this greater contact time could have added to the effect.",
    "Psilocybin participants spent a median of 29.6 hours in treatment visits against 16.8 hours, and the authors say this greater contact time with facilitators and investigators potentially added to the effect.")
rep(c, "magnitude", "mean observed cigarettes a day from the quit date to 6 months 1.79 vs 3.73 (exploratory)",
    "mean observed cigarettes a day from the quit date to 6 months 1.79 vs 3.73 (exploratory, among the 68 with smoking diaries through 6 months)")
rep(c, "exposure", "one psilocybin session on the quit date in week 5 (trial conditions: 30 mg/70 kg), given in a clinic,",
    "one psilocybin session on the quit date in week 5, given in a clinic,")
rep(c, "population", "recruited through advertisements for a novel research approach to quitting at Johns Hopkins, unpaid",
    "recruited through advertisements seeking smokers interested in a novel research approach to quitting, at Johns Hopkins, unpaid")
rep(c, "plain", "During the session, psilocybin often pushed blood pressure up, and headaches were more common; one person needed medicine from a doctor for high blood pressure, and no serious side effects were linked to either treatment.",
    "On the day of the session, blood pressure went high in 24 of 40 people given psilocybin (it was not checked in the patch group that day), and one of them was given medicine by a doctor for it; headaches were more common with psilocybin, and no serious side effects were linked to either treatment.")
d = c["grade"]["domains"]
rep(d["risk_of_bias"], "note", "and the trial was registered with a prespecified primary outcome, which protects the main result.",
    "and the primary outcome was set in advance, which protects the main result.")
d["publication_bias"]["note"] = "Not assessable for one trial."
new_j = [
    {"reference": "johnson_2026", "study_card": "sc_johnson_2026", "page": "PMC HTML", "locator": "Methods > Participants, 1st paragraph",
     "locate": "Participants received no monetary compensation for procedures reported in this article",
     "extracted": "Participants were recruited with advertisements seeking cigarette smokers interested in a novel research approach to quitting smoking, posted at local businesses, on the internet (Facebook and a study website), in newspapers and on radio, and by word of mouth; they were screened by online questionnaire and telephone, and received no monetary compensation.",
     "role": "qualifies", "anchor_status": "ai-located", "located_by": LOC, "located_on": DAY, "source_read": SRC_J},
    {"reference": "johnson_2026", "study_card": "sc_johnson_2026", "page": "PMC HTML", "locator": "Discussion > Limitations, 4th paragraph",
     "locate": "the psilocybin group received greater contact time, including time with facilitators and study investigators",
     "extracted": "Regarding treatment intensity, the authors say the psilocybin group received greater contact time, including time with facilitators and study investigators, potentially contributing to increased efficacy, and that future studies should equalize contact time between groups.",
     "role": "qualifies", "anchor_status": "ai-located", "located_by": LOC, "located_on": DAY, "source_read": SRC_J},
]
c["evidence"] += new_j
if c["verification"]["status"] in ("ai-anchored", "anchor-verified"):
    c["verification"]["status"] = "metadata-verified"
log(c, "v65 h35 fix pass (writer 1608), after checker 1618: the trial's registration number and the psilocybin amount taken out of the statement and exposure (their anchors were trimmed); recruitment and no payment, and the authors' remark on contact time, re-anchored at the source (2 new anchors); the cigarettes-a-day means given with their 68; plain says blood pressure was not checked in the patch group. Verification status back to metadata-verified until the new anchors are checked.")
pf.write_text(json.dumps(cs, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- new claims, staged
nf = ROOT / "data/claims/_incoming/v65_w1608.json"
ns = json.load(open(nf, encoding="utf-8"))
g = next(x for x in ns if x["id"] == "cl_mdma_ultimatum_punish")
rep(g, "plain", "Twenty men on MDMA turned down unfair offers less often than on a dummy pill, and offered others more of the money themselves.",
    "Twenty men on MDMA turned down unfair offers made to them less often than on a dummy pill, but not clearly when judging offers made to someone else or by a computer, and they offered others more of the money themselves.")
rep(g, "plain", "Nineteen men on psilocybin also turned down unfair offers less often than on a drug-free day, but they did so with offers from a computer too.",
    "Nineteen men on psilocybin also turned down unfair offers from another person less often than on a drug-free day, and offers they were told came from a computer too.")
log(g, "Fix pass (writer 1608): plain names which offers changed on MDMA and the comparison for psilocybin; anchor 8 as corrected by checker 1618 (the gender remark is not used in the text).")
nf.write_text(json.dumps(ns, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- lines and cards
sf = ROOT / "data/verification/v65/h35/w1608_simple.json"
s = json.load(open(sf, encoding="utf-8"))
tf = s["tf"]
for x in tf["psilocybin"]:
    if x["statement"].startswith("A lab study of men on psilocybin showed"):
        x["statement"] = "The psilocybin study measured how forgiving people were in daily life."
        x["why"] = "It measured choices in a lab money game, not forgiveness in daily life. All 19 were men who had used psychedelics before."
    if x["statement"].startswith("A small trial proved"):
        x["statement"] = "The trial of psilocybin against nicotine patches has reported results years after people quit."
        x["why"] = "Its results so far end at 6 months; 12-month results are to be published separately. An earlier study of 15 people had no comparison group."
tf["nicotine"].insert(0, {"claim": "cl_psi_smoking",
    "statement": "In the trial against psilocybin, only people using nicotine patches reported rashes and vivid dreams.", "answer": True,
    "why": "7 of 40 on patches had a rash and 6 had vivid dreams, against none on psilocybin. Headaches were more common with psilocybin."})
tf["ketamine"].insert(0, {"claim": "cl_psi_control_groups",
    "statement": "In depression trials, people given esketamine improved by about as much as people given psilocybin.", "answer": True,
    "why": "In one review, the standard measure of change was 1.43 for esketamine and 1.21 for psilocybin, a gap that could be chance. Psilocybin's bigger lead came from its comparison groups improving less."})
for p, l in tf.items():
    for x in l:
        assert not re.search(r"\b(proven|proved|research has shown|research shows)\b", (x["statement"] + x["why"]).lower()), x
sf.write_text(json.dumps(s, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("fixed")
