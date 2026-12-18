#!/usr/bin/env python3
"""h37 editor's full read, group C (18 December 2026): apply the fixes in data/verification/v65/h37/editor-full-C.md
to the new answer cl_can_cbd_stress_placebo (data/claims/_incoming/v65_w1706.json), to the parts this batch's patches
added to cl_benzo_dementia (hofe_2024, data/claims/benzodiazepines.json), cl_psi_addiction (rieser_2025,
data/claims/psilocybin.json) and cl_opi_heroin_starting_age (lewer_2022, data/claims/heroin.json), and to their lines
and myth-or-fact cards (w1706_simple.json, w1707_simple.json). Every replacement must match exactly once, or the script
stops without writing anything. Field keys: a claim field; "grade.<domain>" a grade domain's note; "grade.reasoning";
"debate.<key>"; "ev:<locate words>" the extracted text of the anchor with those locate words (only to narrow it to the
paper's words)."""
import json, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[2]
CL = R / "data/claims"; H = R / "data/verification/v65/h37"
DATE = "2026-12-18"; WHO = "AI reader (v65 editor's full read C)"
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


SRC_WIN = f"PMC full text PMC12664194 (open access), {TXT}/winkler_2025/pmc.txt, all sections and tables"

C = {
 "cl_can_cbd_stress_placebo": (CL / "_incoming/v65_w1706.json", {
   "statement": [
    ("they also say the low amount may have been below a level that works and call for trials of higher amounts.",
     "they also say the low amount may have been below a level that works and call for trials of higher amounts, while suggesting that the placebo effect may also account for the benefits of higher amounts, since a study of a higher amount without a dummy pill found effects not much larger."),
    ("the abstract names a 4-week follow-up, and side effects were asked about on day 30, but the paper gives no results for either.",
     "the abstract (at 4 weeks) and the methods name a follow-up, and side effects were asked about on day 30, but the paper gives no results for either.")],
   "plain": [
    ("Students on either oil rated their stress, low mood and bodily complaints lower than students who took nothing, but the CBD oil did no better than the look-alike oil on anything measured.",
     "On either oil, students' own ratings of stress, low mood and bodily complaints fell more than in students who took nothing, but the CBD oil did not clearly do better than the look-alike oil on anything measured."),
    ("The authors say a higher amount might act differently, the trial was too small",
     "The authors say the amount may have been too low to work, though they think the placebo effect may also explain what higher amounts do; the trial was too small")],
   "grade.risk_of_bias": [
    ("the 4-week follow-up named in the abstract and the side effects asked about are not reported",
     "the follow-up named in the abstract and methods and the side effects asked about are not reported")],
   "grade.reasoning": [
    ("The authors' second explanation, an amount too low to work, is kept.",
     "The authors' second explanation, an amount too low to work, is kept, with their suggestion that the placebo effect may also account for the benefits of higher amounts.")],
   "ev:possible side effects, motivation to participate, and compliance were queried": [
    ("; the Methods describe no further questionnaire after day 30.", ".")]},
   [anchor("winkler_2025", "PMC HTML", "Discussion, 2nd paragraph",
           "This may also be true for higher CBD oil doses given that",
           "The authors write that the CBD oil was not superior to the placebo oil, which suggests that at least the benefits of low-dose CBD oil are largely accounted for by a placebo effect, and that this may also be true for higher CBD oil doses, given that, at least in non-psychiatric samples such as the study by Crippa et al. (2021), which gave a higher amount and was not placebo-controlled, the effect sizes were not considerably higher than theirs.",
           "qualifies", SRC_WIN),
    anchor("winkler_2025", "PMC HTML", "Methods > Study design, 3rd paragraph",
           "questionnaires for baseline, post and follow-up measurement",
           "The no-treatment group went through the same procedure as the oil groups (informed consent, information about the scientific evidence for CBD, questionnaires for baseline, post and follow-up measurement) without receiving oil; after 30 days all participants were invited by e-mail to fill out the post-intervention measures online.",
           "qualifies", SRC_WIN)],
   "Editor's full read: the authors' suggestion that the placebo effect may also account for the benefits of higher amounts added beside their 'amount too low' explanation (new anchor, Discussion, 2nd paragraph; statement, plain, grade reasoning, a how-point); the methods also name a follow-up, so the anchor at Study procedure no longer says they describe none (narrowed to the paper's words) and the limits say 'the abstract (at 4 weeks) and the methods name a follow-up' (new anchor, Study design, 3rd paragraph); the plain says the oils' ratings fell more than with no oil and that CBD did 'not clearly' do better; the 'but' line and a card say a bigger fall in stress, the card in one German trial; the rate line gives only the grade's reasons."),
 "cl_benzo_dementia": (CL / "benzodiazepines.json", {
   "statement": [
    ("In their main adjusted analyses all six studies read find somewhat more dementia in at least some groups of people who had used them,",
     "In their adjusted analyses all six studies read find somewhat more dementia in at least some groups of people who had used them (in Rotterdam in one group only, with no link overall),"),
    ("(printed as 12.8%, a share of those who had used them;", "(printed as 12.8%, which matches a share of those who had used them;"),
    ("and the highest cumulative amount of anxiolytics went with more dementia (1.33, 1.04 to 1.71; 1.05, 0.83 to 1.33, at the lower amount);",
     "and anxiolytic use above the median cumulative amount went with more dementia (1.33, 1.04 to 1.71; 1.05, 0.83 to 1.33, in the lower half);"),
    ("which the authors say suggests that confounding by the reason for prescribing might have influenced the anxiolytic result.",
     "which the authors say suggests that confounding by the reason for prescribing might have influenced the anxiolytic result, though they note that Z-drugs, usually prescribed for sleep, also gave higher estimates at the higher cumulative amount.")],
   "plain": [
    ("The people with the largest total of the anti-anxiety types had a rate about a third higher,",
     "People in the upper half of total use of the anti-anxiety types had a rate about a third higher,")],
   "debate.evidence_yes": [
    ("the highest cumulative amount of anti-anxiety benzodiazepines went with more dementia (1.33, 1.04 to 1.71)",
     "anti-anxiety benzodiazepine use above the median cumulative amount went with more dementia (1.33, 1.04 to 1.71)")],
   "debate.evidence_no": [
    ("suggested to them confounding by the reason for prescribing (vom Hofe et al., 2024).",
     "suggested to them that confounding by the reason for prescribing might have influenced the result, though Z-drugs, usually prescribed for sleep, also gave higher estimates at the higher amount (vom Hofe et al., 2024).")],
   "debate.editors_reading": [
    ("a higher estimate only at the highest amount of anti-anxiety types", "a higher estimate only above the median amount of anti-anxiety types")],
   "grade.inconsistency": [
    ("with a higher estimate only at the highest amount of anxiolytics (1.33, 1.04 to 1.71).",
     "with a higher estimate only above the median cumulative amount of anxiolytics (1.33, 1.04 to 1.71).")],
   "grade.dose_response": [
    ("only the highest amount of anxiolytics was raised", "only anxiolytic use above the median cumulative amount was raised")],
   "grade.reasoning": [
    ("a higher estimate only at the highest cumulative amount of anxiolytics (1.33)", "a higher estimate only above the median cumulative amount of anxiolytics (1.33)")]},
   [],
   "Editor's full read (vom Hofe et al. 2024 part): the raised anxiolytic estimate is for use above the median cumulative amount (the paper's 'high cumulative dose', a split at the median), not the 'highest' or 'largest' amount (statement, plain, debate, grade notes and reasoning, a how-point, a card); the opening says Rotterdam found more dementia in one group only, with no link overall; the authors' counterpoint that Z-drugs, prescribed for sleep, also gave higher estimates at the higher amount set beside their reading of confounding by anxiety (statement, debate); the 12.8% 'matches' a share of those who had used them."),
 "cl_psi_addiction": (CL / "psilocybin.json", {
   "statement": [
    ("28 of 37 with severe disorder; all described as Caucasian)", "28 of 37 with severe disorder; all 37 described as Caucasian, one of them also as African)")]},
   [],
   "Editor's full read (Rieser et al. 2025 part): Table 1's ethnicity given whole (one participant also described as African); the frequency note says 'recently finished' withdrawal treatment, as the trial's six weeks allow; a how-point adds that in the Swiss trial urine and blood tests agreed with the self-reported drinking."),
 "cl_opi_heroin_starting_age": (CL / "heroin.json", {
   "statement": [
    ("The United Kingdom shows the same shift among people who inject drugs", "The United Kingdom shows a similar shift among people who inject drugs"),
    ("the median age of people who had started injecting in the past three years rose from 22 in 1990 to 26 in 2008 and 33 in 2019",
     "the median age at first injection, among people surveyed within three years of starting, rose from 22 for those who started in 1990 to 26 in 2008 and 33 in 2019")],
   "plain": [
    ("The authors warn that people new to injecting may be missed because they use these services less, and that",
     "The authors warn that people new to injecting may be missed because they use these services less, which would make the ages found too high and may partly explain their rise, and that")]},
   [],
   "Editor's full read (Lewer et al. 2022 part): the age at first injection is by year of starting, among people surveyed within three years of it, as the paper's method says; 'a similar shift' for a different first step; the short answer and a heroin card name England, Wales and Northern Ireland for the 1990 to 2019 series instead of 'UK', and the short answer compares the new starters with 1998; the plain and the card give the authors' limit that under-counted newcomers would make the ages too high and may partly explain their rise."),
}

