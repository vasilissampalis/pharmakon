#!/usr/bin/env python3
"""h35 editor's full read, group C (18 December 2026): apply the fixes in data/verification/v65/h35/editor-full-C.md
to the answers of writers 1606 and 1607, to the parts of cl_can_fentanyl_laced (andersano_2026) and
cl_n2o_nerve_damage (dawudi_2024) that their patches added, and to their lines and myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h35"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read C)"
SRC = "PMC full text (PubMed Central HTML, in the h35 scratch folder as pmc.txt), read in full"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, loc, locate, extracted, role):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE, "source_read": SRC}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

W6, W7 = INC / "v65_w1606.json", INC / "v65_w1607.json"
CAN, N2O = R / "data/claims/cannabis.json", R / "data/claims/nitrous-oxide.json"

# claim id -> (file, {field: [(old, new)]}, new anchors, {anchor index: [(old, new)]} for extracted, changelog)
C = {
 "cl_opi_pharmacy_chain_dispensing": (W6, {
   "statement": [
     ("to six of its Florida pharmacies, about 16 to 30 times as much (editors' calculation, reading the range as per pharmacy), and at least 43",
      "to six of its Florida pharmacies (the text does not say whether per pharmacy or for the six together), and at least 43"),
     ("tried to cap one store's orders, but the cap was not enforced.",
      "tried to cap one store's orders, but the cap was not enforced. The authors write that the DEA found in 2012 that the Florida centre lacked adequate systems to detect and deter suspicious orders, after this had led to some stores receiving as much oxycodone in a month as most stores received in a year.")],
   "magnitude": [
     ("six Florida Walgreens pharmacies 1.19 to 2.21 million, about 16 to 30 times as much (editors' calculation, per pharmacy).",
      "six Florida Walgreens pharmacies 1.19 to 2.21 million (per pharmacy or together, not stated); at least 43 Florida Walgreens pharmacies over 500,000 each. Some stores received in a month what most stores received in a year (the authors, Discussion).")],
   "plain": [
     ("In 2011 the chain's Florida warehouse supplied six of its stores with about 16 to 30 times the oxycodone an average US pharmacy bought (our calculation), after a police chief had written about more than 120 arrests, and the DEA later suspended its licence to ship such drugs.",
      "The chain's Florida warehouse kept shipping large oxycodone orders after a police chief had written about more than 120 arrests; the authors write that some stores got as much oxycodone in a month as most stores got in a year, and in 2012 the DEA suspended the warehouse's licence to ship such drugs.")]},
   [anchor("chiu_2023", "Discussion, 2nd paragraph",
           "the same quantities of oxycodone in a month than most stores received in a year",
           "The authors write that at the Florida distribution center there were inadequate monitoring systems to detect and deter suspicious orders, which the DEA discovered in 2012, after it had led to some individual store locations receiving the same quantities of oxycodone in a month as most stores received in a year.",
           "supports")],
   {},
   "Editor's full read: the '16 to 30 times' (our calculation, reading the 1.19 to 2.21 million as per pharmacy) taken out of the statement, magnitude, plain and short answer, since the text does not say whether the range is per pharmacy or for the six together; in its place the authors' own words, some stores receiving in a month what most stores received in a year (Discussion ¶2, new anchor); the suspension dated 2012 in the plain."),
 "cl_gen_full_moon_overdose": (W6, {
   "statement": [
     ("were as common as the lunar calendar predicts:", "were about as common as the lunar calendar predicts:"),
     ("no count of people refused intensive care;",
      "no count of people refused intensive care; no information on other complications such as muscle breakdown (rhabdomyolysis);")]},
   [], {},
   "Editor's full read: 'about as common' as the calendar predicts (17.3 against 17.9 in 100, not significant), not 'as common'; a limit the authors name added (no information on other complications such as rhabdomyolysis; Strengths and limitations ¶1, anchor 10); short answer: 'about their expected share'."),
 "cl_alc_witness_misinformation": (W7, {
   "plain": [
     ("shielded the memory of the film from what came after, a reading they call tentative.",
      "shielded the memory of the film from what came after; that it was the alcohol itself, not expecting it, they call a tentative reading."),
     ("real witnesses often drink more, and whether it lasts longer is not known.",
      "the authors note that real witnesses are more likely to have higher alcohol levels, and whether the effect lasts longer is not known.")]},
   [], {},
   "Editor's full read: in the plain, 'tentative' belongs to the authors' reading that alcohol itself, not expecting it, did this (Discussion ¶3), not to the retrograde-facilitation explanation; 'real witnesses often drink more' became the authors' words, higher alcohol levels more likely in the real world (Discussion ¶9; plain and rate); the studies of drinking while seeing an event are the ones the paper cites (but, card)."),
 "cl_meth_street_purity": (W7, {
   "statement": [
     ("only some samples had amounts measured.",
      "only some samples had amounts measured, and purity is given as the salt form, converted from the measured base, with samples of 85% base or more counted as pure and those below the measurable limit as 0.1%.")],
   "magnitude": [
     ("purity mean 78.2% by mass (SD 24.0;",
      "purity mean 78.2% by mass as hydrochloride, samples of 85% base or more counted as 100% (SD 24.0;")],
   "plain": [
     ("Is street meth cut with all sorts of other stuff? In Los Angeles, mostly not.",
      "Is street meth cut with all sorts of other stuff? In one Los Angeles drug checking program, mostly not.")]},
   [anchor("koncsol_2026", "Methods > Laboratory-based confirmatory analysis, 3rd paragraph",
           "any samples ≥ 85% mass fraction methamphetamine freebase were treated as pure",
           "Methamphetamine concentrations reported as freebase were converted to methamphetamine hydrochloride (factor about 1.24); as a result, samples at 85% mass fraction freebase or more were treated as pure and imputed as 100%, and samples below the limit of quantitation were imputed as 0.1% to calculate descriptive statistics.",
           "qualifies")],
   {},
   "Editor's full read: the purity figures rest on a conversion from base to salt with samples of 85% base or more counted as pure and those below the limit as 0.1% (Methods, Laboratory-based confirmatory analysis ¶3, new anchor), added to the limits and magnitude; the plain names the one drug checking program, not Los Angeles as a whole; short answer cut to 30 words; a how-point says the fentanyl and heroin shares come from the few samples measured."),
 "cl_can_fentanyl_laced": (CAN, {
   "statement": [
     ("occurred together in about 0.2 in 100 samples (second-hand). Limits:",
      "occurred together in about 0.2 in 100 samples (second-hand), and note that a 2021 study in Connecticut found fentanyl in illicit cannabis as a standalone case of unintentional contamination (second-hand). Limits:")],
   "plain": [
     ("so the link rests on what the men said.",
      "so the link rests on what the men said. The lab study's authors cite a 2021 Connecticut study that found fentanyl in illicit cannabis once, as accidental contamination.")]},
   [anchor("andersano_2026", "RESULT AND DISCUSSION > Detections of illicit drugs in seized cannabis samples, 1st paragraph",
           "This is consistent with a 2021 study in Connecticut that found fentanyl in illicit cannabis",
           "The authors write that finding no fentanyl in any of the 118 samples is consistent with a 2021 study in Connecticut that found fentanyl in illicit cannabis as a standalone case of unintentional contamination (second-hand).",
           "qualifies")],
   {},
   "Editor's full read (h35, group C; andersano_2026 part only): the 2021 Connecticut study the authors cite, which found fentanyl in illicit cannabis as a standalone case of unintentional contamination, added to the statement and plain as second-hand (new anchor, Detections ¶1); a cocaine card now judges what the researchers concluded, not the cocaine's origin as a fact."),
 "cl_n2o_nerve_damage": (N2O, {
   "statement": [
     ("72% had weakness and 84% trouble walking, 42 of 128",
      "72% had weakness, 84% trouble walking and 19% (33 of 176) trouble controlling bladder or bowel (sphincter dysfunction), 42 of 128"),
     ("whose arrival on the market around 2018 the authors link to the rise,",
      "whose arrival on the market around 2018 coincided with the rise and, the authors suggest, could be another factor in it,")],
   "plain": [
     ("Hospitals across the Greater Paris area counted every adult they treated for severe",
      "Hospitals across the Greater Paris area (78 of 81 units asked) reported every adult they had treated for severe"),
     ("about three times as common as Guillain–Barré syndrome, a similar nerve disease.",
      "about three times as common (our calculation) as Guillain–Barré syndrome, a similar nerve disease."),
     ("a third of those with data were badly disabled, and of the 64",
      "a third of those with data were badly disabled, about 1 in 5 had trouble controlling bladder or bowel, and of the 64")]},
   [anchor("dawudi_2024", "Table 1, row 'Sphincter dysfunction'",
           "Sphincter dysfunction | 33/176 (19%)",
           "Table 1: sphincter dysfunction in 33 of 176 patients with data (19%).",
           "supports")],
   {"dawudi_2024:Discussion, 9th paragraph": [
     ("the authors link the rise in use and complications, from around 2018, with large canisters (carboys) coming onto the market,",
      "the authors write that the rise in use and complications, from around 2018, coincided with large canisters (carboys) coming onto the market, whose ease of use may have facilitated higher consumption and could be another factor in the rise,")]},
   "Editor's full read (h35, group C; dawudi_2024 part only; verification back to metadata-verified until the new anchor is checked): a harm the paper reports added, sphincter dysfunction in 33 of 176 (Table 1, new anchor; statement and plain); the large canisters' arrival 'coincided with' the rise and 'could be another factor' in it, the authors' hedge restored (statement, anchor 29's extracted text, Discussion ¶9); plain: 78 of 81 units reported their cases, and 'three times' marked as our calculation."),
}

LINES = {
 "w1606_simple.json": {
  "cl_opi_pharmacy_chain_dispensing": {
    "short": "At Walgreens, lawsuit papers suggest not: pharmacists reported pressure to fill more opioids; in Florida, some stores got as much oxycodone in a month as most got in a year."},
  "cl_gen_full_moon_overdose": {
    "short": [(None, "full-moon days had just their expected share", "full-moon days had about their expected share")]},
 },
 "w1607_simple.json": {
  "cl_alc_witness_misinformation": {
    "but": [(None, "earlier studies of drinking while seeing an event found worse or no different memory",
             "studies the paper cites, of drinking while seeing an event, found worse or no different memory")],
    "rate": [(None, "real witnesses often drink more, as the authors note.",
              "the authors note real witnesses are more likely to have higher alcohol levels.")]},
  "cl_meth_street_purity": {
    "short": "Mostly not, in Los Angeles drug checking: about 9 in 10 samples bought as meth that held it had nothing else detected. The surprise: meth turned up in other drugs.",
    "how": [(2, "Where measured, meth averaged", "In the few samples measured, meth averaged")]},
 },
}

TF = {
 "w1606_simple.json": [
  ("cocaine", "The cocaine found in seized cannabis from Arizona and California was mostly added on purpose.",
   {"statement": ("The cocaine found in seized cannabis from Arizona and California was mostly added on purpose.",
                  "Researchers who found cocaine in seized cannabis from Arizona and California concluded that most of it was added on purpose.")}),
 ],
 "w1607_simple.json": [
  ("alcohol", "In a lab experiment, drinking alcohol after watching a filmed crime helped people remember more of what really happened.",
   {"why": ("Earlier studies of drinking while seeing an event found worse or no different memory.",
            "Studies the authors cite, of drinking while seeing an event, found worse or no different memory.")}),
 ],
}

out = {}
for cid, (p, fields, new, anch, log) in C.items():
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    hits = [x for x in d if x["id"] == cid]
    if len(hits) != 1: sys.exit(f"{cid}: {len(hits)} claims")
    c = hits[0]
    for f, pairs in fields.items():
        for o, n in pairs:
            c[f] = rep(c[f], o, n, f"{cid}.{f}")
    for key, pairs in anch.items():
        ref, loc = key.split(":", 1)
        es = [e for e in c["evidence"] if e["reference"] == ref and e["locator"] == loc]
        if len(es) != 1: sys.exit(f"{cid}: {len(es)} anchors for {key}")
        for o, n in pairs:
            es[0]["extracted"] = rep(es[0]["extracted"], o, n, f"{cid}.{key}")
    c["evidence"].extend(new)
    if new and c["verification"].get("status") == "ai-anchored":
        c["verification"]["status"] = "metadata-verified"  # back until the new anchors are checked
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
    for cid, L in d["claims"].items():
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
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("wrote", p.relative_to(R))
