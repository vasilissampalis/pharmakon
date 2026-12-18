#!/usr/bin/env python3
"""h33 editor's full read, group D (18 December 2026): apply the fixes in data/verification/v65/h33/editor-full-D.md
to the answers of writers 1507 and 1508 and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h33"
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

SRC_WIL = "PMC full text PMC8872717 (all sections; supplementary datasets not read)"
W7, W8 = INC / "v65_w1507.json", INC / "v65_w1508.json"

C = {
 "cl_inh_low_aromatic_fuel": (W7, {
   "statement": [
     ("in the 40 communities with age data, heavy sniffers", "in 40 of the communities (the paper's table of ages and frequency), heavy sniffers"),
     ("numbers the authors call too small to interpret with confidence.", "numbers so small that the authors call for caution in reading them."),
     ("and they reported heavy alcohol use or major concern less often (6 of 18 against 15 of 23;",
      "and fewer of them reported heavy alcohol use or major concern (6 of 18 against 15 of 23;"),
     ("in the sources the paper cites, sniffing is linked to sudden death and to damage to the brain, kidneys, liver, heart and lungs,",
      "in the sources the paper cites, sniffing fumes (volatile substances) is linked to sudden death, to problems with learning and memory, and to damage to the kidneys, liver, heart and lungs,")],
   "population": [
     ("15 of them (in the Northern Territory, South Australia, Western Australia and far north Queensland) with comparable counts from 2005–06",
      "17 of them with comparable counts from 2005–06, 15 of which (in the Northern Territory, South Australia, Western Australia and far north Queensland) stocked LAF throughout")],
   "plain": [
     ("Some people said young people moved to cannabis or alcohol instead, but cannabis use had been rising before the fall in sniffing,",
      "In some communities, people said the fall in sniffing seemed to bring more cannabis, alcohol or other drug use, but in many communities cannabis use had been rising before sniffing fell,")]},
   [], "Editor's full read: the plain keeps the paper's 'in many communities' and no longer says young people moved to other drugs (the paper reports only that the fall seemed to bring more use); the harms cited second-hand are those of volatile substances in general, worded as the paper words them (problems with learning and memory, not 'brain damage'); fewer communities reported heavy alcohol use, not 'less often'; the 5–9 count worded as the authors' call for caution; 40 communities no longer said to be those 'with age data' (the paper does not say why 40); population: 17 communities had long-term counts, 15 of them with the fuel throughout."),
 "cl_gen_river_pollution": (W7, {
   "statement": [
     ("and cotinine (described as a breakdown product of a stimulant and lifestyle compound; it is formed from nicotine) were the four found on every continent, Antarctica included,",
      "and cotinine (which the paper describes as a breakdown product of a stimulant and lifestyle compound) were the four found on every continent, Antarctica included (where 2 sites were sampled),"),
     ("sites chosen by local collaborators along rivers through towns and cities", "sites chosen by local collaborators along rivers through populated areas (villages, towns and cities)")],
   "plain": [
     ("found medicines in the water in every place it looked except two:", "found medicines or everyday drugs in the water in every area it sampled except two:"),
     ("Caffeine, nicotine, paracetamol and a breakdown product of nicotine turned up on every continent, even Antarctica.",
      "Caffeine, nicotine, paracetamol and cotinine, a breakdown product of a stimulant, turned up on every continent, even Antarctica, where only 2 spots were sampled."),
     ("the spots were chosen near towns and cities,", "the spots were chosen along rivers through villages, towns and cities,")]},
   [anchor("wilkinson_2022", "Results and Discussion > Global Reach, 1st paragraph", "Antarctica (2 sampling sites)",
           "The sampling included 24 countries in Africa (227 sampling sites), Antarctica (2 sampling sites), 24 in Asia (234), 37 in Europe (344), 6 in North America (118), 3 in Oceania (35) and 9 in South America (92).",
           "qualifies", SRC_WIL),
    anchor("wilkinson_2022", "Results and Discussion > Pharmaceutical Detection Frequencies and Concentrations, 5th paragraph",
           "The highest concentration for any API was 227 µg/L for paracetamol",
           "The highest concentration for any compound was 227 µg/L, for paracetamol, at a sampling site on the Rio Seke (a small and heavily polluted river) in La Paz, Bolivia, where the local sampling team noted evidence of septic tank exhauster and rubbish dumping upstream.",
           "supports", SRC_WIL)],
   "Editor's full read: the paper does not say which compound cotinine comes from, so 'a breakdown product of nicotine' is worded as the paper words it (statement, plain, a how-point); Antarctica had only 2 sampling sites, now said beside 'found on every continent' (statement, plain, a how-point, a card; new anchor); 'every place it looked' read as every site, now every area sampled (plain); sites were along rivers through villages, towns and cities (statement, plain, a how-point); the highest single level in the magnitude gets its anchor; a card's 'found everywhere' is now 'on every continent', and it no longer calls the 14 medicines 'prescription' medicines, which the paper does not; the but line says each site was sampled on one occasion (in duplicate), not 'one sample'."),
 "cl_alc_minimum_unit_pricing": (W7, {
   "statement": [
     ("(by 17.5% to 33.6%, each interval excluding no change), where, as the paper cites, alcohol-specific death rates are more than five times those of the least deprived;",
      "(by 17.5% to 33.6%, each interval excluding no change; the paper cites that alcohol-specific death rates are over five times higher in the most than in the least deprived areas);"),
     ("and most in people aged 65 and older (26.7%).", "and more in people aged 65 and older (26.7%) than in those aged 35 to 64 (10.0%; ages 16 to 34 not estimated)."),
     ("the hospital result changed with the choice of comparison (from −6.0% to +2.9%).",
      "the hospital result varied across the sensitivity analyses (from −6.0% to +2.9%), more so with the choice of comparison group."),
     ("which the authors say adds uncertainty, mostly for hospital stays;", "which the authors say adds uncertainty to the hospital results;")],
   "plain": [
     ("The biggest falls were in the most deprived 40% of areas, where alcohol deaths are far higher.",
      "The biggest falls were in the most deprived 40% of areas; alcohol deaths run over five times as high in the most deprived areas as in the least."),
     ("and it did not measure whether the price strained poorer people's budgets.",
      "and it did not measure whether the price strained poorer people's budgets, though another study it cites suggests some people may have spent less on food.")]},
   [], "Editor's full read: the 'over five times' gap is between the most and the least deprived areas, not the four most deprived tenths (statement, plain); the −6.0% hospital estimate came from a change of model, not of comparison group; the authors say the pandemic adds uncertainty to the hospital results; ages 16 to 34 were not estimated; the cited sign that some people spent less on food, which bears on the question about poorer drinkers, now stands in the plain and the but line; a card no longer calls the comparison 'England's trend'."),
 "cl_nic_varenicline_mood": (W8, {
   "statement": [
     ("people given varenicline did not detectably more often have suicide or suicide attempts", "people given varenicline were not detectably more likely to have suicide or suicide attempts"),
     ("'Not detectably more often' is not proof of no risk", "'Not detectably more likely' is not proof of no risk"),
     ("and the US FDA has required a boxed warning since 2009,", "and, at the time of this 2015 paper, the US FDA had required a boxed warning since 2009,"),
     ("smoking status, presence of psychiatric illness,", "smoking status (tested for depression only), presence of psychiatric illness,")]},
   [], "Editor's full read: the trials count people with each event, so 'not detectably more likely', not 'more often' (statement, short answer, a card); the US boxed warning is dated to the paper ('at the time of this 2015 paper'), since the paper cannot speak for today; smoking status was tested for depression only."),
 "cl_benzo_zdrugs_sleep_gain": (W8, {
   "statement": [
     ("tolerance, addiction and excess mortality. Certainty", "tolerance, addiction and excess mortality, with no significant difference from benzodiazepines. Certainty")],
   "plain": [
     ("part of that is the dummy pill's own effect and part is people getting better on their own.",
      "that may include the dummy pill's own effect and people getting better on their own, which these trials could not separate."),
     ("memory problems, falls, road crashes, tolerance and addiction.",
      "memory problems, falls, road crashes, tolerance, addiction and more deaths, with no clear difference from benzodiazepines.")]},
   [], "Editor's full read: the harms the paper cites second-hand include excess mortality and, in its words, 'no significant difference from benzodiazepines' (statement, plain, a how-point); the parts of the placebo response are what it may include, since the trials had no untreated group to separate them (plain)."),
}

LINES = {
 "w1507_simple.json": {
  "cl_gen_river_pollution": {
    "but": "Levels were compared with laboratory safety limits, from a single sampling of each site; harm to fish, other wildlife or people was not measured.",
    "how": [(0, "Caffeine, nicotine, paracetamol and a breakdown product of nicotine were found on every continent, even Antarctica.",
                "Caffeine, nicotine, paracetamol and cotinine, a breakdown product of a stimulant, were found on every continent, even Antarctica (2 sites sampled there)."),
            (3, "Sites were chosen near towns and cities", "Sites were chosen along rivers through villages, towns and cities")]},
  "cl_alc_minimum_unit_pricing": {
    "but": "Hospital stays for alcohol dependence rose, short-term harms like poisoning may have risen, and another study it cites suggests some people may have spent less on food."},
 },
 "w1508_simple.json": {
  "cl_nic_varenicline_mood": {
    "short": "Not in the trials. Across 39 trials with about 10,800 people, those given varenicline were not detectably more likely to be depressed or suicidal than those given dummy pills."},
  "cl_benzo_zdrugs_sleep_gain": {
    "how": [(3, "memory problems, falls, road crashes, tolerance and addiction.", "memory problems, falls, road crashes, tolerance, addiction and more deaths.")]},
 },
}

TF = {
 "w1507_simple.json": [
  ("nicotine", "Of 61 substances tested in rivers worldwide, everyday ones like nicotine and caffeine, not prescription medicines, were the ones found on every continent.",
   {"why": ("were found everywhere, Antarctica included. Prescription medicines such as several antidepressants",
            "were found on every continent, Antarctica included, where only 2 sites were sampled. Medicines such as several antidepressants")}),
  ("alcohol", "Scotland's minimum alcohol price made no measurable difference to deaths caused only by alcohol.",
   {"why": ("Such deaths fell 13.4% compared with England's trend,", "Such deaths were 13.4% lower than expected, with England as the comparison,")}),
 ],
 "w1508_simple.json": [
  ("nicotine", "In a review that pooled trials of the quit-smoking pill varenicline, people on it were clearly more often depressed than people on dummy pills.",
   {"statement": ("were clearly more often depressed", "were clearly more likely to be depressed")}),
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
            else:
                for i, o, n in v:
                    L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")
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
