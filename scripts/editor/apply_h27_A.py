#!/usr/bin/env python3
"""h27 editor's full read, group A (18 December 2026): apply the fixes in data/verification/v65/h27/editor-full-A.md to six
answers (w1201: dance, catnip; w1202: octopus, mushroom; w1203: astronauts, truck drivers), their lines and their cards.
Every replacement must match exactly once (or the stated number of times), or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h27"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read, group A)"

def rep(s, old, new, where, n=1):
    if s.count(old) != n: sys.exit(f"{where}: {s.count(old)} matches (want {n}) for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, card, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

UEN = "PMC full text PMC7817105 (all sections; figures, movies and supplementary materials not read)"
EDS = "PMC full text PMC13460050 (Current Biology), all sections read as prepared text; figures, figure legends and supplementary tables not in the prepared text"

# claim id -> (file, {field: [(old, new)]}, new anchors, version override or None, changelog)
C = {
 "cl_gen_dance_pain_threshold": ("v65_w1201.json", {}, [], None,
   "Editor's full read: 'pain tolerance' replaced by 'pain threshold' in the lines and cards (the cuff test measured when pressure became uncomfortable); the rate line gives the grade's risk-of-bias reason; the mood card now says 'was shown to', since no difference was found."),
 "cl_gen_catnip_mosquito": ("v65_w1201.json", {
   "statement": [("Cats' rubbing and rolling on silver vine and catnip goes with their own opioid system and, the authors' tests suggest, leaves a mosquito repellent on their fur, in one set of laboratory experiments in cats in Japan (Uenoyama et al., 2021; an animal study).",
                  "Cats' rubbing and rolling on silver vine's main active chemical goes with their own opioid system and, the authors' tests suggest, leaves a mosquito repellent on their fur, in one set of laboratory experiments in cats in Japan (Uenoyama et al., 2021; an animal study); the opioid, transfer and mosquito tests used silver vine's chemical or leaves, not catnip, though the authors extend their reading to catnip.")],
   "plain": [("Put directly on cats' heads, the chemical halved, on average, how many mosquitoes of one kind landed there, and fewer landed on cats that had just rubbed on the leaves.",
              "Put directly on the heads of anaesthetized cats, the chemical halved, on average, how many mosquitoes of one kind landed there compared with heads wiped without it, and fewer landed on cats that had just rubbed on the leaves than on cats not given them."),
             ("These are small experiments with a few cats and one kind of mosquito, in a lab; whether",
              "These are small experiments with a few cats and one kind of mosquito, in a lab, using silver vine's chemical rather than catnip's; whether")]},
   [anchor("uenoyama_2021", "sc_uenoyama_2021", "RESULTS > Bioactivity of nepetalactol in felid and nonfelid species, 2nd paragraph",
           "Nepetalactol (silver vine) and nepetalactone (catnip) induced more prolonged face rubbing and rolling",
           "In 12 of the 18 positive responder cats, nepetalactol (silver vine) and nepetalactone (catnip) induced more prolonged face rubbing and rolling than the other iridoids tested (P = 0.0002); the authors conclude that nepetalactol is the most potent and major bioactive iridoid in silver vine leaves.",
           "supports", UEN),
    anchor("uenoyama_2021", "sc_uenoyama_2021", "DISCUSSION, 5th paragraph",
           "We propose that silver vine and catnip response provides repellency against A. albopictus",
           "The authors propose that the silver vine and catnip response gives repellency against A. albopictus by transferring nepetalactol or nepetalactone from the plants onto a cat's fur. In this study the opioid, transfer and mosquito tests used nepetalactol or silver vine leaves only (editors' note).",
           "qualifies", UEN)], None,
   "Editor's full read: the first sentence no longer extends the opioid and mosquito findings to catnip, which was not tested for them (new anchor, Discussion, 5th paragraph); the short answer, plain, two how-points and a card name what the mosquito counts are compared with; the iridoid comparison now has its anchor (Results > Bioactivity, 2nd paragraph)."),
 "cl_mdma_octopus_social": ("v65_w1202.json", {
   "plain": [("This is four animals in one lab, with no placebo comparison, scored by an observer who knew which test was which.",
              "This is four animals in one lab, always tested first without and then with the drug, with no separate placebo group, scored by an observer who knew which test was which.")]},
   [anchor("edsinger_2018", "sc_edsinger_2018", "Abstract, 1st paragraph",
           "Members of the order Octopoda are predominantly asocial and solitary",
           "The authors write that octopuses (order Octopoda) are predominantly asocial and solitary, and that studies of their behaviour indicate aggressive behaviours are suspended during mating (citing other studies).",
           "supports", EDS)], "0.2.1",
   "Editor's full read: 'no placebo comparison' replaced by the fixed order and 'no separate placebo group' (the authors call the pre-test the saline condition); 'normally solitary' now has its anchor (Abstract). Version set to 0.2.1, above the 0.2.0 already in the changelog."),
 "cl_psilo_mushroom_evolution": ("v65_w1202.json", {
   "statement": [("People play no part in the genes' history as the paper reads it (editors' reading).",
                  "The paper's account of the genes' history does not mention people (editors' reading).")],
   "plain": [("places full of insects that eat or compete with fungi.",
              "places full of insects and other small animals that eat or compete with fungi.")]},
   [], None,
   "Editor's full read: 'insects' widened back to the paper's invertebrates ('insects and other small animals') in the plain and a how-point; the editors' note on people says what the paper's account leaves out rather than stating a finding."),
 "cl_benzo_astronauts_sleeping_pills": ("v65_w1203.json", {
   "plain": [("A NASA study of 64 shuttle astronauts", "A NASA-funded study of 64 shuttle astronauts")]},
   [], None,
   "Editor's full read: 'a NASA study' in the plain, the rate line and both cards made 'NASA-funded' or 'a study of NASA astronauts' (the paper names NASA as funder, through a cooperative agreement, not as the study's author)."),
 "cl_amph_truck_drivers": ("v65_w1203.json", {
   "plain": [("amphetamine use went with night driving and long trips, and in one Australian study",
              "amphetamine use went with night driving and long trips (in one study also with younger age, higher income and drinking alcohol), and in one Australian study"),
             ("Alcohol, by contrast, went more with personal habits and health.",
              "Alcohol, by contrast, went more with personal traits and health.")]},
   [], None,
   "Editor's full read: the Thai study's authors' second reason, possible addiction, restored in a how-point and a card; the one adjusted study's higher income, younger age and alcohol added beside long trips in the plain; alcohol's links given as personal traits (the paper: individual characteristics), not habits."),
}

# lines: w file -> claim -> field -> [(old, new, count)] for strings, or {index: [(old,new)]} for "how"
LINES = {
 "w1201_simple.json": {
  "cl_gen_dance_pain_threshold": {
    "short": [("pain tolerance", "pain threshold", 1)],
    "but": [("pain tolerance is an indirect sign", "pain threshold is an indirect sign", 1)],
    "how": {2: [("raised pain tolerance", "raised pain threshold")]},
    "rate": [("One randomized study of 264 teenagers on one Brazilian island; it measured pain tolerance as a stand-in for endorphins, not endorphins themselves, and gave the sizes of change only in charts.",
              "One randomized study of 264 teenagers on one Brazilian island, with no one reported blind to the groups; it measured pain threshold as a stand-in for endorphins, not endorphins themselves.", 1)]},
  "cl_gen_catnip_mosquito": {
    "short": [("Not just. In lab cats in Japan, the silver vine chemical raised the cats' own endorphins, and on treated heads about half as many mosquitoes landed.",
               "Not just. In lab cats, silver vine's catnip-like chemical raised the cats' own endorphins, and heads wiped with it drew about half as many mosquitoes as heads without it.", 1)],
    "how": {1: [("rubbed and rolled for less time.", "rubbed and rolled for less time than after a salt-water shot the day before.")],
            2: [("on average half as many mosquitoes landed on heads treated with it,", "on average half as many mosquitoes landed on heads treated with it as on heads wiped without it,")]}}},
 "w1202_simple.json": {
  "cl_mdma_octopus_social": {
    "but": [("Four octopuses in one lab, tested before and after with no placebo comparison and scored by an observer who knew which test was which;",
             "Four octopuses in one lab, always tested first without and then with MDMA, with no separate placebo group, and scored by an observer who knew which test was which;", 1)]},
  "cl_psilo_mushroom_evolution": {
    "how": {2: [("places full of insects that eat or compete with fungi.", "places full of insects and other small animals that eat or compete with fungi.")]}}},
 "w1203_simple.json": {
  "cl_benzo_astronauts_sleeping_pills": {
    "rate": [("One NASA study that only watched astronauts;", "One NASA-funded study that only watched astronauts;", 1)]},
  "cl_amph_truck_drivers": {
    "how": {0: [("that study's authors pointed to workdays of 20 to 22 hours.", "that study's authors pointed to work hours of around 20 to 22 and possible addiction.")],
            2: [("personal habits and health", "personal traits and health")]}}},
}

# cards: w file -> [(page, claim, field, old, new)]
TF = {
 "w1201_simple.json": [
  ("general", "cl_gen_dance_pain_threshold", "statement", "raised teenagers' pain tolerance", "raised teenagers' pain threshold"),
  ("general", "cl_gen_dance_pain_threshold", "why", "each raised pain tolerance.", "each raised pain threshold."),
  ("general", "cl_gen_dance_pain_threshold", "why", "The study measured how much arm-cuff pressure people could take, an indirect sign.",
   "The study measured how hard an arm cuff had to squeeze before it felt uncomfortable, an indirect sign."),
  ("prescription-opioids", "cl_gen_dance_pain_threshold", "statement", "raised pain tolerance.", "raised pain threshold."),
  ("prescription-opioids", "cl_gen_dance_pain_threshold", "why", "Moving in step raised pain tolerance overall", "Moving in step raised pain threshold overall"),
  ("prescription-opioids", "cl_gen_dance_pain_threshold", "why", "Pain tolerance is only an indirect sign", "Pain threshold is only an indirect sign"),
  ("prescription-opioids", "cl_gen_dance_pain_threshold", "statement", "Dancing in step made teenagers happier than dancing out of step.",
   "Dancing in step was shown to make teenagers happier than doing different moves."),
  ("prescription-opioids", "cl_gen_dance_pain_threshold", "why", "What changed was pain tolerance and closeness", "What changed was pain threshold and closeness"),
  ("general", "cl_gen_catnip_mosquito", "statement", "fewer mosquitoes of one kind landed on cats that had rubbed on silver vine leaves.",
   "fewer mosquitoes of one kind landed on cats that had rubbed on silver vine leaves than on cats not given the leaves."),
  ("general", "cl_gen_catnip_mosquito", "why", "Half as many landed on heads treated with the plant's chemical,",
   "Half as many landed on heads treated with the plant's chemical as on untreated heads,")],
 "w1202_simple.json": [
  ("mdma", "cl_mdma_octopus_social", "why", "in a small study with no placebo comparison.", "in a small study with no separate placebo group.")],
 "w1203_simple.json": [
  ("benzodiazepines", "cl_benzo_astronauts_sleeping_pills", "statement", "In a NASA study, most shuttle crew members", "In a study of NASA astronauts, most shuttle crew members"),
  ("benzodiazepines", "cl_benzo_astronauts_sleeping_pills", "statement", "In a NASA study, sleeping pills gave", "In a study of NASA astronauts, sleeping pills gave"),
  ("methamphetamine", "cl_amph_truck_drivers", "why", "That study's authors pointed to workdays of 20 to 22 hours.",
   "That study's authors pointed to work hours of around 20 to 22 and possible addiction.")],
}

claims_out, lines_out = {}, {}
for cid, (fn, fields, new, vset, log) in C.items():
    d = claims_out.setdefault(fn, json.load(open(INC / fn, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs: c[f] = rep(c[f], o, n, f"{cid}.{f}")
    c["evidence"].extend(new)
    c["version"] = vset or bump(c["version"])
    c["changelog"].append({"version": c["version"], "date": DATE, "change": log})
    print(cid, c["version"], len(c["evidence"]), "anchors")

for fn, cl in LINES.items():
    d = lines_out.setdefault(fn, json.load(open(H / fn, encoding="utf-8")))
    for cid, fs in cl.items():
        L = d["claims"][cid]
        for f, v in fs.items():
            if f == "how":
                for i, pairs in v.items():
                    for o, n in pairs: L["how"][i] = rep(L["how"][i], o, n, f"{cid}.how[{i}]")
            else:
                for o, n, k in v: L[f] = rep(L[f], o, n, f"{cid}.{f}", k)
for fn, items in TF.items():
    d = lines_out.setdefault(fn, json.load(open(H / fn, encoding="utf-8")))
    for pg, cid, f, o, n in items:
        hits = [it for it in d["tf"][pg] if it["claim"] == cid and o in it[f]]
        if len(hits) != 1: sys.exit(f"tf {pg} {cid}.{f}: {len(hits)} cards hold {o[:60]!r}")
        hits[0][f] = rep(hits[0][f], o, n, f"tf {pg} {cid}.{f}")

# nothing of "pain tolerance" may remain for the dance answer
for fn, d in lines_out.items():
    if "pain tolerance" in json.dumps(d["claims"].get("cl_gen_dance_pain_threshold", {})) + json.dumps(
            [it for its in d["tf"].values() for it in its if it["claim"] == "cl_gen_dance_pain_threshold"]):
        sys.exit("pain tolerance left in the dance lines or cards")

for fn, d in claims_out.items():
    p = INC / fn; json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
for fn, d in lines_out.items():
    p = H / fn; json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("lines", fn)