LINES = {
 "w1706_simple.json": {
  "cl_can_cbd_stress_placebo": {
   "but": [(None, "Students on either oil rated their stress lower than those who took nothing,",
            "Students on either oil reported a bigger fall in stress than those who took nothing,")],
   "how": [(3, "and the authors say a higher amount might act differently.", "and the authors say a higher amount might act differently, or might not.")],
   "rate": [(None, "Low: a randomised trial with a blinded dummy oil, but only one, with about 110 students in the key comparison, some planned results not reported, and one oil for one month.",
             "Low: one randomised trial with a blinded dummy oil, but about 110 students in the key comparison, too few to rule out a small extra effect, and some planned results not reported.")]},
  "cl_benzo_dementia": {
   "how": [(0, "but people with the largest total of anti-anxiety types had a rate about a third higher, which the authors think may reflect why those pills were prescribed;",
            "but people in the upper half of total use of anti-anxiety types had a rate about a third higher, which the authors say might reflect why those pills were prescribed;")]},
 },
 "w1707_simple.json": {
  "cl_psi_addiction": {
   "freq.note": [(None, "One Swiss trial of 37 adults who had just finished alcohol withdrawal treatment;",
                  "One Swiss trial of 37 adults who had recently finished alcohol withdrawal treatment;")],
   "how": [(3, "and people reported their own drinking.", "and people reported their own drinking; in the Swiss trial, urine and blood tests agreed.")]},
  "cl_opi_heroin_starting_age": {
   "short": [(None, "Not in UK surveys: people new to injecting were typically 22 in 1990 and 33 in 2019, and a model suggests far fewer start each year.",
              "Not in surveys from England, Wales and Northern Ireland: newcomers to injecting were typically 22 in 1990, 33 in 2019; a model suggests far fewer started in 2019 than 1998.")]},
 },
}

