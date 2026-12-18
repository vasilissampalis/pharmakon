#!/usr/bin/env python3
"""Writer 1607, fix pass after checker 1617 and the editor's points (batch h35). Run from the repository root."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
D = "2026-12-18"


def load(p): return json.loads((ROOT / p).read_text(encoding="utf-8"))
def save(p, o): (ROOT / p).write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def rep(c, field, old, new):
    assert c[field].count(old) == 1, (c["id"], field, old)
    c[field] = c[field].replace(old, new)


def bump(c, change):
    a, b, p = (int(x) for x in c["version"].split("."))
    c["version"] = f"{a}.{b}.{p + 1}"
    c["changelog"].append({"version": c["version"], "date": D, "change": change})


# ---- the two new answers (staged)
P = "data/claims/_incoming/v65_w1607.json"
cs = load(P)
alc = next(c for c in cs if c["id"] == "cl_alc_witness_misinformation")
rep(alc, "plain", "The sober people were also more ready to swear to a false detail in court.",
    "The sober people were also more ready to say they would testify in court to a false detail.")
rep(alc, "plain", "went with worse or no better memory", "went with worse or no different memory")
rep(alc, "plain", "The authors think alcohol", "The authors suggest that alcohol")
bump(alc, "Fix pass after checker 1617 (writer 1607): plain says 'say they would testify', not 'swear', and 'worse or no different' memory, as the statement does; the authors 'suggest'.")

meth = next(c for c in cs if c["id"] == "cl_meth_street_purity")
rep(meth, "statement", "funders having no role; no competing interests declared)", "funders having no role)")
rep(meth, "statement", "In the samples expected to be methamphetamine whose purity was measured,",
    "Purity was measured in only a subset (208 of the samples containing methamphetamine); in those expected to be methamphetamine,")
rep(meth, "statement", "Where measured, it was often far more than a trace: on average 17.5% of the weight of 30 samples expected to be only fentanyl and 15.2% of 9 expected to be only heroin, very unevenly,",
    "Where measured, in small numbers of samples, it averaged 17.5% of the weight of 30 samples expected to be only fentanyl and 15.2% of 9 expected to be only heroin, very unevenly,")
rep(meth, "statement", "and the text gives the spread for heroin and fentanyl the other way round from Table 3 (the table's figures are used here).",
    "the text gives the spread for heroin and fentanyl the other way round from Table 3 (the table's figures are used here); and its counts of samples with methamphetamine, 432 expected alone, 4 in expected mixtures and 220 unexpected, add to 656, not the 652 it gives (editors' calculation).")
rep(meth, "plain", "Purity was uneven: on average about 78% of the weight was meth, from almost none to nearly pure.",
    "Purity, measured in only some of the samples, was uneven: on average about 78% of the weight was meth, from almost none to nearly pure.")
rep(meth, "plain", "often as a big share of the weight; one 'heroin' was 81% meth.",
    "and in the few measured samples bought as fentanyl or heroin it averaged about 15 to 18% of the weight, very unevenly; one 'heroin' was 81% meth.")
rep(meth, "magnitude", "Mean methamphetamine share by weight when unexpected:", "Mean methamphetamine share by weight when unexpected (small numbers):")
rep(meth, "magnitude", "highlights 72%).", "highlights 72%; purity measured in a subset of 208 positive samples). Paper's counts 432 + 4 + 220 = 656 against 652 positive (editors' calculation).")
bump(meth, "Fix pass after checker 1617 (writer 1607): purity said to be measured in a subset; the means from 30 and 9 samples called small and uneven ('often far more than a trace' dropped); the paper's counts adding to 656, not 652, named; 'no competing interests' dropped; the 78.2% rests on the results and Table 3.")
save(P, cs)

# ---- the patched nitrous oxide answer (in its claims file)
N = "data/claims/nitrous-oxide.json"
ns = load(N)
n = next(c for c in ns if c["id"] == "cl_n2o_nerve_damage")
rep(n, "statement", "with severe spinal-cord or nerve disease from nitrous oxide and no other explanation:",
    "with severe spinal-cord or nerve disease related to nitrous oxide and no other explanation:")
rep(n, "statement", "the yearly rate of spinal-cord disease from nitrous oxide was 6.15",
    "the yearly rate of severe nitrous oxide-related spinal-cord disease was 6.15")
rep(n, "statement", "and of nerve disease from nitrous oxide 7.48", "and of severe nitrous oxide-related nerve disease 7.48")
rep(n, "statement", "across the whole Greater Paris area the rates were similar (spinal cord: 0.75 against 0.66) or lower (nerves: 0.84 against 3.77), each under 1 per 100,000 a year.",
    "across the whole Greater Paris area the nitrous oxide-related rates were each under 1 per 100,000 a year, similar to that of spinal-cord inflammation from other causes (0.75 against 0.66) and lower than that of Guillain–Barré syndrome (0.84 against 3.77).")
n["plain"] = (
    "Is nerve damage from laughing gas a rare freak event? Not any more for some young adults. Hospitals across the "
    "Greater Paris area counted every adult they treated for severe spinal-cord or nerve disease linked to nitrous oxide "
    "from 2018 to 2021: 181 people, most aged 20 to 25. Cases rose sharply from 2020 and peaked in 2021. Among "
    "20-to-25-year-olds, severe gas-linked spinal-cord disease was far more common than spinal-cord inflammation from "
    "other causes, and severe gas-linked nerve disease about three times as common as Guillain–Barré syndrome, a similar "
    "nerve disease. Across all adults the gas-linked cases were still rare, under 1 in 100,000 a year of each kind, and "
    "gas-linked nerve disease was rarer than Guillain–Barré syndrome. Rates were two to three times higher in the most "
    "socially disadvantaged areas. The harm was serious: a third of those with data were badly disabled, and of the 64 "
    "with news after a month only 5 had fully recovered. These are hospital counts from one region, compared with "
    "diseases counted another way and in other years, and some of the paper's figures do not fit together. Earlier "
    "evidence points the same way: a review of doctors' reports on 100 people found numbness or tingling in 80 and low "
    "vitamin B12 in 58 of 82 tested, and a second review found that most of 59 people followed after treatment, mostly "
    "with B12, got better, with no untreated group to compare. In online surveys people chose to join, 3 to 4 in 100 who "
    "had used the gas that year reported lasting numbness, more often the more they said they used in a session; no "
    "doctor checked, and no survey compared people who did not use it.")
bump(n, "Fix pass after checker 1617 (writer 1607): the whole-area rates no longer read as all under 1 per 100,000 (Guillain–Barré 3.77); 'from nitrous oxide' and 'from the gas' replaced by 'related to' or 'linked to', with 'severe' kept; 'poorest' replaced by the paper's 'most socially disadvantaged'.")
save(N, ns)

# ---- the koncsol card: the abstract's 78.2% is not anchored
C = "data/study-cards/_incoming/methamphetamine/sc_koncsol_2026.json"
card = load(C)
for r in card["reporting_issues"]:
    r["issue"] = r["issue"].replace("abstract, results and Table 3 give 78.2%", "the results and Table 3 give 78.2%")
card["reporting_issues"].append({"issue": "Samples with methamphetamine: 432 expected alone, 4 in expected mixtures and 220 unexpected sum to 656, not the 652 given.", "page": "PMC HTML"})
save(C, card)

# ---- replacement cards for the two removed as weak (4: methamphetamine, 10: mdma)
S = "data/verification/v65/h35/w1607_simple.json"
s = load(S)
s["tf"]["methamphetamine"].append({
    "claim": "cl_meth_street_purity",
    "statement": "In Los Angeles drug checking, most samples bought as amphetamine turned out to contain meth.",
    "answer": True,
    "why": "19 of 27 samples, 2023 to 2025, a small number. Meth also turned up in pills, mostly as a stand-in in counterfeit Adderall."})
s["tf"]["mdma"].append({
    "claim": "cl_meth_street_purity",
    "statement": "In Los Angeles drug checking, meth turned up more often in samples bought as MDMA or MDA than in samples bought as fentanyl.",
    "answer": True,
    "why": "In 19 of 136 MDMA or MDA samples (14.0%) against 62 of 733 fentanyl samples (8.5%), 2023 to 2025. The samples came from people who chose to bring them."})
save(S, s)
print("fixed")
