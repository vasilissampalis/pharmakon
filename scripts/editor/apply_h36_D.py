#!/usr/bin/env python3
"""h36 editor's full read, group D (18 December 2026): apply the fixes in data/verification/v65/h36/editor-full-D.md
to four new answers (w1657: three; w1658: one), to the parts writer 1658's patches added to cl_kra_product_contamination
(data/claims/kratom.json) and cl_gen_compulsory_treatment (data/claims/general.json), and to their lines and myth-or-fact
cards. Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h36"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read D)"
SRC = "PMC HTML full text (all sections; figures not read)"


def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)


def anchor(ref, loc, locate, extracted, role):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": SRC}


def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"


# claim id -> (file, {field: [(old, new)]}, new anchors, changelog); "grade.<domain>" edits that domain's note
C = {
 "cl_opi_rehab_medication_access": (INC / "v65_w1657.json", {
   "statement": [
    ("in one telephone audit (a 'secret shopper' study) of the services",
     "in one telephone audit (a so-called secret shopper study) of the services"),
    ("and all but one required job-like work. Why it matters",
     "and all but one required job-like work. The authors add that OAT was widely unavailable among providers that were not faith-based too, and that 2 of the 16 allowing it were faith-based; they read the barrier as a kind of faith-based programme that resists evidence-based treatment, treats unpaid labour as therapy and works without a state licence or supervision, not faith itself. Why it matters"),
    ("Limits: one US state in early 2023;", "Limits: one US state, February to May 2023;")],
   "plain": [
    ("phoned every residential rehab they could find in early 2023.",
     "phoned every residential rehab they could find, between February and May 2023."),
    ("The most common kind of service was unlicensed and faith-based, barred the medicines and made residents work.",
     "The most common kind of service was unlicensed and faith-based, barred the medicines and made residents work; the authors say the barrier is this kind of programme, not faith itself, since services that were not faith-based mostly barred the medicines too.")]},
   [anchor("carroll_2024", "Discussion, 2nd paragraph",
           "OAT was widely unavailable among non-faith-based providers in our sample as well",
           "The authors write that OAT was widely unavailable among non-faith-based providers as well, and that two of the 16 providers allowing access to OAT are faith-based, one of them licensed for residential substance use services; they read their data as suggesting that the barrier is not faith orientation itself but a specific kind of faith-based programming that resists evidence-based treatment, prioritises unpaid labour as a supposedly therapeutic activity and operates without state licensure or supervision.",
           "qualifies")],
   "Editor's full read: the authors' own caution that OAT was barred by most services that were not faith-based too, and that the barrier is a kind of programme, not faith itself, added to the statement, plain and a card (new anchor, Discussion, 2nd paragraph); the calling period given as February to May 2023, not 'early 2023'; one quotation only ('secret shopper' no longer quoted); the short answer names one state; a how-point says 'no evidence that residential rehab gives better results', as the paper says; a heroin card gives a share of services, not 'less often'."),
 "cl_scb_school_vapes": (INC / "v65_w1657.json", {
   "statement": [
    ("were found far more often than THC, the main intoxicating compound of cannabis:",
     "were found in far more of the samples than THC, the main intoxicating compound of cannabis:"),
    ("(94% sensitivity and 95% specificity in samples of known content)",
     "(94% sensitivity and 95% specificity on the laboratory-tested samples it was tuned with)"),
    ("the samples were not linked to how many pupils they came from;",
     "the samples were not linked to how many pupils they came from; the paper's P values for the school correlations are hard to read, since it calls correlations with P values of 0.015 and 0.007 weak or absent;")],
   "plain": [
    ("handed in the vapes they seized over one school year, and a laboratory tested them.",
     "handed in the vapes they seized over one school year, and they were tested, in a laboratory for two of the three regions and with a portable detector for the third.")],
   "grade.imprecision": [
    ("the poverty correlation rests on 11 schools, stated.",
     "the poverty correlation rests on 11 schools, and the paper's P values for its school correlations are hard to interpret, both stated.")]},
   [anchor("cozier_2025", "Results > Correlation of school demographics with SC positive e‐cigarettes, 1st paragraph",
           "However, there is weak/no correlation with persistent absence",
           "The authors describe weak or no correlation of synthetic cannabinoid vapes with persistent absence (r = 0.30, P = 0.015), the percentage of pupils with special educational needs support (r = 0.50, P = 0.847) and education, health and care plans (r = 0.27, P = 0.007), against r = 0.65, P = 0.003 for free school meals (editors' note: two of the P values they call weak or no correlation are below 0.05).",
           "qualifies")],
   "Editor's full read: 'far more of the samples', not 'far more often' (statement, a cannabis card); the portable detector's accuracy was measured on the same laboratory-tested samples it was tuned with; the plain no longer says a laboratory tested every sample (one region used the portable detector); the paper's P values for the school correlations added to the limits as hard to read (new anchor, Results > Correlation of school demographics, 1st paragraph); the question asks what is in seized vapes, which the study tested, not what made pupils collapse, which it did not, and the short answer leads with THC's rarity."),
 "cl_opi_end_of_life_survival": (INC / "v65_w1657.json", {
   "statement": [
    ("which were not recorded, and call it too early for a conclusion.",
     "which were not recorded, and call it too early for a conclusion; they also note that it fits earlier studies suggesting effects of morphine on cancer progression and survival in some cancers, effects that are poorly understood and have been explored in laboratory models, and call for a well-designed study."),
    ("all unadjusted; the authors explain these by people in better condition living long enough to receive such care.",
     "all unadjusted; the authors explain the longer survival with clinic and home visits by people in better condition living long enough to receive them, and the shorter survival with admission by more complex conditions.")],
   "plain": [
    ("which could leave pain poorly relieved.", "which could leave symptoms poorly relieved.")]},
   [anchor("sathornviriyapong_2016", "Discussion, 2nd paragraph",
           "consistent with the results from previous studies that showed the effects of morphine",
           "The authors write that the post hoc morphine-only finding is consistent with previous studies showing effects of morphine on cancer progression or recurrence and survival in some specific types of cancer, effects still poorly understood and explored in preclinical models; they say a further, well-designed study is required to clarify whether there is an association between classes of opioids and the survival of cancer patients.",
           "qualifies")],
   "Editor's full read: the authors' second reading of the morphine-only finding (earlier studies, partly in laboratory models, of morphine and cancer progression; poorly understood; a well-designed study needed) added beside the confounding reading (new anchor, Discussion, 2nd paragraph); the authors' explanation applies to the visits and admissions only, not to chemotherapy and radiotherapy; the plain says 'symptoms', not 'pain', poorly relieved; a second prescription-opioids card on the authors' own caution about the morphine-only finding, carried by the statement and a how-point."),
 "cl_coc_honey_bees": (INC / "v65_w1658.json", {
   "statement": [
    ("Harnessed bees given cocaine more often extended their proboscis (tongue)",
     "More of the harnessed bees given cocaine extended their proboscis (tongue)")],
   "plain": [
    ("later chose that place more often than bees given a dummy treatment,",
     "later preferred that place more strongly than bees given a dummy treatment,")]},
   [],
   "Editor's full read: 'more of the harnessed bees' extended the proboscis (a share of bees), not 'more often'; the place preference is stated as stronger than in bees given a dummy treatment, since all bees were trained to that place (statement wording kept; plain, short answer and a card); no amount in any line (a how-point no longer speaks of very low amounts)."),
 "cl_kra_product_contamination": (R / "data/claims/kratom.json", {
   "statement": [
    ("had a laboratory-confirmed infection with one of six outbreak strains of Salmonella, a germ that causes food poisoning,",
     "had a laboratory-confirmed infection with an outbreak strain of one of six types of Salmonella, a germ that causes food poisoning,"),
    ("that routine toxicology tests do not usually detect MGM-15; and that third-party tests might not include newer derivatives.",
     "that routine toxicology tests do not usually detect MGM-15; that third-party tests might not include newer derivatives; and that, because these compounds act on opioid receptors, naloxone, the medicine that reverses opioid overdose, is expected to reverse an overdose from them.")],
   "plain": [
    ("much more potent than the leaf and not on the label.",
     "much more potent than the leaf and not on the label; the report says naloxone, the medicine that reverses opioid overdose, is expected to work against it.")]},
   [anchor("rodda_2026", "Preliminary Conclusions and Actions, 3rd paragraph",
           "naloxone is expected to reverse overdose",
           "Because these compounds (kratom-derived opioids such as MGM-15) act on μ-opioid receptors, the report says naloxone is expected to reverse overdose (citing earlier work); it also asks clinicians and medical examiners to ask about supplement use and to request comprehensive toxicology testing in unexplained drug-related deaths.",
           "supports")],
   "Editor's full read of writer 1658's patch (Schwensohn 2022, Rodda 2026): the outbreak cases had an outbreak strain of one of six Salmonella serotypes (not 'one of six strains'); the report's safety fact that naloxone is expected to reverse an overdose from these compounds added to the statement, plain and a how-point (new anchor, Preliminary Conclusions and Actions, 3rd paragraph); the short answer says 'measurable' metals; the cat's claw card states the finding instead of a 'cannot' that nobody claims."),
 "cl_gen_compulsory_treatment": (R / "data/claims/general.json", {
   "statement": [
    ("in 2010 to 2019 the yearly rise in death rates was similar (mean slope 1.32 with a law against 1.21 without, p = 0.39);",
     "in 2010 to 2019 the yearly rise in death rates did not differ significantly (mean slope 1.32 with a law against 1.21 without, p = 0.39);"),
    ("or under-used because physicians oppose them or do not know of them.",
     "or under-used because physicians oppose them or do not know of them. They also write, citing other studies (second-hand), that mandated treatment can be effective, while noting the medical community's concerns about patients' autonomy and capacity.")]},
   [anchor("cochran_2024", "Discussion, 2nd paragraph",
           "recent literature has uncovered mandated treatment for SUD can be effective",
           "The authors write, citing other studies (second-hand), that recent literature has found mandated treatment for substance use disorder can be effective, but more research is needed; they note that historical abuse of involuntary commitment has led to scepticism in the medical community and that patient autonomy and capacity remain valid concerns; more research is needed on the laws' effect on relapse and overdose rates.",
           "qualifies")],
   "Editor's full read of writer 1658's patch (Cochran 2024): the 2010–2019 rise 'did not differ significantly', not 'was similar' (statement, a how-point); the authors' own view, citing other studies, that mandated treatment can be effective, with their note on patients' autonomy, added (new anchor, Discussion, 2nd paragraph)."),
}

LINES = {
 "w1657_simple.json": {
  "cl_opi_rehab_medication_access": {
   "short": [(None, "Often not. In North Carolina, only 16 of 66 residential rehabs that answered callers let residents take methadone or buprenorphine, and half spoke against them.",
              "Often not in North Carolina: only 16 of 66 residential rehabs that answered callers let residents take methadone or buprenorphine, and staff at half spoke against them.")],
   "but": [(None, "One US state in early 2023,", "One US state in 2023,")],
   "how": [(3, "and say rehab has not been shown to do better.",
            "and say there is no evidence that residential rehab gives better results for opioid addiction.")]},
  "cl_scb_school_vapes": {
   "q": [(None, "When pupils collapse after vaping at school, is it weed?",
          "Is it weed in the vapes teachers take off pupils at school?")],
   "short": [(None, "Not in these seized vapes: of 512 samples from 27 English schools, 17 in 100 held synthetic cannabinoids ('spice'-type drugs) and 1 in 100 held THC, weed's main drug.",
              "Rarely: of 512 vapes and liquids seized at 27 English schools, 1 in 100 held THC, weed's main drug, and 17 in 100 synthetic cannabinoids ('spice'-type drugs).")]},
 },
 "w1658_simple.json": {
  "cl_coc_honey_bees": {
   "short": [(None, "honey bees given cocaine later preferred the place where they got it, and made",
              "honey bees given cocaine later preferred the place where they got it more than dummy-treated bees, and made")],
   "how": [(3, "; earlier work by the same team found it damaged bees' movement and coordination, and the reward-like effects here showed only at very low amounts.",
            "; earlier work by the same team found it damaged bees' movement and coordination.")]},
  "cl_kra_product_contamination": {
   "short": [(None, "near Chicago held metals.", "near Chicago held measurable metals.")],
   "how": [(1, "much more potent than the leaf, not named on the label.",
            "much more potent than the leaf, not named on the label. The report says naloxone is expected to reverse an overdose of it.")]},
  "cl_gen_compulsory_treatment": {
   "how": [(3, "Before 2020, death rates rose at a similar pace in both groups; in 2020–2021 they rose faster in states with such laws,",
            "Before 2020, the yearly rise in death rates did not differ clearly between the groups; in 2020–2021 it was faster in states with such laws,")]},
 },
}

TF = {
 "w1657_simple.json": [
  ("heroin", "When callers posing as people using heroin phoned North Carolina rehabs, faith-based services allowed methadone or buprenorphine less often than others.",
   {"statement": ("faith-based services allowed methadone or buprenorphine less often than others.",
                  "a smaller share of faith-based services than of others allowed methadone or buprenorphine."),
    "why": ("That is what staff said by phone in 2023.",
            "That is what staff said by phone in 2023; most services that were not faith-based barred them too.")}),
  ("cannabis", "In vapes seized at 27 English schools, THC from cannabis turned up more often than synthetic cannabinoids.",
   {"statement": ("In vapes seized at 27 English schools, THC from cannabis turned up more often than synthetic cannabinoids.",
                  "Of the vapes seized at 27 English schools, more held THC from cannabis than synthetic cannabinoids.")}),
  ("prescription-opioids", None,
   {"_add": {"claim": "cl_opi_end_of_life_survival",
             "statement": "In a Bangkok study, the authors concluded that more morphine shortens the lives of people with advanced cancer.",
             "answer": False,
             "why": "In an extra analysis of 118 people on morphine alone, the 5 given more all died, but the authors say they may have been sicker and call it too early to conclude."}}),
 ],
 "w1658_simple.json": [
  ("cocaine", "In lab experiments, honey bees given cocaine came to prefer the place where they received it.",
   {"statement": ("In lab experiments, honey bees given cocaine came to prefer the place where they received it.",
                  "In lab experiments, honey bees given cocaine at a feeder came to prefer that place more strongly than bees given a dummy treatment.")}),
  ("kratom", "Tablets sold under the name of a different herb cannot hold an opioid made from kratom.",
   {"_whole": {"claim": "cl_kra_product_contamination",
               "statement": "In San Francisco in 2026, tablets sold as cat's claw, a different herb, held a lab-made opioid derived from kratom that was not on the label.",
               "answer": True,
               "why": "A man died after taking them, and his death was certified as toxic effects of kratom alkaloids; the seller marketed the tablets as lab tested. This is one case."}}),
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
            if f.startswith("grade."):
                dom = c["grade"]["domains"][f.split(".", 1)[1]]
                dom["note"] = rep(dom["note"], o, n, f"{cid}.{f}")
            else:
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
        if "_add" in fs:
            if any(t["statement"] == fs["_add"]["statement"] for t in d["tf"][page]): sys.exit("card already added")
            d["tf"][page].append(fs["_add"]); continue
        hits = [i for i, t in enumerate(d["tf"][page]) if t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
        if "_whole" in fs:
            d["tf"][page][hits[0]] = fs["_whole"]; continue
        for f, (o, n) in fs.items():
            d["tf"][page][hits[0]][f] = rep(d["tf"][page][hits[0]][f], o, n, f"card {page}.{f}")

for fn in ("w1657_simple.json", "w1658_simple.json"):
    for cid, L in out[H / fn]["claims"].items():
        print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words; how", len(L["how"]), "how_src", len(L["how_src"]))
    print(fn, {pg: len([t for t in ts]) for pg, ts in out[H / fn]["tf"].items()})

for p, d in out.items():
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("wrote", p.relative_to(R))
