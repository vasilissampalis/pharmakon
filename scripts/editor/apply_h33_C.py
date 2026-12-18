#!/usr/bin/env python3
"""h33 editor's full read, group C (18 December 2026): apply the fixes in data/verification/v65/h33/editor-full-C.md
to the answers of writers 1505 and 1506, to cl_gen_incarceration_overdose_deaths (data/claims/general.json, the part
writer 1505's patch added: Kajeepeta et al. 2021), and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; CL = R / "data/claims"; H = R / "data/verification/v65/h33"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read C)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def src_of(claim, ref):
    for e in claim["evidence"]:
        if e["reference"] == ref and e.get("source_read"): return e["source_read"]
    sys.exit(f"no source_read for {ref}")

def anchor(ref, loc, locate, extracted, role):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

W5 = INC / "v65_w1505.json"; W6 = INC / "v65_w1506.json"; GEN = CL / "general.json"

C = {
 "cl_opi_naloxone_otc_pharmacies": (W5, {
   "statement": [
     ("60 of the 93 pharmacies with the over-the-counter product (65 in 100) kept it behind the counter;",
      "60 of the 93 pharmacies with the over-the-counter product (65 in 100) said it was kept behind the counter;"),
     ("North Carolina may differ from other states, and the first round",
      "the North Carolina study covers one state (the authors cite earlier studies finding its pharmacy access and prices similar to other states'), and the first round")],
   "plain": [
     ("Since 2023, naloxone, the medicine that reverses overdoses from opioids such as heroin, fentanyl and opioid painkillers, can be sold in the US without a prescription.",
      "Since 2023, a naloxone nasal spray can be sold in the US without a prescription (naloxone is the medicine that reverses overdoses from opioids such as heroin, fentanyl and opioid painkillers)."),
     ("Independent pharmacies were far less likely than big chains to have it,", "Independent pharmacies were far less likely than big chains to offer it that day,")]},
   [], "Editor's full read: the over-the-counter approval was for one nasal spray, not all naloxone (plain); the North Carolina limit gives the authors' own note that earlier studies found the state's access and prices similar to other states'; 'kept behind the counter' is what staff said; independents were less likely to offer it that day, the outcome measured, not 'to have it' (plain, a how-point)."),
 "cl_gen_police_diversion_ethnicity": (W5, {
   "statement": [
     ("and 70.7 in 100 ended with a criminal record (a charge or summons, or a caution).",
      "and 70.7 in 100 ended with a criminal record (a charge or summons, or a caution); not every force studied had a diversion scheme."),
     ("filled in by a statistical model that assumes it is predictable from the recorded details;",
      "filled in by a statistical model that assumes whether it is missing depends only on details that were recorded;")],
   "plain": [
     ("send people caught with small amounts of drugs to an education", "send people caught with drugs for their own use to an education")]},
   [], "Editor's full read: not every force studied had a diversion scheme, so the 26 in 100 offered diversion is a share across forces with and without one (statement, a card); the imputation's assumption worded as the paper words it (missing at random given the recorded details); 'small amounts' (the paper gives none) now 'drugs for their own use'; the short answer names the 15 forces studied, not all England."),
 "cl_nic_menthol_ban_black_market": (W6, {
   "statement": [
     ("Limits: a survey of self-reports with only 138 menthol smokers;",
      "Limits: a survey of self-reports with only 138 menthol smokers; some of the quit attempts people reported (over the past 18 months) may have come before the bans;"),
     ("so a bigger market may behave differently;",
      "so a bigger market may behave differently (editors' note; the authors expect the benefits of a ban to be even greater there);")],
   "plain": [
     ("about 1 in 5 had quit two years later,", "about 1 in 5 had quit by the 2018 survey,")]},
   "MENTHOL_ANCHORS",
   "Editor's full read: the authors' limit that some quit attempts reported over 18 months may predate the bans added (new anchor); the editors' caution about a bigger market now stands beside the authors' own expectation of greater benefits there (new anchor); the two surveys were not two years apart for everyone ('by the 2018 survey')."),
 "cl_nic_plain_packs_illicit": (W6, {
   "statement": [
     ("were not followed by a rise in the illicit tobacco smokers reported using,",
      "were not followed by a detectable rise in the kinds of illicit tobacco smokers reported using,")],
   "plain": [
     ("No rise was seen in the kinds of illicit tobacco counted", "No clear rise was seen in the kinds of illicit tobacco counted")]},
   [], "Editor's full read: one counted kind (cheap international brands) went from under 0.1% to 0.2%, not significant with a wide interval, so 'no rise' is now 'no detectable' or 'no clear' rise (statement, plain, short answer)."),
 "cl_nic_very_low_nicotine_cigarettes": (W6, {
   "statement": [
     ("against 17% on usual-nicotine research cigarettes.",
      "against 17% on usual-nicotine research cigarettes (81% answered that follow-up; the other reduced-nicotine groups did not differ significantly, and no group differed significantly from people on their usual brand)."),
     ("other cigarettes were not barred;", "other cigarettes were not barred; people on lower-nicotine cigarettes guessed that their cigarettes held less nicotine;")],
   "plain": [
     ("Breath carbon monoxide and puff size did not go up,", "Breath carbon monoxide and the total volume of their puffs did not go up,")]},
   [], "Editor's full read: the quit-attempt result is against usual-nicotine research cigarettes only, not against people's own brand, and rests on the 81% who answered (statement, a how-point); the trial measured total puff volume, not puff size (plain, a how-point); the authors' note that people guessed their lower nicotine added to the limits."),
 "cl_gen_incarceration_overdose_deaths": (GEN, {
   "statement": [
     ("funded by the US National Institute on Drug Abuse;", "supported in part by the US National Institute on Drug Abuse;"),
     ("and 2.5% more deaths by suicide (1.025, 1.020 to 1.029) among everyone in the county,",
      "and 2.5% more deaths by suicide (1.025, 1.020 to 1.029) among the county's residents younger than 75,"),
     ("gave rises in substance-use deaths of 1.3% to 7.3%.", "gave rises in substance-use deaths of 1.3% to 7.3%, and in suicides of 1.3% to 4.3%.")],
   "plain": [
     ("deaths from substance use and from suicide among everyone living there were a little higher",
      "deaths from substance use and from suicide among people under 75 living there were a little higher")],
   "grade.reasoning": [
     ("more substance-use and suicide deaths among all residents a year later", "more substance-use and suicide deaths among residents under 75 a year later")]},
   [], "Editor's full read (the part added by writer 1505's patch, Kajeepeta et al. 2021): the county study counted deaths of residents younger than 75, not of everyone (statement, plain, grade reasoning, a how-point, a card); the suicide bounds from the withheld counts added beside the substance-use ones; NIDA supported the study in part."),
}

LINES = {
 "w1505_simple.json": {
  "cl_opi_naloxone_otc_pharmacies": {
    "how": [(1, "Independent pharmacies were far less likely than big chains to have it,", "Independent pharmacies were far less likely than big chains to offer it that day,")]},
  "cl_gen_police_diversion_ethnicity": {
    "short": "Not in 15 English police forces: people recorded as Black were less likely than people recorded as White to be offered diversion, the route meant to avoid a criminal record."},
  "cl_gen_incarceration_overdose_deaths": {
    "how": [(2, "deaths from substance use among everyone there were about 2.6% higher", "deaths from substance use among residents under 75 were about 2.6% higher")]},
 },
 "w1506_simple.json": {
  "cl_nic_plain_packs_illicit": {
    "short": "No clear rise. In an Australian phone survey of 8,679 smokers, the illicit kinds counted stayed rare after plain packs; loose 'chop-chop' stayed at 3 to 4 in 100 smokers."},
  "cl_nic_very_low_nicotine_cigarettes": {
    "how": [(1, "Breath carbon monoxide and puff size did not go up,", "Breath carbon monoxide and the total volume of their puffs did not go up,"),
            (2, "against 17 in 100 on usual-nicotine research cigarettes.",
                "against 17 in 100 on usual-nicotine research cigarettes, but not clearly more than people on their own brand.")]},
 },
}

TF = {
 "w1505_simple.json": [
  ("cannabis", "In an English police study of drug possession cases, mostly cannabis, only about 1 in 4 cases were offered diversion.",
   {"why": ("which goes on the criminal record.", "which goes on the criminal record. Not every police force studied had a diversion scheme.")}),
  ("general", "In a US study of 1,094 counties, jailing more people was followed by fewer deaths from substance use among everyone living there.",
   {"statement": ("among everyone living there.", "among people under 75 living there.")}),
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
            if f == "grade.reasoning":
                c["grade"]["reasoning"] = rep(c["grade"]["reasoning"], o, n, f"{cid}.{f}")
            else:
                c[f] = rep(c[f], o, n, f"{cid}.{f}")
    if new == "MENTHOL_ANCHORS":
        s = src_of(c, "chunghall_2022")
        new = [anchor("chunghall_2022", "Discussion, 8th paragraph",
                      "reported quit attempts (made in the last 18 months) before menthol bans came into effect",
                      "Because the post-ban survey ran from February to July 2018 and asked about quit attempts in the last 18 months, some respondents may have reported quit attempts made before the menthol bans came into effect (a limitation the authors name).",
                      "qualifies"),
               anchor("chunghall_2022", "Discussion, 7th paragraph",
                      "benefits of a menthol cigarette ban are likely to be even greater in countries",
                      "The authors expect the public health benefits of a menthol cigarette ban to be even greater in countries such as the USA, where menthol smoking and menthol cigarette sales were substantially higher than in Canada before the bans.",
                      "qualifies")]
        for a in new: a["source_read"] = s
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
            else:
                for i, o, n in v:
                    L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")
        for f in ("q", "short"):
            print(cid, f, len(L[f].split()), "words")

for fn, items in TF.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for page, st, fs in items:
        hits = [t for t in d["tf"][page] if t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
        for f, (o, n) in fs.items():
            hits[0][f] = rep(hits[0][f], o, n, f"card {page}.{f}")

for p, d in out.items():
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("wrote", p.relative_to(R))
