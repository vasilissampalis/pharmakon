#!/usr/bin/env python3
"""h30 editor's full read, group B (18 December 2026): apply the fixes in data/verification/v65/h30/editor-full-B.md
to six answers (w1353: three; w1354: three), their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h30"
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

SRC_WOO = "PMC full text PMC7610182 (Psychological Medicine 2020; open-access text, every section and Tables 1 and 2; figures and supplement not read)"

C = {
 "cl_opi_setting_drug_choice": ("v65_w1353.json", {
   "plain": [("This difference by place was statistically significant (P = 0.02).",
              "Rats away from home also chose cocaine for a larger share of their choices than rats at home, a statistically significant difference (P = 0.02).")]},
   [], "Editor's full read: in the plain, P = 0.02 is tied to the share of cocaine choices it tests, not to the counts of rats with each preference; the rate line no longer calls the place effect 'only just significant'.",
   {}),
 "cl_gen_police_drug_experts": ("v65_w1353.json", {
   "statement": [("police officials asked for the research behind the evaluation named no other.",
                  "police officials asked for the research behind the evaluation named none.")],
   "plain": [("In one, the famous 94% accuracy came from drivers already arrested for drugs,",
              "In one, the headline 94% accuracy came from drivers already arrested for suspected drugged driving,"),
             ("By his reading, the studies do not prove the officers accurate, not that officers are always wrong, and it did not judge newer studies.",
              "By his reading, the studies do not prove the officers accurate; that does not mean officers are always wrong, and the review did not judge other peer-reviewed studies of similar testing.")],
   "grade.indirectness": [("does not assess the later peer-reviewed studies it mentions",
                           "does not assess the other peer-reviewed studies of similar testing it mentions")]},
   [], "Editor's full read: police officials named no validating research at all ('none', not 'no other'); the drivers in Compton were arrested for suspected drugged driving, not 'for drugs' or 'drug use' (plain, a how-point, a card); the PCP and cocaine figures are for drivers already arrested and tested (a how-point, a card); the peer-reviewed studies the paper mentions are not said to be newer or later (plain, grade).",
   {}),
 "cl_gen_paroxetine_teens": ("v65_w1353.json", {
   "statement": [("nor the older antidepressant imipramine improved depression more than placebo over eight weeks",
                  "nor the older antidepressant imipramine improved depression significantly more than placebo over eight weeks"),
                 ("a suicide attempt in the current episode, an overdose attempt in the past,",
                  "a suicide attempt in the current episode, a past suicide attempt by overdose,")],
   "plain": [("A 2001 journal article on a company trial said so, and it was widely cited.",
              "A 2001 journal article on a company trial said so, and it was influential."),
             ("other ways of coding them would give somewhat different numbers.",
              "other ways of coding them would give different numbers."),
             ("and teenagers with serious suicidal plans or past attempts were left out.",
              "and teenagers with a definite suicide plan, a suicide attempt during their current depression, or certain earlier attempts were left out.")]},
   [], "Editor's full read: 'no better than placebo' keeps the paper's 'not significantly different' in the statement; the 2001 article is called influential (the paper's word), not 'widely cited'; other coding gives 'different', not 'somewhat different', numbers; the exclusions are those of Box 1, not all past attempts; the rate line says two reanalysts worked for people taking legal action (the paper says one was paid), not that both were paid.",
   {}),
 "cl_opi_women_pain_relief": ("v65_w1354.json", {},
   [], "Editor's full read: the short answer answers 'for the same pain' with the gap at the same (severe) pain level, 50 against 59 in 100, not the unadjusted overall figure; a how-point says the gaps at every pain level are Israel's.",
   {}),
 "cl_nic_smoking_mental_illness_direction": ("v65_w1354.json", {
   "statement": [("genes linked to more smoking went with higher odds of both conditions, and the link the other way was weaker",
                  "genes linked to more smoking went with higher odds of both conditions, and the evidence for a link the other way was weaker"),
                 ("The authors conclude the link is due at least in part to smoking itself,",
                  "The authors write that the findings suggest the link is due at least in part to smoking itself,")],
   "plain": [("The other way round was weaker:", "The evidence the other way round was weaker:"),
             ("The authors conclude smoking explains the link at least in part, but cannot say how much.",
              "The authors say the findings suggest smoking explains the link at least in part, but cannot say how much.")]},
   [anchor("wootton_2020", "Abstract, Conclusions",
           "These findings suggest that the association between smoking, schizophrenia and depression is due",
           "The authors' conclusion, hedged: these findings suggest that the association between smoking, schizophrenia and depression is due, at least in part, to a causal effect of smoking.",
           "qualifies", SRC_WOO),
    anchor("wootton_2020", "Abstract, Results",
           "We found some evidence that genetic liability to depression increases smoking",
           "The abstract grades the evidence: strong evidence that smoking is a risk factor for both schizophrenia and depression; some evidence that genetic liability to depression increases smoking; mixed evidence for schizophrenia, with very weak evidence for an effect on smoking initiation.",
           "qualifies", SRC_WOO)],
   "Editor's full read: the authors' conclusion keeps its hedge ('these findings suggest'), in the statement and the plain (new anchor, Abstract, Conclusions); the reverse direction is weaker in its evidence, as the abstract grades it, not in an effect size measured on another scale (statement, plain, a how-point; new anchor, Abstract, Results).",
   {}),
 "cl_opi_heroin_starting_age": ("v65_w1354.json", {
   "plain": [("the average age at first use stayed under 25 until 2010,",
              "the average age at first use stayed mostly under 25 until 2010,"),
             ("heroin use is under-reported, and the surveys miss many of the people whose use became most serious.",
              "heroin use is likely under-reported by a wide margin, and people whose use became most serious may be especially under-counted.")]},
   [], "Editor's full read: the plain keeps 'mostly under 25'; the plain and the but keep the authors' hedges on under-reporting ('likely') and on people with the most serious use ('may be particularly under-represented'), in place of 'miss many'.",
   {}),
}

LINES = {
 "w1353_simple.json": {
  "cl_opi_setting_drug_choice": {
    "rate": [("small groups, and a setting effect only just significant.",
              "small groups, and a place effect that was modest in statistical terms.")]},
  "cl_gen_police_drug_experts": {
    "how": [(0, "In one study the drivers were already arrested for drugs and 94 in 100",
                "In one study the drivers were already arrested for suspected drugged driving and 94 in 100"),
            (3, "In one study, officers identified 91 in 100 drivers who had PCP,",
                "In one study of drivers already arrested, officers identified 91 in 100 who had PCP,")]},
  "cl_gen_paroxetine_teens": {
    "rate": [("and two reanalysts had been paid in court cases against the maker.",
              "and two reanalysts have worked for people taking legal action against the maker.")]},
 },
 "w1354_simple.json": {
  "cl_opi_women_pain_relief": {
    "short": "Not in these hospitals. In Israeli emergency department records, women reporting severe pain left with a painkiller prescription less often than men: 50 against 59 in 100.",
    "how": [(0, "The gap showed at mild, moderate and severe pain,", "In Israel, the gap showed at mild, moderate and severe pain,")]},
  "cl_nic_smoking_mental_illness_direction": {
    "how": [(0, "It ran the other way more weakly:", "Evidence for the other direction was weaker:")]},
  "cl_opi_heroin_starting_age": {
    "but": [("which under-count heroin use and miss many of the people whose use became most serious.",
             "which likely under-count heroin use and may especially miss people whose use became most serious.")]},
 },
}

TF = {
 "w1353_simple.json": [
  ("cl_gen_police_drug_experts", "why", "The drivers had already been arrested for suspected drug use",
   "The drivers had already been arrested for suspected drugged driving"),
  ("cl_gen_police_drug_experts", "why", "Officers identified 19 in 100 drivers who had cocaine, against 91 in 100 with PCP.",
   "Among drivers already arrested and tested, officers identified 19 in 100 who had cocaine, against 91 in 100 with PCP."),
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
                    L["how"][i] = rep(L["how"][i], o, n, f"{cid}.how[{i}]")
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
