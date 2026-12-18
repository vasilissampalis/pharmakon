# Writer 1706, h37: fix pass after checker 1716 (run once from the repository root with python3 -I).
import json
CF = "data/claims/_incoming/v65_w1706.json"
SF = "data/verification/v65/h37/w1706_simple.json"
PF = "data/claims/_incoming/patch_v65_w1706_fix.json"
cl = json.load(open(CF)); sm = json.load(open(SF))
by = {c["id"]: c for c in cl}

def rep(c, field, old, new):
    assert c[field].count(old) == 1, (c["id"], field, old)
    c[field] = c[field].replace(old, new)

WS = "PMC full text PMC12664194 (open access), /home/claude/v65-scratch/h37/text/winkler_2025/pmc.txt, all sections and tables"
HS = "PMC full text PMC11218055 (open access), /home/claude/v65-scratch/h37/text/hofe_2024/pmc.txt, all sections and tables"
def A(ref, src, loc, locate, ext, role="qualifies"):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": ext, "role": role, "anchor_status": "ai-located",
            "located_by": "AI reader 1706 (v65 writer), from the PDF", "located_on": "2026-12-18", "source_read": src}

# ---- cl_can_cbd_stress_placebo
c = by["cl_can_cbd_stress_placebo"]
c["evidence"] += [
 A("winkler_2025", WS, "Discussion, 6th paragraph", "CBD oil in its original packaging provided by the manufacturer",
   "To convey the notion of a valid treatment, the CBD oil was a commercially available product in the manufacturer's original packaging, and the placebo oil was delivered in an identical manner; participants received an individual schedule and instructions and took the first dose under the investigator's supervision."),
 A("winkler_2025", WS, "Conclusions, 1st paragraph", "psychosocial distress are predominantly accounted for by placebo effects",
   "The authors conclude that the effects of under-the-tongue low-dose CBD oil on perceived stress and psychosocial distress are mostly explained by placebo effects, and that the popularity of such over-the-counter products can be explained by the moderate effects seen against no treatment."),
 A("winkler_2025", WS, "Abstract, Methods", "administered 3 times (before, after intervention, 4 weeks follow-up)",
   "The abstract states that measures of psychological distress were given 3 times: before, after the intervention and at a 4-week follow-up. Editors' search of the full text: the Results and Tables 2 and 3 give only the before and after measures; 'side effects' appears only in the Methods (Study procedure) and 'follow-up' only in the abstract."),
]
rep(c, "statement", "an identical-looking dummy oil of hemp seed oil, or no oil",
    "a dummy oil of hemp seed oil without CBD, handed out in the same way as the CBD oil in its original packaging, or no oil")
rep(c, "statement", "The authors conclude that the benefit of the low-dose oil is mostly a placebo effect;",
    "The authors conclude that the effects of the low-dose oil on stress and distress are mostly explained by placebo effects;")
rep(c, "statement", "a 4-week follow-up is named in the abstract and side effects were asked about, but neither is reported in the paper's results.",
    "the abstract names a 4-week follow-up, and side effects were asked about on day 30, but the paper gives no results for either.")
c["comparator"] = "Pure hemp seed oil without CBD, delivered in the same way as the CBD oil in its original packaging (double-blind), and a no-treatment group given the same information and questionnaires (open)"
c["version"] = "0.2.1"
c["changelog"].append({"version": "0.2.1", "date": "2026-12-18",
  "change": "Fix pass after checker 1716: the dummy oil's packaging, the authors' placebo conclusion and the abstract's unreported 4-week follow-up re-anchored at their own paragraphs (three new anchors); comparator and limits worded to them; 'but' line says the students rated their stress lower."})
json.dump(cl, open(CF, "w"), indent=1, ensure_ascii=False); open(CF, "a").write("\n")

s = sm["claims"]["cl_can_cbd_stress_placebo"]
s["but"] = "Students on either oil rated their stress lower than those who took nothing, so CBD oil can seem to work; the authors put that down mostly to the placebo effect."
s["how"][1] = "Anxiety, sleep and well-being improved over the month in all three groups, with no clear difference between them."

# ---- cl_benzo_dementia: patch for claim_patch.py (the claim is in data/claims/benzodiazepines.json, version 0.6.0)
patch = [{
 "claim": "cl_benzo_dementia",
 "expect": {"version": "0.6.0"},
 "replace": [
  ["statement", "(1.17, 0.96 to 1.41, against 0.92, 0.70 to 1.21, neither significant)",
   "(1.17, 0.96 to 1.41, against 0.92, 0.70 to 1.21, in the abstract; neither significant)"],
  ["statement", "The authors conclude that use was not associated with increased dementia risk, note that",
   "The authors conclude that use was not associated with increased dementia risk but that possible effects of particular types and the signs on scans may warrant further study, note that"],
  ["plain", "Only the people with the largest total of the anti-anxiety types had a higher rate, about a third higher, and on repeated brain scans",
   "The people with the largest total of the anti-anxiety types had a rate about a third higher, which the authors think may reflect why those pills were prescribed, and on repeated brain scans"]
 ],
 "evidence_add": [
  A("hofe_2024", HS, "Abstract, Results", "Risk estimates were somewhat higher for any use of anxiolytics than for sedative-hypnotics",
    "The abstract gives, for any use against never use, anxiolytics HR 1.17 (0.96–1.41) against sedative-hypnotics 0.92 (0.70–1.21), and counts 2697 (49.5%) of 5443 as having used benzodiazepines in the 15 years before baseline (the Results section gives 2701, 49.6%)."),
  A("hofe_2024", HS, "Conclusions, 1st paragraph; Abstract, Conclusions", "benzodiazepine use was not associated with increased dementia risk, but potential class-dependent",
    "The authors conclude that benzodiazepine use was not associated with increased dementia risk, but that possible class-dependent adverse effects and links with subclinical markers of neurodegeneration may warrant further investigation."),
 ],
 "bump": "patch",
 "change": "v65 fix pass (writer 1706) after checker 1716: the abstract's anxiolytic and sedative-hypnotic estimates and count, and the authors' conclusion, re-anchored at the abstract and Conclusions (two new anchors); the conclusion now carries its call for further study; the plain paragraph no longer says 'only' for the highest amount of anti-anxiety types and gives the authors' caution that it may reflect why the pills were prescribed."
}]
json.dump(patch, open(PF, "w"), indent=1, ensure_ascii=False); open(PF, "a").write("\n")

sm["tf"]["benzodiazepines"].append({
 "claim": "cl_benzo_dementia",
 "statement": "In a Rotterdam study, counting benzo prescriptions filled right up to a dementia diagnosis made a link to dementia appear.",
 "answer": True,
 "why": "Counting use only up to the start, there was no overall link; counting up to diagnosis, the rate was about a fifth higher. The authors say this fits prescriptions following early dementia."})
json.dump(sm, open(SF, "w"), indent=1, ensure_ascii=False); open(SF, "a").write("\n")
print("ok")
