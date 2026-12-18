#!/usr/bin/env python3
"""h34 editor's full read, group D (18 December 2026): apply the fixes in data/verification/v65/h34/editor-full-D.md
to the answers of writers 1557 and 1558 and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h34"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read D)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

SRC_KON = "PMC HTML full text, PMC4226329 (all sections, Tables 1 to 3 and notes; figures not read)"
W7, W8 = INC / "v65_w1557.json", INC / "v65_w1558.json"

C = {
 "cl_bup_pharmacy_pickup": (W7, {
   "statement": [
     ("When a pharmacist visited 11 of a convenience sample of 18 pharmacies that had not confirmed by phone,",
      "When a pharmacist visited 11 of a convenience sample of 18 pharmacies that had said by phone they did not have it,"),
     ("most often to doctors of certain specialties.", "most often to prescribers of certain specialties.")],
   "plain": [
     ("the rest said they did not have it, would not say, or kept it for existing patients.",
      "the rest said they did not have it, would not say, or kept it for existing patients or certain prescribers, and 10 could not be reached."),
     ("when a pharmacist visited 11 Maryland pharmacies that had not confirmed by phone, 10 said they had it in stock.",
      "when a pharmacist visited 11 Maryland pharmacies that had said by phone they did not have it, 10 said they had it in stock."),
     ("Staff there named order limits, cost,", "Staff there named ordering delays and short supply, cost,")]},
   [], "Editor's full read: the pharmacies visited in Maryland were ones that had said by phone they did not have Suboxone, not only ones that had not confirmed it (statement, plain, but line); staff named ordering delays and short supply, not 'order limits' (plain); the plain's list of the other answers adds certain prescribers and the 10 not reached; Florida's hospital restrictions were to prescribers ('providers') of certain specialties, not only doctors."),
 "cl_kra_liver_long_term": (W7, {
   "statement": [
     ("the authors warn that 'improved kidney function' would over-read this and put it down, without having measured muscle, to lower body mass.",
      "the authors warn that 'improved kidney function' would over-read this and suggest it is likely due to lower body mass, from which they infer lower muscle mass without having measured it.")],
   "plain": [
     ("which the authors put down to lower body weight, not better kidneys.",
      "which the authors think is likely due to lower body weight rather than better kidneys.")]},
   [], "Editor's full read: the authors' reading of the lower creatinine keeps its hedge ('likely', inferred from body mass, muscle not measured) in the statement and plain; a card says the liver enzyme tests did not clearly differ, not that they were 'similar', and says that albumin was lower with 5 or more years of use than with under 5."),
 "cl_amph_mph_adhd_relapse": (W7, {
   "statement": [
     ("a change that did not reach significance (p = 0.090), which the authors call a trend.",
      "a change that did not reach significance (p = 0.090), which the authors call a trend. The authors add that some people are sensitive to the medicine's effects on the heart and circulation, and that misuse and passing on of the medicine remain a concern in treatment for substance dependence."),
     ("while the Results text gives p = 0.002 for all symptoms.",
      "while the Results text gives p = 0.002 for all symptoms; the abstract gives p = 0.032 for retention in treatment, the Results text p = 0.001.")],
   "plain": [
     ("Loss of appetite, headaches, sleep problems and sweating were more common on methylphenidate.",
      "Loss of appetite, headaches, sleep problems and sweating were more common on methylphenidate, and pulse tended to rise in the methylphenidate group, though not significantly.")]},
   [anchor("konstenius_2014", "Discussion, 8th paragraph", "some individuals are sensitive to the cardiovascular effects of MPH",
           "The authors write that long-term safety data for methylphenidate and other stimulant medicines for ADHD in adults are largely lacking, with a concern from earlier studies about an increased risk of cardiovascular events; in this trial blood pressure and pulse did not rise significantly, but some individuals are sensitive to the cardiovascular effects of methylphenidate.",
           "qualifies", SRC_KON),
    anchor("konstenius_2014", "Discussion, 6th paragraph", "abuse and diversion of medication should always be a concern in SUD treatment",
           "The authors write that the long-acting (OROS) form is more difficult to use by a non-oral route such as injection or snorting, lowering the risk of misuse and diversion, but that misuse and diversion of medication should always be a concern in treatment for substance use disorders.",
           "qualifies", SRC_KON),
    anchor("konstenius_2014", "Abstract, Findings", "better retention to treatment (P = 0.032)",
           "The abstract reports better retention to treatment with methylphenidate at P = 0.032 (the Results text gives P = 0.001 for median retention).",
           "qualifies", SRC_KON)],
   "Editor's full read: the methylphenidate group's pulse trend, which the paper reports, now stands in the plain and a how-point; the authors' cautions on heart and circulation and on misuse and passing on of the medicine added to the statement (two new anchors); the abstract's P = 0.032 for retention, against the Results text's P = 0.001, noted beside Figure 2's (new anchor)."),
 "cl_meth_self_report_accuracy": (W8, {}, [],
   "Editor's full read: the short answer's wording made plain ('in 96 of 100 weeks when a saliva test found meth'); no change of figures."),
 "cl_mdma_drug_alert_intentions": (W8, {
   "plain": [
     ("MDMA can cause serious harm, such as overheating, and sometimes death.",
      "Most people who use MDMA have no serious problems, but MDMA poisoning can cause serious harm, such as overheating, and sometimes death.")]},
   [], "Editor's full read: the plain keeps the introduction's whole sentence on harm: most people who use MDMA have no serious adverse effects, but poisoning can cause serious harm and sometimes death."),
 "cl_gen_police_seizure_no_arrest": (W8, {
   "statement": [
     ("whose police force has since 2006 had a policy that limits enforcement against simply having drugs",
      "whose police force adopted in 2006 a policy that limited enforcement against simply having drugs")],
   "plain": [
     ("police policy since 2006 has limited enforcement against simply having drugs, yet in 2019 to 2021,",
      "a police policy adopted in 2006 limited enforcement against simply having drugs, yet in 2019 to 2021,")]},
   [], "Editor's full read: the 2006 police policy is dated to the paper (2023), not stated as current (statement, plain, a card); the short answer leads with what the study found (68 in 100 got more drugs straight away) and then says street supply was not measured."),
}

LINES = {
 "w1557_simple.json": {
  "cl_bup_pharmacy_pickup": {
    "but": [("10 of 11 Maryland pharmacies visited after not confirming by phone said they had it in stock.",
             "10 of 11 Maryland pharmacies visited after saying by phone they did not have it said they had it in stock.")]},
  "cl_amph_mph_adhd_relapse": {
    "how": [(3, "sleep problems and sweating were more common on methylphenidate.",
                "sleep problems and sweating were more common on methylphenidate, and pulse tended to rise (not significantly).")]},
 },
 "w1558_simple.json": {
  "cl_meth_self_report_accuracy": {
    "short": "Mostly not, in this study: in an Australian trial, 139 people dependent on meth said they had used in 96 of 100 weeks when a saliva test found meth."},
  "cl_gen_police_seizure_no_arrest": {
    "short": "In Vancouver (2009–2012), 68 in 100 people whose drugs police took without arrest said they got more straight away. The study did not measure street supply."},
 },
}

TF = {
 "w1557_simple.json": [
  ("kratom", "In one Thai study, liver enzyme tests of people who used kratom leaves for years were similar to neighbours' tests, but albumin was lower with longer use.",
   {"statement": ("of people who used kratom leaves for years were similar to neighbours' tests,", "of people who used kratom leaves did not clearly differ from neighbours' tests,"),
    "why": ("was lower with 5+ years of use.", "was lower with 5+ years of use than with under 5.")}),
 ],
 "w1558_simple.json": [
  ("general", "Vancouver police have a policy of limiting enforcement for simple drug possession. Because of it, police stopped taking people's drugs without arrest.",
   {"statement": ("Vancouver police have a policy of limiting", "Vancouver police adopted a policy in 2006 of limiting")}),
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
            if isinstance(v, str):
                L[f] = v
            elif f == "how":
                for i, o, n in v:
                    L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")
            else:
                for o, n in v:
                    L[f] = rep(L[f], o, n, f"{cid}.{f}")
for fn in LINES:
    for cid, L in out[H / fn]["claims"].items():
        print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words")

for fn, items in TF.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for page, st, fs in items:
        hits = [t for t in d["tf"][page] if t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
        for f, (o, n) in fs.items():
            hits[0][f] = rep(hits[0][f], o, n, f"card {page}.{f}")

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
