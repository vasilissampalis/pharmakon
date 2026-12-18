#!/usr/bin/env python3
"""Writer 1351 fix pass after checker 1361 (batch h30): edits the staged claims and lines in place."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
CF = ROOT / "data/claims/_incoming/v65_w1351.json"
SF = ROOT / "data/verification/v65/h30/w1351_simple.json"
D = "2026-12-18"
claims = json.load(open(CF, encoding="utf-8"))
C = {c["id"]: c for c in claims}

def rep(c, field, old, new):
    s = c[field]
    assert old in s, (c["id"], field, old)
    c[field] = s.replace(old, new)

# 1. Edibles
c = C["cl_psi_shop_edibles"]
rep(c, "statement", "and that the other adulterants also pose risks, especially when eaten without knowing",
    "and that the other adulterants also pose potential risks, especially when eaten without knowing")
rep(c, "statement", "12 products from one city, bought once, chosen in a way the paper does not describe",
    "12 products from one city, chosen and bought in a way the paper does not describe (no dates given)")
rep(c, "plain", "or psilocin (the compound the body makes from psilocybin) without the mushroom's other compounds, which suggests it was made in a lab.",
    "or psilocin (the compound the body makes from psilocybin) without psilocybin or two related mushroom compounds, which the authors say suggests lab-made psilocin was added.")
rep(c, "plain", "Two held man-made psychedelic compounds that do not come from mushrooms at all, whose effects and poisoning risks are unknown, the authors write,",
    "Two held man-made psychedelic compounds that do not occur naturally in magic mushrooms, and how toxic they are and how they act in the body are unknown, the authors write,")
rep(c, "plain", "This was a small test of 12 products from one city, bought once:", "This was a small test of 12 products from one city:")
c["version"] = "0.1.2"
c["changelog"].append({"version": "0.1.2", "date": D, "change": "AI reader 1351 (v65 writer) fix pass after checker 1361: 'bought once' removed (not in the paper); psilocin products said to lack psilocybin and two precursor compounds (not all the mushroom's compounds), with the lab-made reading given as the authors'; synthetic tryptamines' toxicology and pharmacology unknown, in the authors' terms; 'potential' risks kept."})

# 2. Antidepressant warnings
c = C["cl_gen_antidepressant_warnings_youth"]
rep(c, "statement", "Among adolescents the rise was clear in males",
    "Poisonings by any drug, psychotropic or not, rose 13.9% (10.0% to 17.8%) in adolescents but showed no change in young adults. Among adolescents the rise in psychotropic poisonings was clear in males")
rep(c, "statement", "The authors suggest the rise in poisonings might be one consequence of less treatment of depression, noting",
    "The study does not show that the fall in antidepressant use caused the rise in poisonings: the authors suggest only that the rise might be one consequence of less treatment of depression, noting")
rep(c, "magnitude", "Suicide deaths: no change in any age group.",
    "Poisonings by any drug (sensitivity analysis): +13.9% (10.0% to 17.8%) adolescents; no change in young adults or adults. Suicide deaths: no change in any age group.")
rep(c, "plain", "At the same time, poisonings with medicines that needed hospital or emergency care,",
    "At the same time, poisonings with mind-altering (psychotropic) medicines that needed hospital or emergency care,")
rep(c, "plain", "The study follows whole populations over time, so it shows a link, not proof that the warnings caused the rise, and other things changing at the time may have played a part.",
    "Among 18- to 29-year-olds, poisonings with any drug at all did not change. The study follows whole populations over time, so it shows a link, not proof that the warnings or the fall in antidepressant use caused the rise, and other things changing at the time may have played a part.")
rep(c, "plain", " Nothing here is advice to start or stop a medicine: that is a decision to make with a doctor.", "")
c["version"] = "0.1.2"
c["changelog"].append({"version": "0.1.2", "date": D, "change": "AI reader 1351 (v65 writer) fix pass after checker 1361: poisonings named as psychotropic (mind-altering) medicines throughout; the any-drug sensitivity result added (rise in adolescents, no change in young adults; existing checked anchors 3 and 4); no wording that the fall in antidepressant use caused the rise; the doctor sentence left in the statement's limits only."})

# 3. Appointment timing
c = C["cl_opi_appointment_time"]
rep(c, "statement", "and read it as consistent with tiredness or rushed decisions when running late, while stating",
    "and suggest that it is consistent with possible mechanisms, including physical or cognitive fatigue in making effortful decisions such as declining opioid therapy, or rushed decision-making when appointments run late, while stating")
rep(c, "plain", "The authors say this fits with tiredness or time pressure but could not prove why.",
    "The authors suggest that tiredness in making hard decisions, such as saying no to opioids, or rushing when appointments run late may explain the opioid pattern, but they could not confirm why.")
c["version"] = "0.1.2"
c["changelog"].append({"version": "0.1.2", "date": D, "change": "AI reader 1351 (v65 writer) fix pass after checker 1361: the authors' suggested mechanisms given as they word them (fatigue in effortful decisions such as declining opioids, or rushed decisions when running late), tied to the opioid pattern."})
json.dump(claims, open(CF, "w", encoding="utf-8"), indent=1, ensure_ascii=False)

# Lines and cards
s = json.load(open(SF, encoding="utf-8"))
L = s["claims"]["cl_opi_appointment_time"]
L["how"][2] = ("Anti-inflammatory painkillers and physiotherapy referrals did not rise over the day. The authors suggest tiredness in hard "
               "decisions, like saying no to opioids, or rushing when running late may explain the opioid pattern, but cannot confirm why.")
W = s["claims"]["cl_gen_antidepressant_warnings_youth"]
W["how"][2] = ("Adults aged 30 to 64, who were not the warnings' target, used fewer antidepressants too, but their poisonings with "
               "mind-altering medicines did not clearly rise.")
for card in s["tf"]["general"]:
    card["why"] = card["why"].replace("as antidepressant use fell. The study shows a link, not proof of cause.",
                                      "while antidepressant use fell. The study shows a link, not proof of cause.")
    card["why"] = card["why"].replace("Their poisonings with medicines did not clearly rise.",
                                      "Their poisonings with mind-altering medicines did not clearly rise.")
json.dump(s, open(SF, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("done")