TF = {
 "w1706_simple.json": [
  ("cannabis", "Stressed students who took an oil with no CBD in it rated their stress lower than students who took nothing.",
   {"statement": ("Stressed students who took an oil with no CBD in it rated their stress lower than students who took nothing.",
                  "In a German trial, stressed students given an oil with no CBD in it reported a bigger fall in stress than students given nothing."),
    "why": ("In a German trial of stressed students, scores fell more with a dummy oil than with no oil, about as much as with CBD oil.",
            "Their stress scores fell more with the dummy oil than with no oil, and about as much as with CBD oil.")}),
  ("benzodiazepines", "Studies have shown that Valium-type pills cause dementia.",
   {"why": ("only the largest totals of anti-anxiety types went with more dementia", "only the upper half of total use of anti-anxiety types went with more dementia")}),
 ],
 "w1707_simple.json": [
  ("heroin", "In UK surveys of people who inject drugs, mostly heroin, people starting to inject in 2019 were older than those starting in 1990.",
   {"statement": ("In UK surveys of people who inject drugs, mostly heroin,", "In surveys from England, Wales and Northern Ireland of people who inject drugs, mostly heroin,"),
    "why": ("The typical age at first injection rose from 22 to 33 in England, Wales and Northern Ireland. People new to injecting may be under-counted.",
            "The typical age at first injection rose from 22 to 33. People new to injecting may be under-counted, which the authors say would push these ages up.")}),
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
            if f == "grade.reasoning":
                c["grade"]["reasoning"] = rep(c["grade"]["reasoning"], o, n, f"{cid}.{f}")
            elif f.startswith("grade."):
                dom = c["grade"]["domains"][f.split(".", 1)[1]]
                dom["note"] = rep(dom["note"], o, n, f"{cid}.{f}")
            elif f.startswith("debate."):
                k = f.split(".", 1)[1]
                c["debate"][k] = rep(c["debate"][k], o, n, f"{cid}.{f}")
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
                if f == "freq.note": L["freq"]["note"] = rep(L["freq"]["note"], o, n, f"{cid}.{f}")
                elif i is None: L[f] = rep(L[f], o, n, f"{cid}.{f}")
                else: L[f][i] = rep(L[f][i], o, n, f"{cid}.{f}[{i}]")

for fn, items in TF.items():
    p = H / fn
    d = out.setdefault(p, json.load(open(p, encoding="utf-8")))
    for page, st, fs in items:
        hits = [i for i, t in enumerate(d["tf"][page]) if t["statement"] == st]
        if len(hits) != 1: sys.exit(f"card {page}: {len(hits)} matches for {st[:60]!r}")
        for f, (o, n) in fs.items():
            d["tf"][page][hits[0]][f] = rep(d["tf"][page][hits[0]][f], o, n, f"card {page}.{f}")

for fn in ("w1706_simple.json", "w1707_simple.json"):
    for cid, L in out[H / fn]["claims"].items():
        print(cid, "q", len(L["q"].split()), "short", len(L["short"].split()), "words; how", len(L["how"]), "how_src", len(L["how_src"]))

for p, d in out.items():
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
    print("wrote", p.relative_to(R))
