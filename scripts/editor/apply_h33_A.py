#!/usr/bin/env python3
"""h33 editor's full read, group A (18 December 2026): apply the fixes in data/verification/v65/h33/editor-full-A.md
to the answers of writers 1501 and 1502 and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h33"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read A)"
SRC = "PMC full text (PubMed Central HTML, fetched by scripts/editor/v65_pmc.py into the h33 scratch folder), read in full"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, loc, locate, extracted, role):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE, "source_read": SRC}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

W1, W2 = INC / "v65_w1501.json", INC / "v65_w1502.json"

C = {
 "cl_xc_brain_growth_people": (W1, {
   "statement": [
     ("(editors' calculation from Table 1), there was no placebo group,",
      "(editors' calculation from Table 1), no threshold for these exploratory tests was set in advance, there was no placebo group,")],
   "plain": [
     ("a blood marker used as a sign of brain growth, did not go up;", "a blood marker used as a sign of brain growth, showed no clear rise;"),
     ("changes may come later or only in people with depression,", "changes may come later or only in people whose depression lifts,")]},
   [anchor("calder_2025", "Introduction, 1st paragraph",
           "inspired preclinical research which identified promotion of dendritogenesis, synaptogenesis, and increased neurotrophic signaling",
           "Background, as the authors summarise earlier preclinical (animal and cell) research, second-hand: for ketamine, preclinical research revealed enhanced structural and functional plasticity, particularly in the neocortex; for classic psychedelics and MDMA, preclinical research identified promotion of dendritogenesis (growth of nerve-cell branches), synaptogenesis (new synapses) and increased neurotrophic signalling as potential underlying mechanisms.",
           "qualifies")],
   "Editor's full read: plain says the blood marker showed no clear rise (not 'did not go up') and that changes may come only in people whose depression lifts (Calder, Limitations); the exploratory setting tests had no threshold set in advance (Johansen, Discussion ¶8); new anchor for the animal findings the first sentence names; lines: the short answer calls BDNF a marker taken as a sign of brain growth, a how-point names the studies compared with both a placebo and levels before the drug (placebo alone made no difference, Table 2), the but and a psilocybin card say animal studies 'report' new connections (not mice), the rate says 'no clear rise'; the ayahuasca 'false' card taken out (ayahuasca was not analysed alone and one of its two studies reported a rise, Table 1)."),
 "cl_alc_covid_methanol_iran": (W1, {
   "statement": [
     ("illegally homemade drinks from the black market, where methanol is added because it is cheap.",
      "illegally homemade drinks from the black market; citing the World Health Organization, the authors note that methanol is usually added on purpose to illicitly made drinks because it is cheap and widely available.")],
   "plain": [
     ("These are early official counts gathered in a short report, and the authors say such poisoning often goes unreported in Iran.",
      "These are early official counts gathered in a short report; an official investigation might yet find causes other than the rumour, and the authors say such poisoning often goes unreported in Iran.")]},
   [anchor("aghababaeian_2020", "Brief report, 5th paragraph",
           "Usually methanol is intentionally added to illicitly and informally produced alcoholic drinks",
           "Citing the World Health Organization (2014), the authors write that methanol is usually added on purpose to illicitly and informally produced alcoholic drinks because it is cheap and widely available on the market (a general statement, not a finding about Iran's black market).",
           "qualifies")],
   "Editor's full read: why methanol is in bootleg drinks is the WHO's general statement the authors cite, not a finding about Iran (statement; new anchor); the plain keeps the authors' hedge that the investigation might find causes other than the rumour; a card gives the 2020 window as the paper does (7 March to 8 April) and '11 times as many'."),
 "cl_nic_heated_tobacco_biomarkers": (W1, {
   "statement": [
     ("did not show detectably better markers of potential harm in the body after 90 days",
      "did not show consistently better markers of potential harm in the body after 90 days"),
     ("by one author, a tobacco-control researcher (Glantz, 2018,", "by one author (Glantz, 2018,"),
     ("a group PMI chose to show the largest reduction achievable.", "a group PMI chose to show the largest exposure reduction achievable."),
     ("the table's summary row counts 3 improved (the text and the intervals win).",
      "the table's summary row counts 3 improved and the abstract 10 of 13 with no significant difference (the text and the intervals win)."),
     ("and that IQOS heats tobacco to 350 °C.",
      "and that IQOS heats tobacco to 350 °C; he also cites independent evidence (second-hand) that IQOS impairs the working of arteries, a key risk factor for heart disease and heart attacks, as badly as a cigarette.")],
   "plain": [
     ("but the company's own studies did not show clearly healthier bodies.",
      "but the company's own studies did not show consistently better body markers of harm."),
     ("A tobacco-control researcher went through the results:", "An outside researcher went through the results:"),
     ("in the Japanese study, 4 of 13 were better with IQOS.", "in the Japanese study, 3 or 4 of 13 were better with IQOS (the paper gives both).")]},
   [anchor("glantz_2018", "Abstract, Results",
           "conventional cigarettes in 10 of 13 biomarkers of potential harm",
           "The abstract states that in Japan there were no significant differences between people using IQOS and conventional cigarettes in 10 of 13 biomarkers of potential harm (that is, 3 different), and that some of the significant differences are likely false positives; the Results text gives 4 of 13.",
           "qualifies"),
    anchor("glantz_2018", "Discussion, 4th paragraph",
           "There is already independent evidence that IQOS compromises functioning of arteries",
           "The author cites independent evidence (second-hand) that IQOS compromises the functioning of arteries, a key risk factor for heart disease and heart attacks, as badly as a cigarette; he also writes that the ultrafine particles in such aerosols cause heart and lung disease.",
           "qualifies")],
   "Editor's full read: 'did not show detectably better markers' overstated the Japanese study, where 3 or 4 of 13 were better; worded as the paper's 'not consistently' (statement, plain); the author's affiliation, not in the text read, taken out (statement, plain, a how-point); the abstract's 10 of 13 named beside the text's 4 of 13 (new anchor) and both counts given in the lines; the cited evidence that IQOS harms artery function as badly as a cigarette added (new anchor); 'exposure' reduction as the paper words it; the short answer no longer gives the study length."),
 "cl_alc_medicines_hospital_stays": (W2, {
   "statement": [
     ("leaves out private facilities, and records whether naltrexone was in the plan,",
      "leaves out private facilities, lacks the payment source for many admissions (up to nearly 60% missing for some items, the authors say), and records whether naltrexone was in the plan,")],
   "plain": [
     ("In US treatment centres, naltrexone was in the plan", "In US treatment centres that report to the states, naltrexone was in the plan")]},
   [anchor("bach_2025", "Funding (the PMC record's funding statement); Conflicts of Interest",
           "The Swedish Research Council for Health, Working Life and Welfare (FORTE)",
           "Funders listed: Karolinska Institutet, the Swedish Research Council for Health, Working Life and Welfare (FORTE) and Region Stockholm; the authors declare no conflicts of interest.",
           "qualifies"),
    anchor("qeadan_2021", "4. Discussion > Limitations, 1st paragraph",
           "primary source of payment) had a large proportion of missing responses",
           "Limit stated: some predictors, the number of days waiting for treatment and the primary source of payment, had a large share of missing responses (up to nearly 60% of all admissions), which could affect the accuracy of the naltrexone shares by these groups.",
           "qualifies")],
   "Editor's full read: the US figures cover treatment centres that report to state agencies, not all US centres (plain, a how-point); the payment-source shares rest on an item missing for up to nearly 60% of admissions (statement; new anchor); the Swedish funders the statement names get their anchor; a card stands on its own ('In a big Swedish study')."),
 "cl_alc_transplant_relapse": (W2, {
   "statement": [
     ("after leaving out two studies that transplanted people still drinking or only briefly stopped without strict selection, 14% drank again",
      "after leaving out the study that transplanted people still drinking without strict selection (Van Thiel 1995; the other such study concerned hepatitis found in the removed liver), 14% drank again"),
     ("Against people transplanted for alcohol-related cirrhosis after the usual planned wait, drinking again was not clearly more common when the two studies without strict selection were left out",
      "Against people given a planned (elective) transplant for alcohol-related cirrhosis, drinking again was not clearly more common when studies without strict selection were left out"),
     ("and about as often as people transplanted for cirrhosis", "and about as often as people given a planned transplant for cirrhosis"),
     ("and nothing beyond six months was available, which the authors say matters",
      "and no data on survival beyond six months were available (the text does not say how long drinking was followed), which the authors say matters")],
   "population": [
     ("compared in some studies with people transplanted for alcohol-related cirrhosis after the usual wait",
      "compared in some studies with people given a planned (elective) transplant for alcohol-related cirrhosis")],
   "comparator": [
     ("People transplanted for alcohol-related cirrhosis after the usual planned wait;", "People given a planned (elective) transplant for alcohol-related cirrhosis;")],
   "grade.risk_of_bias": [
     ("publication bias detected by the Egger test, and no data beyond six months.",
      "publication bias detected by the Egger test, and no survival data beyond six months.")],
   "plain": [
     ("Across all the studies, drinking again was not clearly more common than among people transplanted after the usual wait, though the numbers are small and the difference could go either way.",
      "Among carefully chosen people, drinking again was not clearly more common than among people given a planned transplant for alcohol cirrhosis, though the numbers are small and the range wide; across all the studies the difference was borderline."),
     ("against about 1 in 5 in similar people who did not get a new liver.",
      "against about 1 in 5, in two studies, of people whose hepatitis did not respond to medicine and who got no new liver."),
     ("and nothing is known here beyond six months.", "and survival is not known beyond six months.")]},
   [],
   "Editor's full read: in people with severe hepatitis only one study without strict selection was left out for the 14% (Discussion ¶2; the other was of hepatitis found in the removed liver); the comparison group is people given a planned (elective) transplant for cirrhosis, the text does not say they waited six months (statement, plain, how-points); the plain's 'could go either way' was the strictly selected comparison, not all studies (borderline, p = 0.055); the people not transplanted were non-responders to medicine, not 'similar people' (plain, a how-point, a card); 'nothing beyond six months' narrowed to survival (statement, plain, a how-point, rate)."),
 "cl_alc_hidden_in_food": (W2, {
   "statement": [
     ("the modelled average is about 1.7 times that level ('almost 2-fold' in the paper) and the high scenarios up to about 3.9 times (editors' calculations; the conclusion says they exceed it 'by far').",
      "the modelled average is about 1.7 times that level (almost twice, in the paper's words) and the high scenarios up to about 3.9 times (editors' calculations; the paper says up to four times, and that they exceed it by far).")],
   "magnitude": [
     ("Signal value 6 mg/kg: average about 1.7 times, high up to about 3.9 times (editors' calculation).",
      "Signal value 6 mg/kg: average about 1.7 times, high up to about 3.9 times (editors' calculation; the paper: almost 2-fold and up to 4-fold).")],
   "plain": [
     ("and far above it in children who eat a lot of one of these foods.", "and, in the model, far above it for a child who eats a lot of one of these foods.")]},
   [anchor("gorgus_2016", "Results and discussion > Consequences for risk assessment, 6th paragraph",
           "This is up to 4-fold higher than the",
           "The high-consumption scenarios gave 12.5 to 23.3 mg/kg body weight a day, which the authors call up to 4-fold higher than the 6.0 mg/kg 'signal' value suggested for herbal medicines by the CHMP (the same figure stands in the abstract).",
           "supports")],
   "Editor's full read: two quotations in the statement became the paper's words without quote marks, and its own 'up to 4-fold' now has an anchor; the plain keeps the high-intake figure inside the model; the short answer says most packed breads and rolls, not all (crispbread, zwieback and a packed apple pie were below the limit, Table I); a card stands on its own."),
}

LINES = {
 "w1501_simple.json": {
  "cl_xc_brain_growth_people": {
    "short": "Not clearly in people: in 29 studies (826 people), BDNF, a blood marker taken as a sign of brain growth, did not clearly rise after ketamine, LSD, psilocybin and others.",
    "but": [(None, "Animal studies do find new connections.", "Animal studies report new connections.")],
    "how": [(0, "The studies with a placebo, fewer missing results or a lower risk of bias reported smaller changes in the marker.",
                "Studies that compared with both a placebo and levels before the drug, had fewer missing results or a lower risk of bias reported smaller changes in the marker.")],
    "rate": [(None, "Many studies agree the blood marker does not rise,", "Many studies together show no clear rise in the blood marker,")]},
  "cl_nic_heated_tobacco_biomarkers": {
    "short": "Not shown. In the maker's own US study, people switched to IQOS differed clearly from people who kept smoking on just 1 of 24 markers of possible harm.",
    "how": [(1, "4 of 13 markers were better with IQOS;", "3 or 4 of 13 markers were better with IQOS (the paper gives both);"),
            (2, "56 others were higher than in a cigarette's smoke.", "56 others were higher than in a reference cigarette's smoke."),
            (3, "and the re-analysis is by one tobacco-control researcher.", "and the re-analysis is by one researcher.")]},
 },
 "w1502_simple.json": {
  "cl_alc_medicines_hospital_stays": {
    "how": [(3, "In US treatment centres, naltrexone", "In US treatment centres that report to the states, naltrexone")]},
  "cl_alc_transplant_relapse": {
    "how": [(0, "Drinking again was not clearly more common than among people transplanted for alcohol cirrhosis after the usual six-month wait,",
                "Among carefully chosen people, drinking again was not clearly more common than after a planned transplant for alcohol cirrhosis,"),
            (1, "drinking again was more common than after the usual wait.", "drinking again was more common than after a planned transplant for alcohol cirrhosis."),
            (2, "about 1 in 5 similar people who got no new liver were.", "about 1 in 5 people whose hepatitis did not respond to medicine and who got no new liver were."),
            (3, "Nothing is known past six months.", "Survival past six months is not known.")],
    "rate": [(None, "and no follow-up past six months.", "and no survival data past six months.")]},
  "cl_alc_hidden_in_food": {
    "short": "No: every apple, orange and grape juice tested from German shops held a little alcohol, and so did most packed breads and rolls, a 2016 lab study found."},
 },
}

# cards: file -> [(page, exact old statement, {field: (old, new)} or "DELETE")]
TF = {
 "w1501_simple.json": [
  ("psilocybin", "Studies in people have shown that psilocybin makes the brain grow new connections.",
   {"why": ("Mouse studies do find new connections.", "Animal studies report them.")}),
  ("dmt-ayahuasca", "Human studies show that ayahuasca makes the brain grow new connections.", "DELETE"),
  ("alcohol", "Early official figures from Iran counted about 11 times more methanol-poisoning deaths in March and April 2020 than a year before.",
   {"statement": ("about 11 times more methanol-poisoning deaths in March and April 2020 than a year before.",
                  "about 11 times as many methanol-poisoning deaths from 7 March to 8 April 2020 as in March and April 2019.")}),
 ],
 "w1502_simple.json": [
  ("alcohol", "Most people diagnosed with an alcohol problem in that Swedish study were given a medicine for it.",
   {"statement": ("Most people diagnosed with an alcohol problem in that Swedish study were given a medicine for it.",
                  "In a big Swedish study, most people diagnosed with an alcohol problem filled a prescription for a medicine for it."),
    "why": ("ever filled a prescription for one of the four approved medicines.",
            "filled a prescription for one of the four approved medicines during the study's follow-up.")}),
  ("alcohol", "People given a new liver for severe alcohol hepatitis survived no better than similar people who did not get one.",
   {"statement": ("than similar people who did not get one.", "than people whose hepatitis did not respond to medicine and who got no new liver."),
    "why": ("in two studies of similar people without one.", "in two studies of people whose hepatitis did not respond to medicine and who got none.")}),
  ("alcohol", "That German study showed that the alcohol in ordinary food harms children.",
   {"statement": ("That German study showed", "A German lab study showed")}),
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
            if isinstance(v, str):
                L[f] = v
            else:
                for i, o, n in v:
                    if i is None: L[f] = rep(L[f], o, n, f"{cid}.{f}")
                    else: L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")
        for f in ("q", "short"):
            print(cid, f, len(L[f].split()), "words")

for fn, items in TF.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for page, st, fs in items:
        hits = [t for t in d["tf"][page] if t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
        if fs == "DELETE":
            d["tf"][page].remove(hits[0]); continue
        for f, (o, n) in fs.items():
            hits[0][f] = rep(hits[0][f], o, n, f"card {page}.{f}")

for p, d in out.items():
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("wrote", p.relative_to(R))
