#!/usr/bin/env python3
"""Writer 1553, batch h34: fix pass after checker 1563. Edits the checked file in place (never rerun w1553_make.py now).
Run once: python3 -I data/verification/v65/h34/w1553_fix.py (from the repository root)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
CF = ROOT / "data/claims/_incoming/v65_w1553.json"
SF = ROOT / "data/verification/v65/h34/w1553_simple.json"
D = "2026-12-18"
claims = json.loads(CF.read_text(encoding="utf-8"))
simple = json.loads(SF.read_text(encoding="utf-8"))
C = {c["id"]: c for c in claims}


def rep(c, field, old, new):
    s = c[field]
    assert s.count(old) == 1, (c["id"], field, old[:70])
    c[field] = s.replace(old, new)


def log(c, version, change):
    c["version"] = version
    c["changelog"].append({"version": version, "date": D, "change": change})


# ---------------------------------------------------------------- ayahuasca church
a = C["cl_aya_church_alcohol_tobacco"]
rep(a, "statement", "the church's leadership and Scientific Committee authorized the study and helped recruit;",
    "the church's Scientific Commission authorized the study and gave it logistic support;")
rep(a, "statement", "The authors read the results as strong support for ayahuasca's therapeutic effects and the rituals as 'likely the causal "
    "factors', which a cross-sectional survey cannot show, as they also say.",
    "The authors write that attendance at the rituals and drinking ayahuasca were likely the causal factors, which a "
    "cross-sectional survey cannot show, as they also say.")
log(a, "0.1.2", "Fix pass after checker 1563 (AI reader 1553): the church's part in the study is now its Scientific Commission's "
    "authorization and logistic support (anchor 1), recruitment help dropped; the authors' causal reading worded as the corrected anchor "
    "10, 'strong support ... therapeutic effects' and the quotation dropped; one card replaced.")

# ---------------------------------------------------------------- wine glasses
w = C["cl_alc_wine_glass_size"]
rep(w, "statement", "BMC Public Health; "
    "registered ISRCTN12018175; funded by the Department of Health Policy Research Programme; no competing interests declared), the",
    "BMC Public Health; funded by the Department of Health Policy Research Programme), the")
rep(w, "statement", "show the average capacity of the bowl rising", "show the average capacity rising")
rep(w, "outcome", "bowl capacity of wine glasses", "capacity of wine glasses")
rep(w, "plain", "In the weeks "
    "with bigger glasses", "In the fortnights with bigger glasses")
w["evidence"].append({
    "reference": "pechey_2016", "study_card": "sc_pechey_2016", "page": "PMC HTML",
    "locator": "Methods > Design, 1st to 9th paragraphs",
    "locate": "The study design involved repeated baseline and intervention phases, with each of eight",
    "extracted": "Repeated baseline and intervention phases, eight consecutive periods of two weeks each, in this order: A standard "
                 "300 ml glass; B larger 370 ml glass; A standard; C smaller 250 ml glass; B larger; A standard; C smaller; A standard. "
                 "Each of the larger and smaller glasses was used in two periods, the standard glass in four.",
    "role": "supports", "anchor_status": "ai-located", "located_by": "AI reader 1553 (v65 writer), from the PMC full text (fix pass)",
    "located_on": D, "source_read": "PMC full text PMC4896022 (open access; all sections and Tables 1 and 2; Figure 2 not read for values), read in full"})
log(w, "0.2.1", "Fix pass after checker 1563 (AI reader 1553): the fixed order of the glass periods re-anchored at Methods > Design "
    "(new anchor, ai-located); the trial registration and 'no competing interests' dropped (not carried); 'bowl' capacity is now "
    "capacity; the plain says fortnights, not weeks.")

# ---------------------------------------------------------------- ambulances
r = C["cl_opi_ambulance_race_pain"]
rep(r, "statement", "In US ambulance records, Black patients in severe pain from an injury were much less often given an opioid or "
    "ketamine than white patients, although their pain was recorded almost as often;",
    "In US ambulance records, Black patients in severe pain from an injury had much lower odds than white patients of being given "
    "an opioid or ketamine (about half the odds, which is not half the chance), although their pain was recorded almost as often;")
rep(r, "statement", "American Indian or Alaska Native patients also had", "American Indian and Alaska Native patients also had")
rep(r, "statement", "agencies that never "
    "recorded a pain score or never gave an opioid or ketamine were left out; limiting the study to injuries may make the gaps look "
    "smaller than elsewhere, the authors suggest.",
    "agencies that never recorded a pain score or never gave an opioid or ketamine were left out.")
rep(r, "magnitude", "American Indian or "
    "Alaska Native 0.53", "American Indian and Alaska Native 0.53")
rep(r, "magnitude", "American Indian or Alaska Native 0.74", "American Indian and Alaska Native 0.74")
rep(r, "exposure", "American Indian or Alaska Native", "American Indian and Alaska Native")
rep(r, "plain", "Native American and Alaska Native patients also got",
    "Half the odds is not half the chance: with treatment this common, the gap in chances is smaller. American Indian and Alaska "
    "Native patients also got")
rep(r, "plain", "Overall, nearly 2 in 3 people in severe pain got neither medicine.",
    "Of people who rated their pain 7 to 10, about 6 in 10 got neither medicine.")
log(r, "0.1.2", "Fix pass after checker 1563 (AI reader 1553): the lead says much lower odds of being given, with half the odds not "
    "half the chance; American Indian and Alaska Native as in the paper; the limit that studying injuries may make gaps look smaller "
    "dropped (not carried); the plain's 'nearly 2 in 3' is about 6 in 10 of people with pain 7 to 10; one card replaced.")

CF.write_text(json.dumps(claims, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- lines and cards
L = simple["claims"]["cl_opi_ambulance_race_pain"]
assert "Native American" not in json.dumps(L)
tf = simple["tf"]
assert len(tf["nicotine"]) == 1 and len(tf["ketamine"]) == 1
tf["nicotine"].append({
    "claim": "cl_aya_church_alcohol_tobacco",
    "statement": "In a Brazilian ayahuasca church, tobacco problems were rarer still among people who had been members for more than 3 years.",
    "answer": True,
    "why": "Under 2 in 100 of them in every age group, against 9 to 12 in 100 in a national survey. It shows a link, not a cause."})
tf["ketamine"].append({
    "claim": "cl_opi_ambulance_race_pain",
    "statement": "In US ambulance records, Black patients were the only group with lower odds than white patients of getting an opioid or ketamine for severe pain.",
    "answer": False,
    "why": "Every other group had lower adjusted odds too, American Indian and Alaska Native patients about half. For people of more than one race the evidence was marginal."})
SF.write_text(json.dumps(simple, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("ok")
