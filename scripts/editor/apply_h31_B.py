#!/usr/bin/env python3
"""h31 editor's full read, group B (18 December 2026): apply the fixes in data/verification/v65/h31/editor-full-B.md
to the answers of writers 1403 and 1404, their lines and their myth-or-fact cards.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h31"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read B)"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def anchor(ref, card, loc, locate, extracted, role, src):
    return {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": f"{WHO}, from the PMC HTML full text", "located_on": DATE, "source_read": src}

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

MARTIN_SRC = "PMC full text PMC5998052 (BMJ), all sections and Table 1"

# claim id -> (file, {field: [(old, new)]}, new anchors, changelog); field "reasoning" edits grade.reasoning
C = {
 "cl_can_liverwort_perrottetinene": ("v65_w1403.json", {
   "statement": [("first isolated from a liverwort in 1994; until then, the authors write, the cannabis plant was the only known natural source of compounds that switch on the CB1 receptor, the receptor through which THC acts.",
                  "first isolated from a liverwort in 1994; until then THC's chemical scaffold was presumed unique to cannabis, and the authors write that, to date, the cannabis plant is the only known natural source of compounds that switch on the CB1 receptor, the receptor through which THC acts.")],
   "plain": [("and nobody knows how much of it the products sold contain.",
              "and how much of it the products sold contain is uncertain.")]},
   [], "Editor's full read: the statement no longer dates the authors' 'only known natural source' line to before 1994 (the paper says it of today; what was presumed unique until 1994 was THC's scaffold; anchor 0); the plain and the but say the amounts in products sold are uncertain, as the paper does, not that nobody knows them."),
 "cl_alc_insects_parasites": ("v65_w1403.json", {
   "statement": [("For some insects alcohol is not only a poison: in two laboratory studies, alcohol in food went with protection against parasites, while it still carried costs",
                  "For some insects alcohol is not only a poison: in one laboratory study fly larvae in alcohol food survived a parasitic wasp far better than larvae in plain food, and in another honeybees sick with a gut parasite took a bigger share of alcohol food than healthy bees and were less harmed by the stronger alcohol food, with no difference in parasite load, while alcohol still carried costs")],
   "reasoning": [("alcohol in food went with protection against parasites (infected bees took a larger share of alcohol food and were less harmed by the stronger food; fly larvae survived a generalist wasp far better) while",
                  "fly larvae in alcohol food survived a generalist wasp far better, and infected bees took a larger share of alcohol food and were less harmed by the stronger food than healthy bees, with no lower parasite load, while")]},
   [], "Editor's full read: the opening no longer says alcohol went with protection against parasites in both studies (in bees it did not lower the parasite load and no alcohol-free group was studied; anchors 5 and 6); each finding is stated for its own insect; the rate line no longer calls the bee study small."),
 "cl_xc_hallucinogen_hospital_deaths": ("v65_w1404.json", {
   "statement": [("(the paper's group includes psilocybin and LSD as well as dissociatives such as ketamine and PCP, and MDMA)",
                  "(the paper's introduction describes hallucinogens broadly as including dissociatives such as ketamine and PCP as well as psilocybin, LSD and MDMA; which of them the codes captured is not stated)")]},
   [], "Editor's full read: the statement no longer says the study's group included ketamine, PCP and MDMA; the paper's introduction describes hallucinogens that broadly, and which of them the codes captured is not stated (anchors 1 and 13)."),
 "cl_psi_news_vs_trials": ("v65_w1404.json", {
   "plain": [("The trials did not do much better: 44 in 100 reported safety outcomes at all,",
              "Among the trials, 44 in 100 reported safety outcomes,")]},
   [], "Editor's full read: the plain no longer judges that the trials 'did not do much better' on safety, a comparison the paper does not make; it gives the trials' figures as they stand."),
 "cl_opi_rescheduling_darknet": ("v65_w1404.json", {
   "statement": [("with no clear change for other drugs or outside the US, in one interrupted",
                  "with no clear change for other prescription drugs or outside the US, in one interrupted"),
                 ("after it, it rose by about 3.9 percentage points a year (P < 0.01).",
                  "after it, the model's yearly rate of change grew by a further 3.9 percentage points (a change in slope, P < 0.01; the paper's text calls it a 4-point increase)."),
                 ("illegal opioids such as heroin sold from the US had been rising before the change and fell after it, with P values near the 5% level.",
                  "illegal opioids such as heroin sold from the US had been rising before the change (10.0 points a year) and the paper's text says they decreased after it, though the model's change in slope (−4.2 points a year) leaves a smaller rise (editors' reading of the model), with P values near the 5% level.")],
   "magnitude": [("US prescription opioids, share of all drug sales, yearly change: before 2.383 points (SE 4.002, P = 0.55); after 3.946 points (SE 1.269, P < 0.01).",
                  "US prescription opioids, share of all drug sales, yearly change (Table 1; the 'after change' coefficients are changes in slope added to the earlier slope, by the model in Methods > Analysis): before 2.383 points (SE 4.002, P = 0.55); after, a further 3.946 points (SE 1.269, P < 0.01).")]},
   [anchor("martin_2018", "sc_martin_2018", "Methods > Analysis, 4th and 5th paragraphs",
           "represents a dummy variable defined as zero before and 1 after the schedule change",
           "The model: the percentage of transactions for each drug group and origin is modelled as a slope over time (β1) plus a second slope term (β2) multiplied by a dummy variable that is zero before and 1 after the schedule change; so Table 1's 'after change' coefficients are changes in the yearly slope added to the 'before change' slope (editors' reading of the equation).",
           "qualifies", MARTIN_SRC)],
   "Editor's full read: Table 1's 'after change' coefficients are read as the model's changes in slope (new anchor: the model's equation), not as the yearly rise after the rule: for prescription opioids the yearly rate of change grew by a further 3.9 points; for illegal opioids the paper's 'decrease' is given beside the model's smaller rise; the opening names other prescription drugs, since illegal opioids did change; the short answer cut to 30 words."),
}

# lines: file -> claim -> field -> whole new value (str) or [(old, new)]
LINES = {
 "w1403_simple.json": {
  "cl_can_liverwort_perrottetinene": {
    "but": [("and nobody knows how much products contain.", "and how much products contain is uncertain.")]},
  "cl_alc_insects_parasites": {
    "rate": "Very low: two lab studies in insects, one in bees and one with small groups of flies, each with its own catch; the bee study had no group without alcohol."},
 },
 "w1404_simple.json": {
  "cl_opi_rescheduling_darknet": {
    "short": "This study cannot say whether people stopped, but after the US tightened hydrocodone rules in 2014, prescription opioids' share of US darknet sales rose to about double the trend's prediction."},
 },
}

out = {}
for cid, (fn, fields, new, log) in C.items():
    p = INC / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs:
            if f == "reasoning":
                c["grade"]["reasoning"] = rep(c["grade"]["reasoning"], o, n, f"{cid}.{f}")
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
                for o, n in v: L[f] = rep(L[f], o, n, f"{cid}.{f}")
        for f in ("q", "short"):
            print(cid, f, len(L[f].split()), "words")

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
