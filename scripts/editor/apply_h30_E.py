#!/usr/bin/env python3
"""h30 editor's full read, group E (18 December 2026): apply the fixes in data/verification/v65/h30/editor-full-E.md
to the answers of writers 1359 and 1360, their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h30"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read E)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

SRC_ULL = "PMC full text PMC9080652 (RSC Advances, all sections and tables, as prepared text)"
SRC_HAB = "PMC full text PMC6513924 (Pain and Therapy, all sections, as prepared text)"

# claim id -> (file, {field: [(old, new)]}, new anchors, changelog, {anchor index: [(old, new)]} for hedges restored)
C = {
 "cl_gen_ssri_violence_young": ("v65_w1359.json", {
   "statement": [("and that any change to prescribing would have to weigh harms of poorly treated depression, such as suicide.",
                  "and that any change to the advice given to young people prescribed these medicines would need careful thought, as a fall in violence could be countered by other harms, such as more disability, rehospitalisation or suicides.")]},
   [], "Editor's full read: the authors' caution on changing advice is given in the paper's words (advice to young people; other harms such as disability, rehospitalisation or suicides), not as 'harms of poorly treated depression' (the journal's summary); a myth-or-fact card on no clear link at 25 and over added, leading with the surprise.",
   {}),
 "cl_alc_spontaneous_combustion_history": ("v65_w1359.json", {
   "statement": [("and they describe its explanation, from forensic papers of 2011 and 2012 (second-hand here), as an outside heat source charring and cracking the skin so that body fat burns like a wick.",
                  "and they describe an explanation from forensic papers of 2011 and 2012 (second-hand here): the idea that a heat source that chars and cracks the skin could let body fat escape, catch fire and burn like a wick.")],
   "plain": [("included a section on 'spontaneous human combustion' and tied it to drinking spirits.",
              "included a section on 'spontaneous human combustion' in their writing on alcohol."),
             ("they describe rare bodies burned through the middle as an outside heat source cracking the skin so that body fat burns like a wick.",
              "for the rare bodies burned through the middle, they cite forensic papers' idea that a heat source cracking the skin could let body fat burn like a wick.")]},
   [], "Editor's full read: the 'fat wick' explanation keeps its hedge (the paper: 'the idea is that ... it could lead to'), with no 'outside' heat source the paper does not name, in the statement, the plain, a how-point, a card and its anchor; the plain no longer says that all 11 doctors tied the idea to drinking (one of them, Macnish, was very sceptical); a card's why gives the authors' 'most doctors no longer believe in it'.",
   {7: [("they describe the 'fat wick' explanation from papers of 2011 and 2012 (second-hand): a heat source chars and cracks the skin, body fat escapes, ignites and acts as a wick.",
         "they describe the 'fat wick' explanation from papers of 2011 and 2012 (second-hand) as an idea: if a heat source chars and cracks the skin of an obese torso, it could lead to an escape of body fat, which ignites and acts as a wick.")]}),
 "cl_gen_mad_honey": ("v65_w1360.json", {
   "statement": [("Kidney, liver and seizure effects were seen only in animal studies, with no report of them in people.",
                  "Animal studies found kidney and liver damage, convulsions and seizures, which the authors state have not been reported in people, although elsewhere they list convulsions among the signs some patients show; the paper does not reconcile the two."),
                 ("and that mad honey was used as a weapon against Pompey in 67 BC.",
                  "and that mad honey was used as a weapon against Pompey in 67 BC. The review names a second kind of honey poisoning, from honey holding tutin, a nerve toxin from Coriaria shrubs, reported in New Zealand.")],
   "plain": [("Can some kinds of honey poison you? One kind can.",
              "Can some kinds of honey poison you? Yes, more than one kind."),
             ("nearly 3 in 10 had a block in the heart's electrical signal.",
              "about 3 in 10 had a block in the heart's electrical signal."),
             ("but warns that its heart rhythm problems can be dangerous and easy to miss.",
              "but warns that its heart rhythm problems can be life-threatening and hard to spot. It also cites honey poisonings from other plants: from tutin, a shrub toxin, in New Zealand, and a Chinese series in which 8 of 31 people died after eating honey holding another plant's toxins.")]},
   [anchor("ullah_2018", "Introduction > Honey, 3rd paragraph",
           "is termed tutin honey poisoning, and it has been reported in New Zealand",
           "The authors describe two types of honey poisoning: honey containing grayanotoxins (from Rhododendron plants), termed mad honey poisoning and mostly reported in Turkey, Korea and Nepal, and honey containing tutin (a neurotoxin from Coriaria shrubs, spelled Coraria in the paper), termed tutin honey poisoning and reported in New Zealand.",
           "supports", SRC_ULL)],
   "Editor's full read: the short answer and plain no longer say only one kind of honey poisons (the review names tutin honey in New Zealand, new anchor, Introduction > Honey, 3rd paragraph, and cites the Chinese deaths after honey with another plant's toxins, now in the plain); 30.8% is 'about', not 'nearly', 3 in 10; the plain keeps the abstract's 'life-threatening'; the statement no longer says seizures were seen only in animals while listing convulsions in patients (the paper says both); the rate line names its grade.",
   {}),
 "cl_opi_poppy_seed_tea": ("v65_w1360.json", {
   "statement": [("whose surface keeps a residue of the poppy plant's alkaloids, carries morphine, and case reports",
                  "whose surface keeps a residue of the poppy plant's alkaloids, can carry morphine, and case reports")],
   "plain": [("which keep a coating of the poppy plant's residue, carries morphine.",
              "which keep a coating of the poppy plant's residue, can carry morphine."),
             ("people who switched from heroin to the tea and could not stop, among them a baker who had a seizure and morphine in his urine,",
              "people who switched from heroin to the tea and became dependent on it, among them a baker who had a seizure and morphine in his urine (the paper does not show the tea caused the seizure),"),
             ("In one small survey at a rehab centre, nearly half of 24 patients had tried it.",
              "In one small survey at a rehab centre, cited by the review, nearly half of 24 patients had tried it.")]},
   [anchor("haber_2019", "Conclusions, 1st paragraph",
           "may contain sufficient alkaloid residue to produce tea with a substantial morphine content",
           "The authors conclude that unwashed poppy seeds may contain enough alkaloid residue to produce tea with a substantial morphine content, to the extent that regular users can develop dependence and opioid use disorder.",
           "qualifies", SRC_HAB)],
   "Editor's full read: the tea 'can carry' morphine (the paper: seeds 'may contain' enough residue; content from below detection to high), in the statement, plain and short answer (new anchor, Conclusions, 1st paragraph); the plain hedges the baker's seizure as the how-point does, says the cited cases became dependent rather than all 'could not stop', and marks the survey as cited; how often the baker drank the tea is out of the how-point; the rate line names its grade.",
   {}),
}

# lines: file -> claim -> field -> whole new value (str) or [(index, old, new)] for how, or [(old, new)] for str fields
LINES = {
 "w1359_simple.json": {
  "cl_gen_ssri_violence_young": {
    "short": "Not for most people. Swedish records: no clear rise in violent crime convictions on SSRIs at 25 and over; at 15 to 24, a link, 1.4 times the off-medicine rate."},
  "cl_alc_spontaneous_combustion_history": {
    "how": [(3, "The authors describe rare bodies burned through the middle as an outside heat source cracking the skin so body fat burns like a wick.",
                "For the rare bodies burned through the middle, the authors cite forensic papers' idea that a heat source cracking the skin could let body fat burn like a wick.")]},
 },
 "w1360_simple.json": {
  "cl_gen_mad_honey": {
    "short": "Yes, more than one kind. 'Mad honey', from rhododendron flowers, is taken as a sex booster; in 1,199 reported poisonings, nearly 1 in 3 had a heart-signal block.",
    "rate": [("One review of hospital case reports,", "Very low: one review of hospital case reports,")]},
  "cl_opi_poppy_seed_tea": {
    "short": "Not as tea. Tea made from unwashed poppy seeds can carry morphine; case reports describe dependence and withdrawal; 46% of 24 patients at one opioid rehab centre had tried it.",
    "how": [(3, "a baker who drank it every night had a seizure", "a baker dependent on it had a seizure")],
    "rate": [("One case and about a dozen", "Very low: one case and about a dozen")]},
 },
}

# cards: file -> list of (claim, field, old, new); applied to every card of that claim (all pages) whose field holds old
TF = {
 "w1359_simple.json": [
  ("cl_alc_spontaneous_combustion_history", "why", "In one history study, 11 of the writings of 21 key doctors on alcohol in that century did.",
   "In one history study, the publications of 11 of 21 key doctors who wrote on alcohol in that century did."),
  ("cl_alc_spontaneous_combustion_history", "why",
   "The study's authors call the link between drinking and bursting into flames discredited. They describe rare cases of bodies burning through the middle as an outside heat source and body fat acting like a wick.",
   "The study's authors say most doctors no longer believe in it, and call its link with drinking discredited. For rare bodies burned through the middle, they cite a 'fat wick' idea from forensic papers."),
 ],
}

# new cards: file -> page -> list of items
TF_ADD = {
 "w1359_simple.json": {"general": [
  {"claim": "cl_gen_ssri_violence_young",
   "statement": "In Swedish records, people aged 25 and over were clearly more often convicted of violent crime while on SSRI antidepressants than while off them.",
   "answer": False,
   "why": "From 25 up, no clear difference was found between periods on and off the medicine; the clear link was only at 15 to 24, and a link in records is not proof of cause."}]},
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

for fn in set(LINES) | set(TF) | set(TF_ADD):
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
    for page, items in TF_ADD.get(fn, {}).items():
        for it in items:
            if any(x.get("statement") == it["statement"] for x in d["tf"].get(page, [])):
                sys.exit(f"tf {page}: card already there")
            d["tf"].setdefault(page, []).append(it); print("card added", page, it["claim"])

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
