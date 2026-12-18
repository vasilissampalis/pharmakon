#!/usr/bin/env python3
"""h32 editor's full read, group E (18 December 2026): apply the fixes in data/verification/v65/h32/editor-full-E.md
to the three answers of writer 1459 (data/claims/_incoming/v65_w1459.json) and to their lines and myth-or-fact cards
(data/verification/v65/h32/w1459_simple.json).
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h32"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read E)"
CF = INC / "v65_w1459.json"


def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)


def anchor(ref, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC full text", "located_on": DATE, "source_read": src}


def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"


SRC_CER = "PMC full text of Cerquetella et al. (2026), every section and table, as /home/claude/v65-scratch/h32/text/cerquetella_2026/pmc.txt"

C = {
 "cl_gen_genetic_story_stigma": ({
   "statement": [
     ("questionnaires about addiction in general rather than opioid or methamphetamine addiction; attitudes, not behaviour, and no measure of how people with addiction see themselves; and the",
      "questionnaires about addiction in general rather than opioid or methamphetamine addiction; no measure of how people with addiction see themselves (self-stigma); and the"),
     ("the gap between the correlations was found as well.",
      "the gap between the correlations was found as well. The study measured attitudes on a questionnaire, not behaviour (editors' note).")],
   "grade.imprecision": [
     ("powered on a large effect from a study of race", "powered on the effect size of an earlier experiment about race")]},
   [],
   "Editor's full read: 'attitudes, not behaviour' is the editors' note, no longer listed among the limits the authors state; the imprecision note no longer calls the effect the study was powered on 'large' (the paper says only that it used the effect size of Williams & Eberhardt 2008); two cards say 'in one online study about' opioid or meth addiction, since a third of each sample read a story about fossils."),
 "cl_coc_coca_deforestation": ({
   "statement": [
     ("(a spillover of 0.784 in the chosen model, significantly above zero)",
      "(a spillover of 0.784 in the chosen model, significantly above zero, as in two other model types, though not significant in the two whose spillovers spread across the whole country, the SDM and GNS)")],
   "plain": [
     ("may be cleared to hide drug money in cattle ranches", "may be cleared to hide drug money in ranches and farms")]},
   [],
   "Editor's full read: the statement says the spillover was not significant in two of the model types (SDM, GNS; anchor 4); 'ranches and farms', not 'cattle ranches', for the authors' laundering idea (plain, a how-point, a card), as the paper says ranching or agriculture; a card names the one study."),
 "cl_nic_pets_secondhand_smoke": ({
   "statement": [
     ("secondhand smoke was linked with illness in over half of the studies that looked, though not in all",
      "secondhand smoke was linked with a disease or with signs of harm in the body in over half of the studies that looked, though not in all"),
     ("6 reported a statistically significant association with secondhand smoke, 1 found changes in DNA methylation in fluid washed from the lungs, 1 an unclear association",
      "6 reported a statistically significant association with secondhand smoke (three with a disease: mouth cancer in cats, bladder cancer in dogs, and lymphoma in dogs, the last through a combined index that also counted things such as incense and fireplace use, with no single tobacco factor significant on its own; and three with markers: a higher cell-growth index in dogs' lymphomas, a lower level of a blood-vessel cofactor in dogs in a heart valve disease study, and oxidative stress and inflammation markers in healthy cats), 1 suggested possible epigenetic changes (in fluid washed from the lungs of dogs with bronchitis, exposed dogs had more inflammatory cells, but DNA methylation did not differ significantly overall), 1 an unclear association")],
   "magnitude": [
     ("11 patient studies: 6 significant associations, 1 epigenetic change, 1 unclear, 3 none.",
      "11 patient studies: 6 significant associations (3 with a disease, 3 with markers), 1 suggested epigenetic change (no significant overall difference in DNA methylation), 1 unclear, 3 none.")],
   "plain": [
     ("6 found secondhand smoke linked with illness, such as mouth cancer in cats",
      "6 found secondhand smoke linked with a disease or with signs of harm in the body, such as mouth cancer in cats")]},
   [anchor("cerquetella_2026", "Results > Effects of tobacco smoke on dogs and cats as patients, 5th paragraph; Table 2, rows 5, 6, 7 and 10",
           "whereas none of the factors related to tobacco exposure analyzed separately reached statistical significance",
           "Of the six studies with a significant association, two other than the cancer studies of cats' mouths and dogs' bladders: lymphoma in 23 dogs (Portugal, 2017), where the Ki67 proliferation index of the lymphomas correlated with owners' smoking status; and non-Hodgkin lymphoma in dogs (Portugal, 2025; 55 cases, 58 controls), where cases had a higher mean composite smoking index (which also counted curtains, carpets, incense use and fireplace use), while none of the tobacco exposure factors analysed separately reached statistical significance. Also: in a myxomatous mitral valve disease study (Denmark and Sweden, 2014; 84 dogs), dogs from homes with indoor smoking had lower plasma tetrahydrobiopterin, a cofactor for endothelial nitric oxide; and in 40 healthy cats (Turkey, 2023; 20 exposed, 20 not, by serum cotinine) oxidative stress markers and pro-inflammatory cytokines were higher in exposed cats.",
           "qualifies", SRC_CER),
    anchor("cerquetella_2026", "Results > Effects of tobacco smoke on dogs and cats as patients, 6th paragraph; Table 2, row 2",
           "methylations rates and concentrations of DNA were not statistically significantly associated with SHS exposure",
           "Chronic bronchitis in 19 dogs (Japan, 2015; 8 exposed and 11 not, classed by serum cotinine): exposed dogs had significantly higher total nucleated cell and macrophage counts in bronchoalveolar lavage fluid, but DNA methylation rates and concentrations were not significantly associated with secondhand smoke exposure; Table 2 notes 3 of 8 exposed dogs with high DNA methylation, and the review counts the study as suggesting epigenetic modifications.",
           "qualifies", SRC_CER)],
   "Editor's full read: of the six studies with a significant link, three concern a disease and three only markers (a cell-growth index, a blood-vessel cofactor, oxidative stress in healthy cats), and the lymphoma study's link is with a combined index, no single tobacco factor significant: 'illness' became 'a disease or signs of harm in the body' (statement, plain, short answer, a how-point; new anchor); the bronchitis study found no significant overall difference in DNA methylation, so it 'suggested possible epigenetic changes', not 'found changes' (statement, magnitude; new anchor); 'sick pets' became 'pets as patients' (the oxidative stress cats were healthy); the cancer findings are from one study each (a how-point); a card no longer speaks of all pets from smoking homes."),
}

LINES = {
 "cl_coc_coca_deforestation": {
   "how": [(2, "to hide drug money in cattle ranches", "to hide drug money in ranches and farms")]},
 "cl_nic_pets_secondhand_smoke": {
   "short": "Not shown to be. A review of 11 studies of dogs and cats found secondhand smoke linked with cancers or other signs of harm in over half.",
   "how": [(0, "Of 11 studies of sick pets, 6 found secondhand smoke linked with illness and 3 found no clear link.",
               "Of 11 studies of pets as patients, 6 found secondhand smoke linked with a disease or signs of harm in the body, and 3 found no clear link."),
           (1, "Cats from homes where people smoked indoors", "In one study each, cats from homes where people smoked indoors")]},
}

TF = [
 ("prescription-opioids", "Among readers of stories about opioid addiction, believing addiction is biological went with somewhat harsher views of people with addiction.",
  {"statement": ("Among readers of stories about opioid addiction,", "In one online study about opioid addiction,")}),
 ("methamphetamine", "Among readers of stories about meth addiction, believing addiction is biological went with kinder views of people with addiction.",
  {"statement": ("Among readers of stories about meth addiction,", "In one online study about meth addiction,")}),
 ("cocaine", "In Colombia, coca's link with forest loss reached beyond the places where coca was grown.",
  {"statement": ("In Colombia, coca's link", "In one Colombian study, coca's link"),
   "why": ("money laundering through ranches, secret routes", "money laundering through ranches or farms, secret routes")}),
 ("nicotine", "In some studies, cats and dogs living with smokers had higher odds of certain cancers.",
  {"why": ("These come from small studies relying on owners' reports,", "These come from single studies relying mostly on owners' reports,")}),
 ("nicotine", "Dogs and cats from smoking homes carry more of nicotine's breakdown product in their bodies than pets from smoke-free homes.",
  {"statement": ("Dogs and cats from smoking homes carry more", "In studies a 2026 review gathered, dogs and cats from smoking homes carried more")}),
]

d = json.load(open(CF, encoding="utf-8"))
for cid, (fields, new, log) in C.items():
    c = next(x for x in d if x["id"] == cid)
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

sp = H / "w1459_simple.json"
s = json.load(open(sp, encoding="utf-8"))
for cid, fs in LINES.items():
    L = s["claims"][cid]
    for f, v in fs.items():
        if isinstance(v, str):
            L[f] = v
        else:
            for i, o, n in v:
                L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")
for cid, L in s["claims"].items():
    print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words")
for page, st, fs in TF:
    hits = [t for t in s["tf"][page] if t["statement"] == st]
    if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
    for f, (o, n) in fs.items():
        hits[0][f] = rep(hits[0][f], o, n, f"card {page}.{f}")

for p, obj in ((CF, d), (sp, s)):
    json.dump(obj, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
