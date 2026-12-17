#!/usr/bin/env python3
"""h29 editor's full read, group A (18 December 2026): apply the fixes in data/verification/v65/h29/editor-full-A.md
to six answers (w1301: three; w1302: three), their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h29"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read A)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

SRC_LII = "PMC full text PMC10769130 (Nature Mental Health, author manuscript), all sections, Extended Data Tables 1 and 2 and figure legends read as prepared text"
SRC_BAR = "PMC full text PMC5428548 (open-access author manuscript, all sections; its tables and figures are not in the text; scripts/editor/v65_pmc.py)"

# claim id -> (file, {field: [(old, new)]}, new anchors, changelog, {anchor index: [(old, new)]} for hedges restored)
C = {
 "cl_ket_masked_anaesthesia": ("v65_w1301.json", {
   "statement": [("an analysis allowing for the groups' different scores on the day of surgery also found no difference (95% CI −8.41 to 4.49).",
                  "an analysis allowing for a possible difference in the groups' scores on the day of surgery (25.1 against 29.9, which the authors report did not differ between the groups) also found no difference (95% CI −8.41 to 4.49).")],
   "plain": [("but only once they were under anaesthesia, so nobody could feel or see which one they got.",
              "but only once they were under anaesthesia, so they could not feel or see which one they got."),
             ("and, in an extra check the researchers had not planned, those who guessed",
              "and, in an extra, exploratory check, those who guessed"),
             ("The authors think expectations, and the care around treatment, may explain part of the strong effects",
              "The authors think expectations, and other effects besides the drug's own, may explain part of the strong effects"),
             ("the authors linked this to existing heart disease, not to the trial.",
              "the authors linked this to existing heart and blood-vessel disease, not to the trial.")],
   "grade.risk_of_bias": [("day-0 scores differed somewhat, but an adjusted analysis agreed.",
                           "day-0 scores were somewhat lower in the ketamine group (25.1 against 29.9; the authors report no difference between the groups), and an analysis adjusted for them agreed.")]},
   [anchor("lii_2023", "Results > OUTCOMES, 2nd paragraph",
           "Pre-infusion baseline MADRS scores on day 0 did not differ between trial groups",
           "Pre-infusion baseline MADRS scores on day 0 (the day of surgery) did not differ between trial groups, as the authors report: ketamine 25.1 (SD 8.3), placebo 29.9 (SD 7.0).",
           "qualifies", SRC_LII)],
   "Editor's full read: the day-of-surgery scores are given as the authors report them (no difference between the groups; new anchor, Results > OUTCOMES, 2nd paragraph), not as 'different scores', in the statement and the grade; the plain says the patients, not 'nobody', could not tell the infusion (the anaesthetists' masking was not checked), calls the guess analysis exploratory, not 'not planned', drops 'the care around treatment' (the paper: effects other than the drug's own), and names heart and blood-vessel disease; the short answer uses person-first words.",
   {}),
 "cl_gen_needle_exchange_litter": ("v65_w1301.json", {
   "statement": [("The authors conclude that needle programmes are a significant means of collecting used syringes and do not increase the number left in public;",
                  "The authors read these results as suggesting that needle programmes are a significant means of collecting used syringes and do not increase the number left in public;")]},
   [], "Editor's full read: the authors' conclusion keeps its hedge ('these results suggest'), in the statement and in its anchor.",
   {3: [("the authors conclude that NSPs are a significant means of collecting used syringes and do not increase the amount of publicly discarded used syringes.",
         "the authors write that these results suggest that NSPs are a significant means of collecting used syringes and do not increase the amount of publicly discarded used syringes.")]}),
 "cl_gen_paracetamol_positive_empathy": ("v65_w1301.json", {
   "statement": [("but they state that no research has yet looked at paracetamol use and helpful, prosocial behaviour;",
                  "but they state that there is no research yet on paracetamol use and reduced helpful, prosocial behaviour in the USA;")],
   "plain": [("114 students were randomly given either an ordinary dose of paracetamol or a dummy drink,",
              "114 students were randomly given either paracetamol or a dummy drink,")]},
   [], "Editor's full read: the authors' note on missing research is limited to the USA, as the paper says; the plain no longer calls the study's dose 'ordinary' (the paper does not, and lines carry no amounts).",
   {}),
 "cl_opi_dentists_us_england": ("v65_w1302.json", {
   "statement": [("tramadol (4.8%) and, rarely, long-acting opioids (0.06%; 6,425 prescriptions), none of which English dentists prescribed.",
                  "tramadol (4.8%) and, rarely, long-acting opioids (0.06%; 6,425 prescriptions); English dentists prescribed no hydrocodone, oxycodone, tramadol or long-acting opioid (Table 2 counts their dihydrocodeine under codeine).")]},
   [], "Editor's full read: the statement no longer says English dentists prescribed none of the drugs listed for the US, codeine included (Table 2 counts their dihydrocodeine under codeine).",
   {}),
 "cl_opi_er_doctor_long_term": ("v65_w1302.json", {
   "statement": [("Repeat emergency visits for the same diagnosis within 14 and 30 days were similar in the two groups, which the authors read as no sign that low-intensity prescribers left pain untreated.",
                  "The authors looked at repeat emergency visits as possible evidence of pain left untreated: visits for the same diagnosis within 14 and 30 days were similar in the two groups, which they read as suggesting that more opioid prescribing did not prevent return visits.")],
   "plain": [("came to an emergency department and saw whichever doctor was on shift.",
              "came to an emergency department and saw an emergency doctor."),
             ("Patients of low prescribers did not come back more often with the same problem.",
              "Patients of low prescribers did not come back more often with the same problem. Patients of high prescribers had slightly more hospital visits linked to opioids, or to falls or fractures, in the following year: small differences that did not hold in every check.")]},
   [anchor("barnett_2017", "RESULTS, 5th paragraph",
           "Assessment of rates of short-term emergency department revisits for possible evidence of undertreated pain",
           "Rates of short-term emergency department revisits were assessed for possible evidence of undertreated pain: 14-day and 30-day repeat emergency department visits with the same primary diagnosis as the index visit were similar in the two prescriber groups (P>0.07).",
           "qualifies", SRC_BAR)],
   "Editor's full read: similar repeat visits are given as the authors' check for possible undertreated pain and their reading (more prescribing did not prevent revisits), not as a sign that pain was treated (statement and a how-point; new anchor, RESULTS, 5th paragraph); the plain no longer states as fact that patients saw 'whichever doctor was on shift', and adds the small rises in opioid-related and fall or fracture hospital encounters, with their limits.",
   {}),
 "cl_gen_overdose_deaths_race": ("v65_w1302.json", {
   "plain": [("Among people aged 15 to 34, white men had the highest rate in 2018, but by 2021 Native American men did.",
              "Among people aged 15 to 34, white men had the highest rate in 2018, just ahead of Native American men, but by 2021 Native American men had the highest.")],
   "grade.risk_of_bias": [("race and ethnicity may be misclassified, especially for American Indian or Alaska Native people (which, if anything, tends to undercount their deaths), and 2021 data are provisional.",
                           "race and ethnicity may be misclassified, especially for American Indian or Alaska Native people, and 2021 data are provisional.")]},
   [], "Editor's full read: the grade note drops a direction of misclassification the paper does not give; the plain, a how-point and a card say white men's 2018 rate at 15 to 34 was only just ahead of Native American men's (22.1 against 20.5).",
   {}),
}

# lines: file -> claim -> field -> whole new value (str) or [(index, old, new)] for how, or [(old, new)] for str fields
LINES = {
 "w1301_simple.json": {
  "cl_ket_masked_anaesthesia": {
    "short": "Maybe not. In 40 adults with depression given ketamine or salt water while under anaesthesia for surgery, depression eased in both groups, with no clear difference over three days.",
    "how": [(3, "the authors linked it to existing heart disease, not the trial.",
                "the authors linked it to existing heart and blood-vessel disease, not the trial.")]},
 },
 "w1302_simple.json": {
  "cl_opi_er_doctor_long_term": {
    "how": [(3, "with the same problem, a sign, in the authors' reading, that their pain was not left untreated.",
                "with the same problem, which the authors checked as a possible sign of pain left untreated.")]},
  "cl_gen_overdose_deaths_race": {
    "how": [(3, "At 15 to 34, white men had the highest rate in 2018, but Native American men did by 2021;",
                "At 15 to 34, white men had the highest rate in 2018, just ahead of Native American men, who had the highest by 2021;")]},
 },
}

# cards: file -> list of (claim, field, old, new); applied to every card of that claim (all pages) whose field holds old
TF = {
 "w1302_simple.json": [
  ("cl_gen_overdose_deaths_race", "why", "White men's rate had been the highest in 2018.",
   "In 2018, white men's rate had been the highest, just ahead of Native American men's."),
 ],
}

out = {}
for cid, (fn, fields, new, log, anc) in C.items():
    p = INC / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs:
            if f.startswith("grade."):
                dom = c["grade"]["domains"][f.split(".", 1)[1]]
                dom["note"] = rep(dom["note"], o, n, f"{cid}.{f}")
            else:
                c[f] = rep(c[f], o, n, f"{cid}.{f}")
    for i, pairs in anc.items():
        for o, n in pairs:
            c["evidence"][i]["extracted"] = rep(c["evidence"][i]["extracted"], o, n, f"{cid}.evidence[{i}]")
    c["evidence"].extend(new)
    c["version"] = bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

for fn in set(LINES) | set(TF):
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for cid, fs in LINES.get(fn, {}).items():
        L = d["claims"][cid]
        for f, v in fs.items():
            if isinstance(v, str):
                L[f] = v
            elif f == "how":
                for i, o, n in v:
                    L["how"][i] = n if o is None else rep(L["how"][i], o, n, f"{cid}.how[{i}]")
            else:
                for o, n in v: L[f] = rep(L[f], o, n, f"{cid}.{f}")
    for cid, f, o, n in TF.get(fn, []):
        hits = 0
        for page, items in d["tf"].items():
            for it in items:
                if it.get("claim") == cid and o in it[f]:
                    it[f] = rep(it[f], o, n, f"tf {page} {cid}.{f}"); hits += 1
        if not hits: sys.exit(f"tf {cid}.{f}: no card holds {o[:60]!r}")
        print("card", cid, f, hits)

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
