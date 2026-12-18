#!/usr/bin/env python3
"""h30 editor's full read, group D (18 December 2026): apply the fixes in data/verification/v65/h30/editor-full-D.md
to six answers (w1357: three; w1358: three), their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h30"
DATE = "2026-12-18"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

# claim id -> (file, {field: [(old, new)]}, changelog, {grade path: whole new value})
C = {
 "cl_alc_sleepless_driving": ("v65_w1357.json", {
   "statement": [("braking and lane-change reaction times together slowed by 0.63 seconds after the sleepless night and 0.12 seconds after alcohol,",
                  "braking and lane-change reaction times slowed on average by 0.63 seconds after the sleepless night and 0.12 seconds after alcohol (editors' check: the mean of the two slowings in Table 2),"),
                 ("after alcohol, coffee changed no measured driving outcome, while participants rated themselves as more able to drive;",
                  "after alcohol, coffee did not significantly change any measured driving outcome, while participants rated themselves as more able to drive;")],
   "magnitude": [("Combined braking and lane-change reaction-time slowing: 0.63 s against 0.12 s.",
                  "Mean slowing of braking and lane-change reaction times: 0.63 s against 0.12 s (editors' check from Table 2: (464 + 795) / 2 and (88 + 143) / 2 ms).")],
   "plain": [("after the drinks, coffee changed nothing measured, while people said they felt more able to drive.",
              "after the drinks, coffee made no clear difference to measured driving, while people said they felt more able to drive.")]},
   "Editor's full read: the 0.63 and 0.12 seconds are the average slowing of the two reaction times (Table 2), not their sum; coffee after alcohol 'did not significantly' change driving, as the paper says (statement, plain, card); the short answer and a card name Scotland's drink-drive limit, not 'the limit'.",
   {}),
 "cl_nic_green_tobacco_sickness": ("v65_w1357.json", {
   "statement": [("(7.3% against 3.8%; adjusted prevalence ratio 2.10), which the authors link to tolerance to nicotine in people who smoke;",
                  "(7.3% against 3.8%; adjusted prevalence ratio 2.10), and men who smoked 1 to 9 cigarettes a day reported it about as often as men who did not smoke (8.2%; adjusted prevalence ratio 2.47); the authors say the higher risk in non-smokers may relate to tolerance to nicotine in people who smoke;")],
   "plain": [("about 7 in 100 men and 12 in 100 women said they had had green tobacco sickness in the past month:",
              "about 7 in 100 men and 12 in 100 women reported the symptoms counted as green tobacco sickness in the past month:"),
             ("The authors describe it as nicotine poisoning through the skin.",
              "The authors describe it as nicotine poisoning through the skin, and write that the symptoms are acute and intense and make people take time off work.")]},
   "Editor's full read: the tolerance explanation keeps the authors' 'may relate to'; the statement adds that men smoking 1 to 9 cigarettes a day reported the sickness about as often as non-smokers (Table III); the plain says workers reported the symptoms counted as the sickness (they did not name it) and states the harm (acute, intense, time off work); the short answer gives the time span (past month); a how-point calls the sickness nicotine poisoning; the protective-clothes card says 'not linked', as the paper does.",
   {}),
 "cl_nic_pregnancy_adhd": ("v65_w1357.json", {
   "statement": [("Passive smoking by non-smoking mothers was not robustly linked (a small subsample, so low power),",
                  "Passive smoking by non-smoking mothers was not robustly linked (in a subsample; the authors cannot rule out that this was due to low power),"),
                 ("both studies come from one research group (Anita Thapar is an author of both), on different samples. Certainty:",
                  "both studies come from one research group (Anita Thapar is an author of both), on different samples. Where these findings bear on a decision about smoking in pregnancy, that decision is one to make with a doctor or midwife. Certainty:")],
   "plain": [("when she was not, there was no link, though only 9 such children had been exposed to smoking.",
              "when she was not, there was no clear link, though only 9 such children had been exposed to smoking."),
             ("a father's smoking during the pregnancy went with about as many extra ADHD symptoms as a mother's, even when the mother did not smoke.",
              "a father's smoking during the pregnancy went with about as many extra ADHD symptoms as a mother's, and still went with more symptoms when the mother did not smoke."),
             ("and the authors cannot rule out a small effect in the womb.",
              "and the authors cannot rule out an effect in the womb.")]},
   "Editor's full read: 'a small effect in the womb' becomes 'an effect' (the papers do not size it; plain and grade); the plain says 'no clear link' in the unrelated group and no longer sets a father's link, where the mother did not smoke, level with a mother's; the passive-smoking result keeps the authors' hedge on power; a doctor-or-midwife sentence is added to the limits; the short answer is cut to 30 words.",
   {"reasoning": [("but neither can rule out a small effect in the womb.", "but neither can rule out an effect in the womb.")]}),
 "cl_opi_breastfeeding_newborn_withdrawal": ("v65_w1358.json", {
   "statement": [("the paper names a high-pitched cry that cannot be soothed, tremors and feeding problems, and writes that babies in withdrawal",
                  "the paper names a high-pitched cry that cannot be soothed, tremors and feeding problems, and writes, citing other studies, that babies in withdrawal"),
                 ("The review gives no feeding instructions; any such decision is one for a doctor or midwife.",
                  "This answer gives no feeding advice; any such decision is one to make with a doctor or midwife.")],
   "plain": [("Babies who were mostly breastfed were less often given medicine for withdrawal (about 49 in 100, against about 66 in 100 babies who were not breastfed),",
              "Babies who were mostly breastfed were less often given medicine for withdrawal (in the five studies that counted it, about 49 in 100, against about 66 in 100 babies who were not breastfed),")]},
   "Editor's full read: the statement no longer says the review gives no feeding instructions (its conclusion recommends breastfeeding); it says this answer gives none; the feeding barriers are marked as cited from other studies; the plain and short answer no longer set every result on all 11 studies (medicine started: five studies).",
   {}),
 "cl_alc_bariatric_new_onset": ("v65_w1358.json", {
   "statement": [("and among them 17 to 60 in 100 had developed their problem only after it, though an admission may not be the first episode.",
                  "and among them 17 to 60 in 100 had developed their alcohol or other drug problem only after it (the higher figures count other drugs too), though an admission may not be the first episode.")],
   "plain": [("17 to 60 in 100 had developed their problem only after it.",
              "17 to 60 in 100 had developed their alcohol or other drug problem only after it.")]},
   "Editor's full read: the addiction-programme figures (17 to 60 in 100) are for alcohol or other drug problems, the higher ones counting other drugs too (Saules 43.4%, Wiedemann 60% substance use disorder), in the statement, plain and a how-point.",
   {}),
 "cl_meth_violence_victims": ("v65_w1358.json", {
   "statement": [("The authors declare no competing interests. Certainty: low. Status: single study.",
                  "The authors declare no competing interests. Certainty: very low. Status: single study.")],
   "plain": [("about 8 in 100 people who used meth monthly or more had been a victim, against about 1 in 100 people who had not used it;",
              "an estimated 8 in 100 people who used meth monthly or more had been a victim, against about 1 in 100 people who had not used it;")]},
   "Editor's full read: certainty very low, not low: one cross-sectional survey that cannot show which came first is not rated up for a large odds ratio (lower limit 1.95 for use every few months); the plain marks the 8 in 100 as an estimate; a how-point and a card name the comparison for 'about 9 times higher' (people who had not used meth that year).",
   {"certainty": "very-low",
    "reasoning": "One cross-sectional survey, starting low; rated down for imprecision (few cases, very wide intervals), ending very low. Not rated up for the large adjusted odds ratios: one survey of use and violence in the same year cannot show which came first, and the lower limit for use every few months is 1.95. Rated as worded: a link between past-year meth use and being a victim of violence, not a cause; it says nothing about violence by the people who answered.",
    "domains.large_effect": {"levels": 0, "note": "Not rated up: adjusted odds ratios of about 6 and 9 come from one cross-sectional survey in which the direction cannot be told, with very wide intervals (lower limit 1.95 for use every few months)."}}),
}

LINES = {
 "w1357_simple.json": {
  "cl_alc_sleepless_driving": {
    "short": "No. In a Scottish driving-simulator study of 30 young adults, a sleepless night hurt driving more than alcohol just over Scotland's drink-drive limit, and coffee did not fix it."},
  "cl_nic_green_tobacco_sickness": {
    "short": "Yes, it seems so. In southern Brazil, about 7 in 100 male tobacco workers who did not smoke reported symptoms of nicotine sickness from tobacco leaves in the past month.",
    "how": [(0, "The authors describe green tobacco sickness as nicotine passing through the skin of workers who handle green tobacco leaves.",
                "The authors describe green tobacco sickness as poisoning by nicotine passing through the skin of workers who handle green tobacco leaves.")]},
  "cl_nic_pregnancy_adhd": {
    "short": "Not clearly. In two UK studies the link looked family-based, not caused in the womb: a father's smoking in pregnancy went with ADHD symptoms about as much as a mother's."},
 },
 "w1358_simple.json": {
  "cl_opi_breastfeeding_newborn_withdrawal": {
    "short": "In a review of 11 studies of newborns in opioid withdrawal, mostly breastfed babies were less often given withdrawal medicine and went home sooner than babies who were not."},
  "cl_alc_bariatric_new_onset": {
    "how": [(3, "17 to 60 in 100 developed their problem only after it.",
                "17 to 60 in 100 developed their alcohol or other drug problem only after it.")]},
  "cl_meth_violence_victims": {
    "how": [(0, "the odds of having been a victim were about 9 times higher with monthly or more frequent use.",
                "the odds of having been a victim were about 9 times higher with monthly or more frequent use than with no use that year.")],
    "rate": [("Low: one survey with few people using meth,", "Very low: one survey with few people using meth,")]},
 },
}

# cards: file -> list of (claim, field, old, new)
TF = {
 "w1357_simple.json": [
  ("cl_alc_sleepless_driving", "statement", "impaired driving less than drinking to just over the drink-drive limit.",
   "impaired driving less than drinking to just over Scotland's drink-drive limit."),
  ("cl_alc_sleepless_driving", "why", "Coffee changed no measured driving result after alcohol.",
   "Coffee made no significant difference to measured driving after alcohol."),
  ("cl_nic_green_tobacco_sickness", "statement", "those who wore protective clothes reported tobacco-leaf sickness less often.",
   "wearing protective clothes was linked with less tobacco-leaf sickness."),
 ],
 "w1358_simple.json": [
  ("cl_meth_violence_victims", "why", "the odds of having been a victim were about 9 times higher with monthly or more frequent use.",
   "the odds of having been a victim were about 9 times higher with monthly or more frequent use than with no use that year."),
 ],
}

out = {}
for cid, (fn, fields, log, grade) in C.items():
    p = INC / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs:
            c[f] = rep(c[f], o, n, f"{cid}.{f}")
    for k, v in grade.items():
        if k == "reasoning" and isinstance(v, list):
            for o, n in v: c["grade"]["reasoning"] = rep(c["grade"]["reasoning"], o, n, f"{cid}.grade.reasoning")
        elif k.startswith("domains."):
            c["grade"]["domains"][k.split(".", 1)[1]] = v
        else:
            c["grade"][k] = v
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
        if len(L["short"].split()) > 30: sys.exit(f"{cid}: short has {len(L['short'].split())} words")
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
