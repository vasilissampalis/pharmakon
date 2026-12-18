#!/usr/bin/env python3
"""Writer 1603, fix pass after checker 1613: carries the corrections through statements, plain paragraphs, fields and cards.
Applied to the JSON files directly (w1603_make.py is the first draft and is superseded; do not re-run it)."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[4]
CF = R / "data/claims/_incoming/v65_w1603.json"
SF = R / "data/verification/v65/h35/w1603_simple.json"
KF = R / "data/study-cards/_incoming/dmt-ayahuasca/sc_doss_2025.json"

def rep(s, pairs):
    for a, b in pairs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    return s

c = json.load(open(CF, encoding="utf-8"))
k, d = c
k["statement"] = rep(k["statement"], [
 ("but those studies were short and seldom looked carefully.", "but follow-up was short (a median of 4 weeks) and many studies did not look for bladder problems in a planned way."),
 ("Journal of Psychopharmacology; protocol preregistered; searches to April 2024)", "Journal of Psychopharmacology; searches to April 2024)"),
 ("in an open-label trial of 802 people on esketamine for up to a year, 17.0 in 100", "in a long-term open-label trial of 802 people on esketamine nasal spray, with no comparison group, 17.0 in 100"),
 ("in another long open-label trial of 1,148 people, 13.3 in 100 had urinary infections and 2.7 in 100 painful urination, with no comparison group in either.",
  "in another long-term open-label trial of 1,148 people, also with no comparison group, 13.3 in 100 had urinary infections and 2.7 in 100 painful urination."),
 ("11 studies did not ask about urinary symptoms systematically", "11 studies did not specify any planned check of urinary symptoms"),
])
k["plain"] = rep(k["plain"], [
 ("Urine tests and questionnaires showed no clear change.", "Where urine tests or questionnaires were used, they showed no significant change."),
 ("Most followed people for only about 4 weeks, too short for damage to show, and only five looked past 6 months. Many never asked about bladder problems directly, and ketamine can dull pain, which may hide early signs.",
  "Follow-up was short: about 4 weeks in the middle study, too short for damage to show, and only five studies looked past 6 months. Many did not check the bladder in a planned way, and ketamine may dull pain, which could hide early signs."),
 ("In two long studies of the nasal spray, 13 to 17 in 100 people had urine problems or infections, mostly mild and short-lived, and one person stopped because of leaking urine.",
  "Two long studies of the nasal spray had no comparison group: in one, 17 in 100 people had kidney or urine side effects, mostly mild or moderate, and one person stopped because of leaking urine; in the other, 13 in 100 had urinary infections."),
 ("Only 15 in 100 of the studies were well designed.", "Only 15 in 100 of the studies were rated as unlikely to be biased."),
])
k["exposure"] = "Ketamine (racemic or esketamine) as a treatment under clinical or trial care, given once or repeatedly; median follow-up of urinary symptoms 4 weeks"

d["statement"] = rep(d["statement"], [
 ("and they were not more easily misled into false memories (Doss et al., 2025, Journal of Psychopharmacology; Maastricht University; preregistered hypotheses; funded by the Dutch Research Council; the first author advises a company that had no role).",
  "and wrong 'memories' of things never shown were not significantly more common (Doss et al., 2025, Journal of Psychopharmacology; preregistered hypotheses; funded by the Dutch Research Council; one author advises a company that had no role in the study)."),
 ("read accounts that slipped in objects that were not there,", "read accounts said to come from earlier participants that named objects that were not there,"),
 ("found psilocybin and MDMA taken before learning impaired this kind of memory.", "found psilocybin and MDMA taken before learning impair memory."),
])
d["plain"] = rep(d["plain"], [
 ("In one small study by Dutch researchers, the opposite happened.", "In one small study, the opposite happened."),
 ("read stories that slipped in objects that were not there,", "read accounts, said to come from earlier participants, that named objects that were not there,"),
 ("and they were not more easily fooled by the made-up objects.", "and objects only mentioned in the accounts were not 'remembered' significantly more often."),
])
d["population"] = rep(d["population"], [("; studied by Maastricht University researchers", "; ethics approval from Maastricht University's committee")])
for x in c:
    x["changelog"].append({"version": "0.1.0", "date": "2026-12-18", "change": "Fix pass after checker 1613: corrections carried through statement, plain paragraph and fields; unanchored details removed."})
json.dump(c, open(CF, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

s = json.load(open(SF, encoding="utf-8"))
t = s["tf"]["dmt-ayahuasca"][1]
t["why"] = rep(t["why"], [("were no more common on ayahuasca than sober.", "were not significantly more common on ayahuasca than sober.")])
json.dump(s, open(SF, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

kc = json.load(open(KF, encoding="utf-8"))
kc["funding"]["declared_conflicts"] = "One author (M.K.D.) advises VCENNA (no role); others none."
json.dump(kc, open(KF, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("fixed")
