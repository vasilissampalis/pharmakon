#!/usr/bin/env python3
"""h37 editor's full read, group E (18 December 2026): apply the fixes in data/verification/v65/h37/editor-full-E.md
to the parts this batch's patches added to cl_can_medical_laws_opioid_prescriptions (hsu_2021) and
cl_can_cognition_frequent_use (ross_2020) in data/claims/cannabis.json, cl_amph_smart_drugs (bowman_2023) in
data/claims/amphetamine.json and cl_opi_swiss_prescribed_heroin (dobischok_2023) in data/claims/heroin.json, to the new
answer cl_caf_headache_pills (data/claims/_incoming/v65_w1710.json), and to their lines and myth-or-fact cards
(w1709_simple.json, w1710_simple.json). Every replacement must match exactly once, or the script stops without writing
anything. Field keys: a claim field; "grade.<domain>" a grade domain's note; "ev:<locate words>" the extracted text of the
anchor with those locate words (only to restore a hedge)."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
CL = R / "data/claims"; H = R / "data/verification/v65/h37"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read E)"
TXT = "/home/claude/v65-scratch/h37/text"


def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)


def anchor(ref, page, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": page, "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE, "source_read": src}


def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"


SRC_HSU = f"PMC full text PMC7838036 (BMJ 2021;372:m4957), all sections, tables and notes read in the prepared text {TXT}/hsu_2021/pmc.txt; supplementary tables not read"
SRC_ROSS = "PMC full text PMC7179798 (author manuscript; pmc.txt, all sections; the tables are not in the PMC text and are not used)"
SRC_DOB = f"PMC full text PMC10657756 (Subst Abuse Rehabil 2023;14:155-164), all sections, tables and back matter read in the prepared text {TXT}/dobischok_2023/pmc.txt; Figure 1 not read"
SRC_LIP = "PMC full text PMC5655397 (open access; pmc.txt, all sections and Tables 1 to 4)"

C = {
 "cl_can_medical_laws_opioid_prescriptions": (CL / "cannabis.json", {
   "statement": [
    ("The authors report similar links across all 3142 US counties and with same-year counts (supplementary tables, not read here).",
     "The authors report that supplementary analyses replicate the main findings across all 3142 US counties and show a consistent pattern with same-year store counts (supplementary tables, not read here)."),
    ("(unlicensed stores listed themselves, and deliveries were left out)",
     "(unlicensed stores appear to have listed themselves, and deliveries were left out)"),
    ("toxicology testing at death differs by place, which affects deaths counted by type of opioid;",
     "toxicology testing at death differs by place, which could affect the deaths counted by type of opioid;")],
   "ev:our measures of storefront dispensary counts should be regarded as an approximation": [
    ("unlicensed, illegal dispensaries listed themselves on Weedmaps",
     "unlicensed, illegal dispensaries appear to have listed themselves on Weedmaps")]},
   [anchor("hsu_2021", "PMC HTML", "Methods > Data collection, 1st paragraph; Results, 5th paragraph",
           "Supplemental table 5 shows a consistent pattern of associations",
           "The authors write that supplemental analyses replicate their main findings among all 3142 US counties, and that supplemental table 5 shows a consistent pattern of associations between storefront dispensaries and opioid related mortality rates when the current year's rather than the previous year's average counts are used, with similar effects for recreational dispensaries (supplemental table 6); the supplementary tables were not read.",
           "supports", SRC_HSU)],
   "Editor's full read (Hsu and Kovacs 2021 part): the supplementary analyses across all 3142 counties and with same-year counts given as the authors report them (new anchor, Methods > Data collection, 1st paragraph; Results, 5th paragraph); the authors' hedge restored that unlicensed stores 'appear to have' listed themselves (statement and anchor 14) and that toxicology differences 'could affect' deaths by type; the short answer calls the 17 in 100 the authors' rough reading; a how-point says how well cannabis works for pain has not been well established, by the store study's authors; four cards say death rates, not deaths."),
 "cl_amph_smart_drugs": (CL / "amphetamine.json", {
   "statement": [
    ("than on a dummy pill, though they worked longer. Bowman et al. (2023;",
     "than on a dummy pill, though on two of the three drugs they worked longer. Bowman et al. (2023;"),
    ("whether people could tell the pills apart was not asked;",
     "the text does not report whether people could tell the pills apart;")],
   "grade.risk_of_bias": [
    ("many outcomes, no blinding check, and no blood pressure or side-effect results in the text.",
     "many outcomes, no blinding check reported, and no blood pressure or side-effect results in the text.")]},
   [],
   "Editor's full read (Bowman et al. 2023 part): longer work was seen on methylphenidate and dextroamphetamine, not clearly on modafinil, so the opening says 'on two of the three drugs'; a blinding check is 'not reported', not 'not asked' (statement, grade note); the short answer says 'in one trial' and that the value result is an average across the three drugs; a how-point gives the first-full-bag finding with the authors' reading beside it; the rate line says the review checked none of its pooled studies for flaws; a methylphenidate card names one trial of healthy young adults."),
 "cl_opi_swiss_prescribed_heroin": (CL / "heroin.json", {
   "statement": [
    ("were charged (police recommended a charge; not a conviction), 259 times in all:",
     "were charged (the police records' category for charges recommended against a person, kept apart from charges the Crown dropped; a charge is not a conviction), 259 times in all:")]},
   [anchor("dobischok_2023", "PMC HTML", "Materials and Methods > Data and Analysis, 1st paragraph; Table 2, rows 'Charged' and 'Recommended Charge'",
           "Charged is also distinct from recommended charge, which are records where the police",
           "The primary record category is official criminal charges: records indicating that criminal charges were recommended against the accused by the criminal justice system. 'Charged' is distinct from 'suspected chargeable' (grounds exist to recommend a charge but police, complainant or victim do not pursue them) and from 'recommended charge' (police recommended charges but the Crown dropped them; 27 records for 23 participants in Table 2).",
           "qualifies", SRC_DOB)],
   "Editor's full read (Dobischok et al. 2023 part): 'charged' defined as the paper's category (charges recommended against a person, counted apart from charges the Crown dropped; not a conviction) instead of 'police recommended a charge', which is the paper's separate category of dropped charges (new anchor, Data and Analysis, 1st paragraph, and Table 2); the short answer and a heroin card name the untreated time before the trial as the comparison for the 2.6."),
 "cl_can_cognition_frequent_use": (CL / "cannabis.json", {
   "statement": [
    ("Within twin pairs, no significant links with Raven, Raven-S or WAIS scores remained overall; the one link that held in identical and non-identical pairs and with other substance use included was that each extra day a month of cannabis use at 17 went with 0.023 standard deviations lower Common EF (a general executive-function score) at 23;",
     "Within twin pairs, no significant links with Raven, Raven-S or WAIS scores were found overall; the one link that held within twin pairs, in identical and in non-identical pairs, and with other substance use included (in non-identical pairs alone it then fell short of the study's significance bar, at about the same size) was that each extra day a month of cannabis use at 17 went with 0.023 standard deviations lower Common EF (a general executive-function score) at 23, a link that was not significant across the sample or between families;"),
    ("Its limits: primarily White; only 16 and 62 people reported daily",
     "Its limits: primarily White; only 248 twins at the assessment at 17 and 466 at 23 had ever used cannabis, and only 16 and 62 people reported daily")]},
   [anchor("ross_2020", "PMC HTML (author manuscript)", "Discussion, 1st paragraph",
           "However, this effect was not significant at the phenotypic or between-family levels",
           "The authors write that only one effect, between cannabis frequency at 17 and Common EF at 23, remained significant across all within-family levels and after accounting for other substance use, but that this effect was not significant at the phenotypic or between-family levels.",
           "qualifies", SRC_ROSS),
    anchor("ross_2020", "PMC HTML (author manuscript)", "Method > Measures, Design, and Procedure > Substance Use. > Age of Initiation., 1st paragraph",
           "Only 248 participants and 466 participants endorsed ever using cannabis",
           "Only 248 participants at the adolescent assessment and 466 at the young-adult assessment reported ever using cannabis.",
           "qualifies", SRC_ROSS)],
   "Editor's full read (Ross et al. 2020 part): the one within-pair link (frequency at 17, Common EF at 23) said as the paper gives it: held within twin pairs and with other substance use included, though in non-identical pairs alone it then fell short of the significance bar, and not significant across the sample or between families (new anchor, Discussion, 1st paragraph); how many of the 856 twins had ever used cannabis added to the limits (248 and 466; new anchor, Age of Initiation, 1st paragraph); the short answer says 'no clearly lower' (non-significance is not no difference); the 'but' line says the gap may have been there before use."),
 "cl_caf_headache_pills": (CL / "_incoming/v65_w1710.json", {
   "statement": [
    ("Lipton et al., 2017, The Journal of Headache Pain)", "Lipton et al., 2017, The Journal of Headache and Pain)"),
    ("(P < .001; pooled %SPID 57.6 against 50.6, placebo 42.7)", "(P < .001; pooled from 2 of them, %SPID 57.6 against 50.6, placebo 42.7)"),
    ("dizziness (3.2%), usually mild, with no withdrawals", "dizziness (3.2%), usually mild or moderate, with no withdrawals"),
    ("a meta-analysis found more nervousness and dizziness with caffeine added (relative risk 1.60).",
     "a meta-analysis found more nervousness and dizziness with caffeine added (relative risk 1.60). The authors think the abdominal pain probably came from the aspirin or ibuprofen, and the nervousness, nausea and dizziness most likely from the caffeine."),
    ("(see the answers on caffeine withdrawal headache); evidence on caffeine combinations",
     "(see the answers on caffeine withdrawal headache); they also cite an uncontrolled, clinic-based study suggesting that stopping caffeine can make acute migraine treatment work better; evidence on caffeine combinations")],
   "plain": [
    ("each in a few people in 100, and one analysis the review cites found nervousness and dizziness more common with caffeine added.",
     "each in a few people in 100 and usually mild or moderate; the authors think the nervousness, nausea and dizziness most likely came from the caffeine, and one analysis they cite found nervousness and dizziness more common with caffeine added.")]},
   [anchor("lipton_2017", "PMC HTML", "Discussion, 1st paragraph",
           "abdominal pain was probably due to the presence of NSAIDs",
           "The authors write that the incidence of side effects in these studies was low, that abdominal pain was probably due to the NSAIDs (aspirin or ibuprofen), while nervousness, nausea and dizziness were most likely related to caffeine, and that none of these side effects was severe or unexpected.",
           "qualifies", SRC_LIP),
    anchor("lipton_2017", "PMC HTML", "Discussion, 2nd paragraph",
           "results from an uncontrolled, clinic-based study suggest that discontinuing caffeine consumption",
           "The authors write, citing an uncontrolled, clinic-based study, that its results suggest discontinuing caffeine consumption can improve the efficacy of acute migraine treatment.",
           "qualifies", SRC_LIP)],
   "Editor's full read: the journal named as The Journal of Headache and Pain; the %SPID figures pooled from 2 of the 4 crossover studies; side effects 'usually mild or moderate', not 'usually mild' (statement, plain, a how-point); the authors' reading that nervousness, nausea and dizziness most likely came from the caffeine added (new anchor, Discussion, 1st paragraph); the uncontrolled clinic study suggesting that stopping caffeine can make acute migraine treatment work better added (new anchor, Discussion, 2nd paragraph); caffeine alone beat a dummy pill on some measures, not 'on one measure'; the 'but' line names caffeine pills used to excess, as the authors do."),
}

LINES = {
 "w1709_simple.json": {
  "cl_can_medical_laws_opioid_prescriptions": {
   "short": [(None, "by the authors' reading about 17 in 100 lower", "by the authors' rough reading about 17 in 100 lower")],
   "how": [(3, "The authors write that cannabis for pain has not been well established,",
            "The store study's authors write that how well cannabis works for pain has not been well established,")]},
  "cl_amph_smart_drugs": {
   "short": [(None, "Not on a hard puzzle: 40 healthy young adults reached answers worth less on average across Ritalin, dextroamphetamine and modafinil (each taken separately) than on a dummy pill.",
              "Not on a hard puzzle, in one trial: 40 healthy young adults reached answers worth less, on average across Ritalin, dextroamphetamine and modafinil, than on a dummy pill.")],
   "how": [(1, "the authors read people's first full answers as less systematic.",
            "the first full bag people packed matched the best answer less, which the authors read as a less systematic, more random approach.")],
   "rate": [(None, "but some pooled studies were not checked for flaws,", "but the review did not check its pooled studies for flaws,")]},
  "cl_opi_swiss_prescribed_heroin": {
   "short": [(None, "Not in these records: in Vancouver, charges against people were about 2.6 times as frequent before they got injectable heroin or hydromorphone as while they were on it.",
              "Not in these records: in Vancouver, charges came about 2.6 times as often in untreated time before people joined a trial as during treatment with injectable heroin or hydromorphone.")],
   "how": [(0, "were charged (police recommended a charge; not a conviction).", "were charged (a formal charge, not a conviction).")]},
 },
 "w1710_simple.json": {
  "cl_caf_headache_pills": {
   "but": [(None, "The gain is small, and the review's authors warn that using headache pills to excess, caffeine ones included, can raise the risk of more headaches.",
            "The gain is small, and the review's authors warn that caffeine headache pills used to excess can put people at risk of medication overuse headache and of headaches turning chronic.")],
   "how": [(1, "Caffeine on its own eased pain a little more than a dummy pill on one measure, but scored lower than the painkillers did.",
            "Caffeine on its own beat a dummy pill on some measures but not on how soon half the pain went, and did less than the painkillers."),
           (2, "usually mild; one analysis the review cites found nervousness and dizziness more common with caffeine added.",
            "usually mild or moderate; the authors think the nervousness, nausea and dizziness most likely came from the caffeine, and one analysis they cite found nervousness and dizziness more common with caffeine added.")]},
  "cl_can_cognition_frequent_use": {
   "short": [(None, "Not clearly: people who use weed often score slightly lower on tests, but in 856 US twins, more use mostly did not go with lower scores than their own twin.",
              "Not clearly: people who use weed often score slightly lower on tests, but among 856 US twins, those who used more mostly scored no clearly lower than their twin.")],
   "but": [(None, "on tests of focus and mental control, which may have been there before use.",
            "on tests of focus and mental control, a gap that may have been there before use.")]},
 },
}

TF = {
 "w1709_simple.json": [
  ("cannabis", "In US counties, more legal cannabis stores went with more opioid deaths.",
   {"why": ("more cannabis stores went with fewer opioid deaths.", "more cannabis stores went with lower opioid death rates.")}),
  ("fentanyl-and-analogues", "The link between more cannabis stores and fewer opioid deaths was strongest for fentanyl-type opioids.",
   {"statement": ("more cannabis stores and fewer opioid deaths was", "more cannabis stores and lower opioid death rates was")}),
  ("fentanyl-and-analogues", "Recreational cannabis stores showed no link with fentanyl-type opioid deaths in US counties.",
   {"why": ("went with fewer deaths from fentanyl-type opioids.", "went with lower death rates from fentanyl-type opioids.")}),
  ("heroin", "In US counties, more recreational cannabis stores went clearly with fewer heroin deaths.",
   {"why": ("though more medical stores went with fewer.", "though more medical stores went with lower heroin death rates.")}),
  ("heroin", "People given prescribed injectable heroin or hydromorphone in Vancouver were charged with crimes more often while on it than before treatment.",
   {"why": ("Charges came at about 2.6 times the rate before treatment as during it.",
            "Charges came at about 2.6 times the rate in untreated time before the trial as during treatment.")}),
  ("methylphenidate", "On methylphenidate (Ritalin), healthy volunteers spent longer on a hard puzzle, but each move gained less.",
   {"statement": ("On methylphenidate (Ritalin), healthy volunteers spent longer on a hard puzzle,",
                  "In one trial, healthy young adults on methylphenidate (Ritalin) spent longer on a hard puzzle,")}),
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
            elif f.startswith("ev:"):
                ev = [e for e in c["evidence"] if e.get("locate") == f[3:]]
                if len(ev) != 1: sys.exit(f"{cid}: {len(ev)} anchors with locate {f[3:]!r}")
                ev[0]["extracted"] = rep(ev[0]["extracted"], o, n, f"{cid}.{f}")
            else:
                c[f] = rep(c[f], o, n, f"{cid}.{f}")
    for a in new:
        if any(e.get("locate") == a["locate"] for e in c["evidence"]): sys.exit(f"{cid}: anchor already added")
    c["evidence"].extend(new)
    # as scripts/claim_patch.py: a new anchor not yet checked moves an ai-anchored claim back down the ladder (METHODS §12)
    if new and c.get("verification", {}).get("status") in ("ai-anchored", "anchor-verified"):
        c["verification"]["status"] = "metadata-verified"
        log += " Verification status back to metadata-verified until the new anchors are checked."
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

for fn in ("w1709_simple.json", "w1710_simple.json"):
    for cid, L in out[H / fn]["claims"].items():
        print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words; how", len(L["how"]), "how_src", len(L["how_src"]))

for p, d in out.items():
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("wrote", p.relative_to(R))
