#!/usr/bin/env python3
"""h35 editor's full read, group D (18 December 2026): apply the fixes in data/verification/v65/h35/editor-full-D.md
to five new answers (w1608: two; w1609: three), to writer 1608's patch of cl_psi_smoking (data/claims/psilocybin.json),
and to their lines and myth-or-fact cards. Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h35"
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


# claim id -> (file, {field: [(old, new)]}, new anchors, changelog)
# "grade.<domain>" edits that domain's note; "evidence.<i>.<field>" edits a field of anchor i
C = {
 "cl_mdma_ultimatum_punish": (INC / "v65_w1608.json", {
   "statement": [
    ("MDMA did not change a measure of reward sensitivity,",
     "MDMA showed no effect on a reaction-time measure of reward sensitivity,"),
    ("and also unfair offers they were told came at random from a computer (odds ratio 0.30).",
     "and also unfair offers they were told came at random from a computer (odds ratio 0.30), although the authors had predicted that neither drug would change choices in this non-social condition.")],
   "plain": [
    ("and offers they were told came from a computer too.",
     "and also, against the researchers' prediction, offers they were told came from a computer.")],
   "grade.risk_of_bias": [
    ("Participants were deceived about whose offers they saw and how they would be paid.",
     "In the psilocybin study participants were misled about how they would be paid.")]},
   [anchor("gabay_2018", "Introduction, 10th paragraph",
           "hypothesised that neither compound would alter behaviour in this condition",
           "The authors hypothesised that both psilocybin and MDMA would reduce rejection of unfair offers in the first-person condition and that MDMA would not alter rejection in the third-party condition; they included a non-social control condition in both studies and hypothesised that neither compound would alter behaviour in it.",
           "qualifies"),
    anchor("gabay_2018", "Discussion, 5th paragraph",
           "This subscale has the following items",
           "The prosocial subscale of the Social Reward Questionnaire, which rose on MDMA and went with the size of the fall in rejections, has five items: enjoying treating others fairly, feeling emotionally connected to others, keeping promises made to others, being accepted as one is, and making someone feel happy.",
           "qualifies")],
   "Editor's full read: reward sensitivity 'showed no effect' (no main effect of session), not 'did not change'; the psilocybin drop in rejections of computer offers stated beside the authors' own prediction of no change in the non-social condition (new anchor, Introduction, 10th paragraph), in the statement, plain and a how-point; the example item of the prosocial subscale anchored (new anchor, Discussion, 5th paragraph); the risk-of-bias note says only what the paper shows about deception (psilocybin study's pay); two MDMA cards say 'a small lab study'."),
 "cl_psi_control_groups": (INC / "v65_w1608.json", {
   "statement": [
    ("(an inert placebo, a very low dose of psilocybin or niacin; in one psilocybin trial a very low dose of psilocybin with the SSRI escitalopram)",
     "(an inert placebo, a low dose of psilocybin or niacin; in one psilocybin trial a low dose of psilocybin with the SSRI escitalopram)"),
    ("They conclude that psilocybin may not be as broadly effective for depression as estimated and that its acute effects may be overestimated.",
     "They conclude that psilocybin may not be as broadly effective for depression as estimated: if its trials recruited people less likely to respond to a comparison treatment, its effect in the wider group that does respond remains to be shown; if something in how its trials are run is the cause, its acute effects may be overestimated even for the people it was tested in.")],
   "exposure": [
    ("(inert placebo, very low dose of psilocybin, niacin, or very low dose of psilocybin with escitalopram)",
     "(inert placebo, low dose of psilocybin, niacin, or low dose of psilocybin with escitalopram)")],
   "plain": [
    ("2 of esketamine (a nasal spray related to ketamine)", "2 of esketamine (a form of ketamine)"),
    ("The authors suggest people can often tell they did not get psilocybin,",
     "The authors suggest it may be harder to hide who got psilocybin,")]},
   [],
   "Editor's full read: 'low dose' of psilocybin as the paper says it (not 'very low'); the authors' conclusion keeps its two 'if' branches (anchor 9) instead of stating overestimation outright; the plain and a how-point call esketamine 'a form of ketamine' (no route the paper does not give) and give the authors' blinding suggestion as 'may be harder to hide'; the short answer says 'in a review of 17 trials'; three cards name the trials reviewed instead of all trials."),
 "cl_kra_strain_colours": (INC / "v65_w1609.json", {
   "statement": [
    ("so 'no significant difference' cannot rule out real differences.",
     "so 'no significant difference' cannot rule out real differences; the authors also cite earlier analyses suggesting that different kratom strains can vary in their alkaloid content (second-hand).")],
   "plain": [
    ("and red was more often used to relax or sleep.",
     "and people who use red ranked relaxing or sleeping higher among their reasons for using it."),
    ("it found no clear difference between the colours in the four main compounds it measured.",
     "it found no clear difference between the colours in the four compounds it measured, or in total alkaloids.")]},
   [anchor("huisman_2023", "1. Introduction, 5th paragraph",
           "analytical chemistry suggest that different strains of kratom can vary in their alkaloid content",
           "The authors write, citing other studies (second-hand), that findings from analytical chemistry suggest different strains of kratom can vary in their alkaloid content, and that one study could classify kratom samples by origin, sub-origin and strain from their elemental ingredients; no research had yet tested whether products sold as different strains are reliably associated with distinct effects.",
           "qualifies")],
   "Editor's full read: 'more often used to relax or sleep' was a ranking of reasons, not how often (plain, how-point); paynantheine and speciogynine are minor alkaloids by the paper's own words, so 'four main compounds' is 'four compounds it measured' (plain, short answer, a card); the earlier analyses the authors cite finding that strains can vary in alkaloid content added to the limits (new anchor, Introduction, 5th paragraph)."),
 "cl_ghb_taper_with_ghb": (INC / "v65_w1609.json", {
   "statement": [
    ("by tapering with benzodiazepines (diazepam, a sedative medicine),",
     "by tapering with benzodiazepines (diazepam, or lorazepam when serious liver disease was present, given according to blood pressure and heart rate),"),
    ("Craving fell in both groups and did not differ.",
     "Craving fell in both groups, and no difference was found between them."),
    ("while GHB was started straight away, and GHB tapering was more gradual,",
     "while GHB was given on a fixed schedule from the start, and GHB tapering was more gradual,"),
    ("and pharmaceutical GHB costs more.",
     "and pharmaceutical GHB costs more. They suggest, as a question for future research, that benzodiazepines may be enough for people who use relatively little GHB and pharmaceutical GHB preferable for heavy use.")],
   "comparator": [
    ("Tapering with benzodiazepines, mainly diazepam, in a hospital psychiatric ward (Belgium)",
     "Tapering with benzodiazepines (diazepam, or lorazepam when serious liver disease was present) in a hospital psychiatric ward (Belgium)")],
   "grade.risk_of_bias": [
    ("outcome raters knew the treatment.", "no blinding of the people rating withdrawal is described.")],
   "evidence.3.extracted": [
    ("over the first 7 days; results did not differ when all 11 days of GHB tapering were included.",
     "compared over the usual length of benzodiazepine tapering; results did not differ when the whole of GHB tapering was included.")],
   "evidence.7.locate": [
    ("Tapering with BZDs took on average 7 days and tapering with GHB took 11 days.",
     "GHB detoxification thus seems more gradual")],
   "evidence.7.extracted": [
    ("while pharmaceutical GHB was started straight away after the last street GHB;",
     "while pharmaceutical GHB was started after the last ingestion of street GHB and continued on a fixed schedule;")]},
   [anchor("beurmanjer_2020", "Methods > Detoxification Treatment > Detoxification with Benzodiazepines, 1st paragraph",
           "Diazepam (or lorazepam when serious liver disease was present) was titrated based on vital parameters",
           "In the Belgian group, diazepam (or lorazepam when serious liver disease was present) was titrated based on vital parameters: it was given when blood pressure and/or heart rate rose, and adjusted until they fell again.",
           "qualifies")],
   "Editor's full read: no taper length in any field (anchor 4 and anchor 8 narrowed to the paper's words without the durations; anchor 8 locates on 'GHB detoxification thus seems more gradual'); GHB 'given on a fixed schedule from the start', as the paper says, not 'started straight away' (statement, anchor 8); the benzodiazepine regimen named as the paper names it, diazepam or lorazepam with liver disease, given by blood pressure and heart rate (new anchor, Methods > Detoxification with Benzodiazepines, 1st paragraph); craving 'no difference was found' (statement, a card); the authors' hypothesis on light and heavy use added; the grade note no longer says raters knew the treatment (not reported)."),
 "cl_opi_sis_house_prices": (INC / "v65_w1609.json", {
   "statement": [
    ("The authors write that these homes potentially incurred a price shock,",
     "The authors write that these homes potentially incurred a price shock after the first two sites, which include the largest site, in the densest neighbourhoods,")]},
   [],
   "Editor's full read: the paper names no drug, so the lines' heroin page is taken off (general only); the short answer says the dip is the authors' model estimate; the statement adds that the first two sites include the largest, in the densest neighbourhoods (anchor 7); the card on the third site's date replaced by a card on the main finding (dip, then a faster rise)."),
 "cl_psi_smoking": (R / "data/claims/psilocybin.json", {
   "statement": [
    ("In adults who smoked daily, had tried to quit before and still wanted to,",
     "In adults who smoked daily, had tried to quit more than once and still wanted to,")]},
   [],
   "Editor's full read of writer 1608's patch (Johnson 2026): eligibility 'had tried to quit more than once' (more than one earlier failed attempt); the short answer names the counselling both groups had; the psilocybin card says how many stayed off cigarettes, not how often, with the same counselling; the nicotine card stands alone ('a small trial of psilocybin for quitting smoking')."),
}

LINES = {
 "w1608_simple.json": {
  "cl_mdma_ultimatum_punish": {"how": [(2, "including offers they were told came at random from a computer.",
                                        "including offers they were told came at random from a computer, which the researchers had predicted would not change.")]},
  "cl_psi_control_groups": {"short": [(None, "Maybe not: across 17 trials,", "Maybe not: in a review of 17 trials,")],
                            "how": [(0, "esketamine (a nasal spray related to ketamine)", "esketamine (a form of ketamine)")]},
  "cl_psi_smoking": {"short": [(None, "Maybe: in a small trial, 41 in 100 smokers",
                                "Maybe: in a small trial with counselling for all, 41 in 100 smokers")]},
 },
 "w1609_simple.json": {
  "cl_kra_strain_colours": {"short": [(None, "no clear difference in four main compounds across", "no clear difference in four compounds it measured across")],
                            "how": [(0, "red was more often used to relax or sleep.",
                                     "people who use red ranked relaxing or sleeping higher among their reasons.")]},
  "cl_opi_sis_house_prices": {"short": [(None, "In Montreal, prices of homes sold", "In Montreal, by the authors' models, prices of homes sold")],
                              "pages": ["general"]},
 },
}

TF = {
 "w1608_simple.json": [
  ("mdma", "In a lab study, men on MDMA turned down unfair money offers made to them less often than on a dummy pill.",
   {"statement": ("In a lab study,", "In a small lab study,")}),
  ("mdma", "In the lab study, men on MDMA clearly turned down unfair offers less often even when deciding for someone else.",
   {"statement": ("In the lab study,", "In a small lab study,")}),
  ("psilocybin", "In a small trial, smokers given one psilocybin session more often stayed off cigarettes for 6 months than smokers on nicotine patches.",
   {"statement": ("In a small trial, smokers given one psilocybin session more often stayed off cigarettes for 6 months than smokers on nicotine patches.",
                  "In a small trial, more smokers given one psilocybin session stayed off cigarettes for 6 months than smokers given nicotine patches."),
    "why": ("Everyone knew which treatment they got.", "Both groups had the same counselling, and everyone knew which treatment they got.")}),
  ("psilocybin", "In psilocybin depression trials, comparison groups improved less than comparison groups in SSRI trials.",
   {"statement": ("In psilocybin depression trials, comparison groups improved less than comparison groups in SSRI trials.",
                  "In four psilocybin depression trials, comparison groups improved less than those in SSRI trials.")}),
  ("psilocybin", "In trials, people given psilocybin improved far more than people given SSRI antidepressants in theirs.",
   {"statement": ("In trials,", "In depression trials reviewed together,")}),
  ("nicotine", "The psilocybin trial compared it with the strongest quit-smoking medicines.",
   {"statement": ("The psilocybin trial compared it", "A small trial of psilocybin for quitting smoking compared it")}),
  ("ketamine", "Comparison groups in esketamine trials improved as little as those in psilocybin trials.",
   {"statement": ("Comparison groups in esketamine trials", "In a review of depression trials, comparison groups in esketamine trials")}),
 ],
 "w1609_simple.json": [
  ("kratom", "Lab tests of one shop's red, green and white kratom found clear differences between the colours in their main compounds.",
   {"statement": ("in their main compounds.", "in the compounds measured."),
    "why": ("in four main compounds across six products,", "in four compounds it measured, or in total alkaloids, across six products,")}),
  ("ghb-gbl", "In a study of inpatient detox, people taken off GHB with medical GHB reported stronger craving than people given benzodiazepines.",
   {"why": ("Craving did not differ between the two groups.", "No difference in craving was found between the two groups.")}),
  ("general", "In a Montreal study, the third supervised consumption site, opened in November 2017, was followed by no clear dip in nearby home prices.",
   {"_whole": {"claim": "cl_opi_sis_house_prices",
               "statement": "In a Montreal study, home prices near new supervised consumption sites kept falling month after month once the sites opened.",
               "answer": False,
               "why": "By the study's models, homes sold within 200 metres dipped about 10% after the first two sites opened, then rose faster each month than before. It was one city with no comparison neighbourhoods."}}),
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
            elif f.startswith("evidence."):
                _, i, k = f.split("."); e = c["evidence"][int(i)]
                e[k] = rep(e[k], o, n, f"{cid}.{f}")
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
            if f == "pages":
                L[f] = v; continue
            for i, o, n in v:
                if i is None: L[f] = rep(L[f], o, n, f"{cid}.{f}")
                else: L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")

for fn, items in TF.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for page, st, fs in items:
        hits = [i for i, t in enumerate(d["tf"][page]) if t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
        if "_whole" in fs:
            d["tf"][page][hits[0]] = fs["_whole"]; continue
        for f, (o, n) in fs.items():
            d["tf"][page][hits[0]][f] = rep(d["tf"][page][hits[0]][f], o, n, f"card {page}.{f}")

for fn in ("w1608_simple.json", "w1609_simple.json"):
    for cid, L in out[H / fn]["claims"].items():
        print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words; how", len(L["how"]), "how_src", len(L["how_src"]))

for p, d in out.items():
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("wrote", p.relative_to(R))
