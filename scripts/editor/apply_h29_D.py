#!/usr/bin/env python3
"""h29 editor's full read, group D (18 December 2026): apply the fixes in data/verification/v65/h29/editor-full-D.md
to five answers (w1307: three; w1308: two), their lines and myth-or-fact cards, and to the part of the existing answer
cl_opi_naloxone_risk_compensation (data/claims/heroin.json) that writer 1307's patch added this batch.
Every replacement must match exactly once, or the script stops without writing anything."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
INC = R / "data/claims/_incoming"; H = R / "data/verification/v65/h29"
DATE = "2026-12-18"

def rep(s, old, new, where):
    if s.count(old) != 1: sys.exit(f"{where}: {s.count(old)} matches for {old[:70]!r}")
    return s.replace(old, new)

def bump(v):
    a, b, c = map(int, v.split(".")); return f"{a}.{b}.{c+1}"

# claim id -> (file, {field: [(old, new)]}, changelog); "grade.<domain>" edits that domain's note, "grade.reasoning" the reasoning
C = {
 "cl_psi_nature_connection": ("_incoming/v65_w1307.json", {
   "plain": [("and the rise went with feeling better in themselves and with a stronger sense of the self dissolving during the trip. The rise was small, about 3%.",
              "and the rise went with feeling better in themselves and, in one of two main analyses, with a stronger sense of the self dissolving during the trip. The rise was small, about 3% above the starting average.")]},
   "Editor's full read: the plain keeps the hedge on ego dissolution (one of two main models) and names what the 3% rise is measured against (the starting average); one how-point likewise."),
 "cl_meth_lung_arteries": ("_incoming/v65_w1307.json", {
   "statement": [("these last comparisons are descriptive, without tests.",
                  "the paper's table gives no p-values for these last comparisons.")],
   "plain": [("Is meth's damage only to the teeth and the mind? This study cannot weigh that, but it describes a serious lung disease that doctors linked to meth.",
              "Is meth's damage mostly to the teeth and the mind? Not only: this study describes a serious lung disease that doctors linked to meth, though it cannot weigh where most of meth's harm falls."),
             ("and heart muscle disease was recorded more often, though no tests were done.",
              "and heart muscle disease was recorded more often, though the paper gives no statistical test for this.")]},
   "Editor's full read: the short answer and the plain lead with the finding (a serious lung artery disease linked to meth) instead of a caveat; 'no tests were done' (read as medical tests) becomes 'no statistical test' in the plain, and the statement says the table gives no p-values (the methods name tests); a how-point gives the share of women as a share."),
 "cl_opi_naloxone_untrained": ("_incoming/v65_w1307.json", {
   "plain": [("the person recovered and lived after naloxone in about 96 of 100 rescues in both groups.",
              "the person recovered and lived after naloxone in 96 or 97 of every 100 rescues in both groups."),
             ("Most overdoses were from heroin, and fentanyl was not looked at separately.",
              "Most rescuers used heroin themselves, the paper does not say which drugs each overdose involved, and fentanyl was not looked at separately.")],
   "grade.risk_of_bias": [("outcome recorded for a minority of untrained rescues;", "outcome recorded for only 56 of 91 untrained rescues;")],
   "grade.indirectness": [("in Massachusetts in 2006 to 2010, mostly heroin overdoses.",
                           "in Massachusetts in 2006 to 2010, by rescuers who mostly used heroin themselves; the drugs involved in the overdoses are not reported.")]},
   "Editor's full read: heroin was the rescuers' own past-month drug (Table 1), not a record of the overdoses: the plain and the indirectness note no longer say the overdoses were mostly heroin; the outcome was recorded for 56 of 91 untrained rescues, not a minority; the plain gives 96 or 97 in 100; a card names the programme's training staff, not everyone who taught others."),
 "cl_gen_drug_law_reform_use": ("_incoming/v65_w1308.json", {
   "plain": [("Opioid prescribing fell in most measures after medical cannabis laws.",
              "Prescribing, mostly of opioids, fell in six of nine measures after medical cannabis laws.")]},
   "Editor's full read: the plain gives prescribing (mostly opioids) as six of nine measures; a how-point keeps that most emergency-visit studies had no place to compare with; two cards speak of the review's studies, not of all research, and the cannabis card names the later data the authors cite."),
 "cl_gen_college_drug_disorders": ("_incoming/v65_w1308.json", {},
   "Editor's full read: the short answer gives the drug use disorder figures as how many had one (30 words); two alcohol-page cards name the 2001-2002 US survey instead of speaking of all college students."),
 "cl_opi_naloxone_risk_compensation": ("heroin.json", {
   "statement": [("or how often they overdose, but no study found an increase: in a systematic review of",
                  "or how often they overdose, but none of the seven studies found an increase: in a systematic review of"),
                 ("The repeat enrollers had more past overdoses and detox than one-time enrollers, the figures are self-reports, and there was no comparison group.",
                  "The repeat enrollers were more likely than one-time enrollers to have ever overdosed, to have been in detox in the past year and to have reported a rescue; the records did not separate prescribed from non-prescribed medicines; the figures are self-reports, and there was no comparison group.")],
   "plain": [("325 people asked about their drug use twice, months apart,",
              "325 people asked about their drug use twice, at least a month apart (about a year on average),"),
             ("raise the danger of overdose. There was no comparison group.",
              "raise the danger of overdose. The records did not say whether these medicines were prescribed, the figures are what people said, and there was no comparison group.")],
   "grade.reasoning": [("no study found an increase, which counts against the belief",
                        "none of the review's seven studies found an increase, which counts against the belief"),
                       ("but a significant rise in benzodiazepine or barbiturate days, stated as a harm;",
                        "but significantly more people using benzodiazepines or barbiturates on more days than on fewer, stated as a harm;")]},
   "Editor's full read (round v65 h29, the Massachusetts sentences only): the statement's opening 'no study found an increase' is narrowed to the review's seven studies, now that a study on the page found more people using benzodiazepines or barbiturates on more days; the repeat enrollers' differences are given as the paper gives them (ever overdosed, detox in the past year, a rescue reported), and prescribed and non-prescribed medicines were not separated (statement and plain); the plain gives the time between the two answers (at least a month, about a year on average) and that the figures are self-reports."),
}

LINES = {
 "w1307_simple.json": {
  "cl_psi_nature_connection": {
    "how": [(0, "The rise was small, about 3%, and", "The rise was small, about 3% above the starting average, and")]},
  "cl_meth_lung_arteries": {
    "short": "Meth is also linked to a serious lung artery disease: in a US registry, 42 people with it were about as sick at diagnosis as those with no known cause.",
    "how": [(3, "29 of the 42 were women, fewer than in the other groups.", "29 of the 42 were women, a smaller share than in the other groups.")]},
 },
 "w1308_simple.json": {
  "cl_gen_drug_law_reform_use": {
    "how": [(2, "and about half the measures of emergency visits.",
                "and half the measures of emergency visits, mostly in studies with no place to compare.")]},
  "cl_gen_college_drug_disorders": {
    "short": "Not for drug use disorders. In a 2001–2002 US survey of 19- to 25-year-olds, about 7 in 100 of those not in college had one, against 5 in 100 students."},
 },
}

# cards: file -> list of (claim, field, old, new)
TF = {
 "w1307_simple.json": [
  ("cl_opi_naloxone_untrained", "statement", "In a Massachusetts naloxone programme, the people who taught others to use naloxone were not doctors or nurses.",
   "In a Massachusetts naloxone programme, the staff who ran the training sessions were not doctors or nurses."),
 ],
 "w1308_simple.json": [
  ("cl_gen_drug_law_reform_use", "statement", "When using a drug stopped being a crime, the number of people using it usually went up.",
   "In a review of studies of places where using a drug stopped being a crime, the number of people using it usually went up."),
  ("cl_gen_drug_law_reform_use", "statement", "Studies have shown that relaxing cannabis laws causes more people to use cannabis.",
   "A 2020 review of studies found that relaxing cannabis laws made more people use cannabis."),
  ("cl_gen_drug_law_reform_use", "why", "In a 2020 review of mostly US cannabis studies, no detected link with use was the most common result. Before-and-after studies like these cannot show what a law caused.",
   "In the review's mostly US studies, no detected link with use was the most common result, though later data the authors cite suggest small rises in adults. Such studies cannot show cause."),
  ("cl_gen_college_drug_disorders", "statement", "Once background was allowed for, US college students were not clearly likelier than peers to have a drinking disorder.",
   "In a 2001–2002 US survey, once background was allowed for, college students were not clearly likelier than peers to have a drinking disorder."),
  ("cl_gen_college_drug_disorders", "statement", "College students with a drinking or drug disorder got treatment more often than peers not in college.",
   "In a US survey, college students with a drinking or drug disorder got treatment more often than peers not in college."),
 ],
}

out = {}
for cid, (fn, fields, log) in C.items():
    p = R / "data/claims" / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    c = next(x for x in d if x["id"] == cid)
    for f, pairs in fields.items():
        for o, n in pairs:
            if f == "grade.reasoning":
                c["grade"]["reasoning"] = rep(c["grade"]["reasoning"], o, n, f"{cid}.{f}")
            elif f.startswith("grade."):
                dom = c["grade"]["domains"][f.split(".", 1)[1]]
                dom["note"] = rep(dom["note"], o, n, f"{cid}.{f}")
            else:
                c[f] = rep(c[f], o, n, f"{cid}.{f}")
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
    for cid, f, o, n in TF.get(fn, []):
        hits = 0
        for page, items in d["tf"].items():
            for it in items:
                if it.get("claim") == cid and o in it[f]:
                    it[f] = rep(it[f], o, n, f"tf {page} {cid}.{f}"); hits += 1
        if hits != 1: sys.exit(f"tf {cid}.{f}: {hits} cards hold {o[:60]!r}")
        print("card", cid, f, hits)

for p, d in out.items():
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1); open(p, "a").write("\n")
    print("wrote", p.relative_to(R))
