#!/usr/bin/env python3
"""h37 editor's full read, group B (18 December 2026): apply the fixes in data/verification/v65/h37/editor-full-B.md
to cl_gen_good_samaritan_arrest (w1703), cl_ket_tusi_pink_cocaine and cl_opi_tapering_long_term_risk (w1704), to the
part writer 1703's patch added this batch to cl_opi_naloxone_risk_compensation (Elliott et al., 2026; data/claims/heroin.json,
nothing else in that file is touched), and to their lines and myth-or-fact cards. Every replacement must match exactly
once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h37"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read B)"


def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)


def anchor(ref, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": src}


def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"


SRC_HAM = ("PMC full text PMC9529169 (accepted manuscript, open-access HTML as saved for round h37: all sections and notes; "
           "its tables and figures are not in the text read)")
SRC_FEN = "PMC full text PMC9194670 (all sections, Tables 1 to 3; figures are not in the text)"

C = {
 "cl_gen_good_samaritan_arrest": (INC / "v65_w1703.json", {
   "statement": [
    ("came near the start of the fentanyl epidemic, before its sharpest rise.",
     "came near the start of the fentanyl epidemic, before its sharpest rise, and say this finding should be interpreted cautiously."),
    ("Some feared a homicide charge if they had supplied the fentanyl (the authors note Wisconsin's Len Bias law, a mandatory minimum of 20 years in prison for supplying drugs that lead to a death or injury).",
     "Some feared a homicide charge if they had supplied the fentanyl; one participant described people jailed for years after someone died in their house, which the authors think may refer to Wisconsin's Len Bias law, a mandatory minimum of 20 years in prison for supplying drugs that lead to a death or injury."),
    ("overdosed lost privileges, and incarcerated people",
     "overdosed lost privileges because he had also used the drugs, and incarcerated people")]},
   [anchor("hamilton_2021", "Discussion, 1st paragraph",
           "this GSL-only finding should be interpreted cautiously",
           "The authors write that although Good Samaritan laws of either kind appeared to have an impact separate from naloxone access laws, very few states had a Good Samaritan law without a naloxone access law, and they typically moved to having both within about a year; given the limits of this measure, they say this finding should be interpreted cautiously.",
           "qualifies", SRC_HAM)],
   "Editor's full read (v65 h37, group B): the authors' own caution that the finding for laws without a naloxone law should be interpreted cautiously added (new anchor, Discussion, 1st paragraph); the Len Bias law tied to what the authors tie it to (one account of people jailed after a death in their house), not to the fear of a homicide charge; the man punished in jail lost privileges because he had also used the drugs, as the paper says; a how-point says many, not some, waited to see whether naloxone worked; a heroin card names the naloxone laws the arrest-protection laws were passed with, and the death rates it means."),
 "cl_ket_tusi_pink_cocaine": (INC / "v65_w1704.json", {
   "plain": [
    ("In New York dance-music nightclubs in 2024, about 3 in 100 people in that crowd said they had used tusi in the past year;",
     "In 2024, an estimated 3 in 100 adults who go to New York dance-music nightclubs said they had used tusi in the past year;"),
    ("had badly leaking heart valves that had to be replaced;",
     "had badly leaking heart valves; each had one valve replaced, and three had a second valve repaired;")]},
   [],
   "Editor's full read (v65 h37, group B): the 2.7% is a weighted estimate for adults who go to New York EDM nightclubs, not a share of the people met at the door (6.8% of them, the raw figure driven by frequent clubgoers): plain and a how-point; the plain says each patient had one valve replaced and three a second valve repaired, as the case series says; a ketamine card gives the paper's own reason why two drugs found in saliva need not have been taken together."),
 "cl_opi_tapering_long_term_risk": (INC / "v65_w1704.json", {
   "statement": [
    ("leaving out the first year so that short-term effects could wash out. The authors expected the later period to be safer;",
     "leaving out the first year so that short-term effects could wash out. Their earlier report on the same cohort (second-hand here) had found higher rates of overdose and mental health crisis in the first year after tapering. The authors expected the later period to be safer;"),
    ("emergency department visits or hospital admissions for overdose or withdrawal rose from 3.5 to 5.4",
     "emergency department visits or hospital admissions for overdose or withdrawal (any drug overdose, alcohol intoxication, or alcohol or drug withdrawal) rose from 3.5 to 5.4")],
   "outcome": [
    ("Emergency department visits or hospital admissions for overdose or withdrawal, for overdose alone",
     "Emergency department visits or hospital admissions for overdose or withdrawal (any drug overdose, alcohol intoxication, or alcohol or drug withdrawal), for overdose alone")],
   "plain": [
    ("on steady long-term opioids for pain and whose doses were then cut. The researchers expected things to get better once the first year was over.",
     "on steady long-term prescribed opioids and whose doses were then cut. Their earlier study had found more emergencies in the first year after a cut, but the researchers expected things to get better once that year was over.")]},
   [anchor("fenton_2022", "Introduction, 3rd paragraph",
           "opioid dose tapering was associated with higher rates of overdose and mental health crisis",
           "Cited by the authors from their own earlier report on the same cohort (second-hand here): opioid dose tapering was associated with higher rates of overdose and mental health crisis during a 1-year follow-up period in patients prescribed stable doses of long-term opioids; in the current study they hypothesised that the posttaper period would carry a lower risk than the pretaper period.",
           "qualifies", SRC_FEN)],
   "Editor's full read (v65 h37, group B): the authors' earlier report of higher rates in the first year after tapering (same cohort, second-hand) added to the statement, plain and a how-point (new anchor, Introduction, 3rd paragraph), so that leaving out the first year does not read as a safe year; the overdose-or-withdrawal outcome includes alcohol intoxication, as the paper defines it; the cohort was people on stable long-term prescribed opioids, not defined by pain (question and plain); a how-point says no level of cut went with clearly fewer emergencies, since the paper's test is significance."),
 "cl_opi_naloxone_risk_compensation": (R / "data/claims/heroin.json", {
   "statement": [
    ("and months protected 1 to 10% of the time with more overdoses;",
     "and splits at the lowest cut-offs (from any protection against none up to 10% or more against less) with more overdoses;")],
   "magnitude": [
    ("overdoses higher at 1-10%, lower from 34%;",
     "overdoses higher only at the lowest cut-offs (1% to 10%), lower at cut-offs from 34%;")],
   "plain": [
    ("But months with just a little of that protection went with more risk-taking and overdoses than months with none, which the authors put down to how the months were counted;",
     "But when months with any of that protection were compared with months with none, the protected months went with more risk-taking and overdoses, which the authors put down to counting nearly unprotected months as protected;")]},
   [],
   "Editor's full read (v65 h37, group B) of the part writer 1703 added (Elliott et al., 2026): the more frequent overdoses were found at the lowest cut-offs (any protection against none up to 10% or more against less), not in 'months protected 1 to 10% of the time' (statement, magnitude, a fentanyl card); the any-or-none split compared months with any protection, however much, with months with none, so 'months with just a little protection' was the authors' reading stated as a finding (plain, 'but'); the question asks about having naloxone around, not carrying it, since the cohort measured naloxone with a trusted person present."),
}

LINES = {
 "w1703_simple.json": {
  "cl_gen_good_samaritan_arrest": {
   "how": [(3, "Fear led some to wait to see if naloxone worked before calling, or to leave;",
            "Fear of arrest led many to wait to see if naloxone worked before calling, and some to leave;")]},
  "cl_opi_naloxone_risk_compensation": {
   "q": [(None, "Does carrying naloxone make people take more risks with opioids?",
          "Does having naloxone around make people take more risks with opioids?")],
   "but": [(None, "months with just a little protection went with more risk than months with none.",
            "any protection at all against none went with more risk, which the authors put down to how months were counted.")]},
 },
 "w1704_simple.json": {
  "cl_ket_tusi_pink_cocaine": {
   "how": [(1, "In 2024, about 3 in 100 people entering New York dance-music nightclubs said they had used tusi in the past year.",
            "In 2024, an estimated 3 in 100 adults who go to New York dance-music nightclubs said they had used tusi in the past year.")]},
  "cl_opi_tapering_long_term_risk": {
   "q": [(None, "Is cutting down a pain patient's long-term opioids always the safe choice?",
          "Is cutting down someone's long-term prescription opioids always the safe choice?")],
   "how": [(0, "The researchers expected fewer emergencies;",
            "The researchers, whose earlier study found more emergencies in the first year, expected fewer by then;"),
           (2, "no level of cut went with fewer emergencies than before.",
            "no level of cut went with clearly fewer emergencies than before.")]},
 },
}

TF = {
 "w1703_simple.json": [
  ("heroin", "In US counties, laws shielding overdose callers from arrest were linked with fewer heroin and synthetic opioid deaths two years later.",
   {"statement": ("laws shielding overdose callers from arrest were linked",
                  "laws shielding overdose callers from arrest, passed with naloxone laws, were linked"),
    "why": ("Death rates were 11% lower two years after such laws, passed with naloxone laws.",
            "Heroin and synthetic opioid overdose death rates were 11% lower two years after such laws than without them.")}),
  ("fentanyl-and-analogues", "People using opioids such as fentanyl in a New York study reported more overdoses in months mostly protected by naloxone.",
   {"why": ("only the least protected months were linked with more.",
            "only splits at the very lowest levels of protection showed more.")}),
 ],
 "w1704_simple.json": [
  ("ketamine", "Saliva tests show that people who use tusi ('pink cocaine') take ketamine and cocaine at the same time.",
   {"why": ("Ketamine with cocaine was the most common pair found. But saliva shows only the last few days and can't tell tusi from taking each drug separately.",
            "Ketamine with cocaine was the most common pair found, but saliva shows only the last day or two, and two drugs found together need not have been taken at the same time.")}),
 ],
}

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
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

for fn, claims in LINES.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for cid, fs in claims.items():
        L = d["claims"][cid]
        for f, v in fs.items():
            for i, o, n in v:
                if i is None: L[f] = rep(L[f], o, n, f"{cid}.{f}")
                else: L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")

for fn, items in TF.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for page, st, fs in items:
        hits = [i for i, t in enumerate(d["tf"][page]) if t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
        for f, (o, n) in fs.items():
            d["tf"][page][hits[0]][f] = rep(d["tf"][page][hits[0]][f], o, n, f"card {page}.{f}")

for fn in ("w1703_simple.json", "w1704_simple.json"):
    for cid, L in out[H / fn]["claims"].items():
        print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "but", len(L["but"].split()), "words; how", len(L["how"]))

for p, d in out.items():
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("wrote", p.relative_to(R))
