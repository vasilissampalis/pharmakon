"""Writer 1405 fix pass after checker 1415 (h31): carries corrections through statements, adds new anchors. python3 -I scripts/editor/w1405/fixpass.py"""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
P = ROOT / "data/claims/_incoming/v65_w1405.json"
C = {c["id"]: c for c in json.load(open(P, encoding="utf-8"))}
SRC = {"walker_2018": "PMC open-access full text, PMC6267913 (pmc.txt: every section, Tables 1 and 2; figures not available as text)",
       "conner_2021": "PMC open-access full text, PMC8190695 (pmc.txt: every section and the Table; figures and supplement not available as text)",
       "burtch_2021": "PMC open-access full text, PMC7875688 (pmc.txt: every section, Tables 1 to 3; figure and appendix not available as text)"}
def A(ref, loc, locate, ext, role="supports"):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": loc, "locate": locate, "extracted": ext, "role": role,
            "anchor_status": "ai-located", "located_by": "AI reader 1405 (v65 writer), from the PMC full text (fix pass)", "located_on": "2026-12-18", "source_read": SRC[ref]}
def rep(c, field, old, new):
    assert old in c[field], (c["id"], field, old[:60]); c[field] = c[field].replace(old, new)

# ---------- walker
w = C["cl_coc_crack_sentences_deterrence"]
if not any("fix pass" in e["located_by"] for e in w["evidence"]):
    w["evidence"].append(A("walker_2018", "Methods > Statistical analysis, 1st paragraph", "All models are adjusted for age",
        "Three identical multivariable logistic models per law, one for each drug; past-12-month use as a binary outcome; regressions weighted for the complex survey design; a Z-test compares coefficients across models. All models are adjusted for age, race, gender, marital status, education level and income level, and for past-year use of alcohol, tobacco and marijuana."))
rep(w, "statement", "showed no clear fall (odds ratio 0.72, SE 0.153; P = 0.13 in the abstract)", "showed no clear fall (odds ratio 0.72, SE 0.153, not marked significant)")
rep(w, "statement", "every model was adjusted for age, race, sex, marital status", "every model was weighted for the survey design and adjusted for age, race, sex, marital status")
rep(w, "statement", "the far harsher crack penalties went with no greater drop in crack use than in drugs the law left alone, and the authors note that if anything prescription drug misuse fell more than crack use.",
    "the authors write that all three declined to similar degrees, so the far harsher crack penalties went with no clearly greater drop in crack use than in drugs the law left alone, and that if anything prescription drug misuse fell more than crack use.")
rep(w, "statement", "crack use did not rise (0.75, SE 0.167, no significant change), powder cocaine use fell although its sentences had not changed (0.81, SE 0.074), and prescription drug misuse did not change (1.00).",
    "crack use showed no clear change (0.75, SE 0.167), where the authors had expected a rise; powder cocaine use fell although its sentences had not changed (0.81, SE 0.074); prescription drug misuse showed no clear change (1.00); and the changes did not differ statistically between drug forms.")
rep(w, "statement", "they did not test what drove the changes, naming awareness of harms, switching to other drugs, and the price and supply of cocaine as possibilities.",
    "they did not examine other explanations, such as switching to other drugs, availability, purity or cost, and cannot rule them out.")
rep(w, "statement", "so people in prison are missing (the authors argue that this and under-reporting would, if anything, have exaggerated a fall in crack use, making their null finding conservative); the 1985 crack measure was built from lifetime freebase use plus past-year cocaine use and may overstate crack use that year; state laws were not accounted for; one national observational study, and the authors ask for replication in other data and countries.",
    "so people in prison are missing (the authors reason that under-reporting and imprisonment would have produced larger falls in cocaine use, which were not seen, and judge that these biases did not substantially influence the results); the 1985 crack measure was built from lifetime freebase use plus past-year cocaine use and may overstate crack use that year, which the authors judge likely minimal; state laws were not accounted for; one national observational study.")
rep(w, "plain", "fell at least as much.", "fell by similar amounts.")
rep(w, "plain", "When the gap was narrowed in 2010, crack use did not rise,", "When the gap was narrowed in 2010, crack use showed no clear rise,")
rep(w, "magnitude", "not significant (P = 0.13 in the abstract); powder cocaine 0.59 (0.080), P < 0.01; prescription sedative or tranquilizer misuse 0.42 (0.078), P < 0.01.",
    "not marked significant; powder cocaine 0.59 (0.080), marked P < 0.01; prescription sedative or tranquilizer misuse 0.42 (0.078), marked P < 0.01.")
rep(w, "magnitude", "powder 0.81 (0.074), P = 0.02;", "powder 0.81 (0.074), marked ** in Table 2;")
w["grade"]["domains"]["risk_of_bias"]["note"] = w["grade"]["domains"]["risk_of_bias"]["note"].replace(
    "The authors argue the expected biases would favour finding a fall, which supports the direction of the null finding but does not remove the design's weakness.",
    "The authors reason that under-reporting and imprisonment would have produced larger falls, which were not seen; that does not remove the design's weakness.")

# ---------- mccabe
m = C["cl_mph_teen_stimulants_cocaine_meth"]
rep(m, "statement", "; for past-year use it was 1.93 (1.19 to 3.13), a result the authors' own significance threshold (P at most .001) would not count.", "; for past-year use it was 1.93 (1.19 to 3.13).")
rep(m, "statement", "The authors read the similar rates in treated teenagers as suggesting a potential protective effect, given that ADHD itself is linked with more illicit stimulant use; the study had no group of untreated teenagers with ADHD, so it does not test that.",
    "The authors read the similar rates in treated teenagers as suggesting a potential protective effect, given evidence of elevated illicit stimulant use among people with ADHD; the comparison was with population controls (classmates), so a protective effect was not tested directly.")
rep(m, "plain", "The authors think the medicine might even protect, because ADHD itself goes with more drug use, but this study had no untreated teenagers with ADHD to test that.",
    "The authors think the medicine might even protect, because ADHD itself goes with more drug use, but the comparison was with classmates, so that was not tested directly.")
rep(m, "magnitude", " Significance threshold stated as two-sided α ≤ .001.", "")
g = m["grade"]
g["reasoning"] = g["reasoning"].replace("the authors' reading of a possible protective effect is not adopted, because the study had no untreated teenagers with ADHD.",
    "the authors' reading of a possible protective effect is not adopted, because the comparison was with population controls (classmates), not a test of treatment.")
g["domains"]["risk_of_bias"]["note"] = g["domains"]["risk_of_bias"]["note"].replace("the comparison group is classmates without treatment or misuse, not untreated teenagers with ADHD, so confounding by who gets treated is not addressed.",
    "the comparison group is population controls (classmates), so confounding by who gets treated is not addressed.")
g["reasoning"] = g["reasoning"].replace("(other designs, mostly treated against untreated children with ADHD)", "(other designs and comparisons)")
assert "untreated" not in json.dumps(m)

# ---------- rideshare (Conner and Burtch)
r = C["cl_alc_rideshare_crashes_binges"]
if not any("fix pass" in e["located_by"] for e in r["evidence"]):
    r["evidence"] += [
     A("conner_2021", "Abstract, Results", "rideshare use was associated with a significant, geographically linked reduction",
       "The abstract reports that rideshare use was associated with a significant, geographically linked reduction in impaired driving convictions between January 2014 and December 2019 (incidence rate ratio 0.76, 95% CI 0.73-0.78; P < .001).", "qualifies"),
     A("conner_2021", "Results > Uber Regression Results, 2nd paragraph", "the nights with highest arrests resulting in impaired driving convictions",
       "Friday and Saturday nights are described as the nights with highest arrests resulting in impaired driving convictions; convictions on those nights decreased significantly (rate ratio 0.72, 95% CI 0.70-0.74)."),
     A("burtch_2021", "Methods > Data, 1st paragraph", "We examine two such questions",
       "Alcohol data come from the Behavioral Risk Factors Surveillance Survey (BRFSS), collected in the Selected Metropolitan Area Risk Trends program of the Centers for Disease Control and Prevention: annual counts of answers for selected metropolitan areas. Two questions are used: any drinking in the prior 30 days and binge drinking in the past week; counts are reported only where at least 50 responses were obtained, so areas enter and leave the sample. (The Table 1 note defines binge drinking over the prior 30 days.)"),
     A("burtch_2021", "Methods > Statistical Analysis, 1st paragraph", "We address this selection problem by employing a difference-in-differences approach",
       "Uber may have selectively entered markets with heavy or growing drinking; the authors address this with a difference-in-differences approach, comparing the change in alcohol consumption before and after Uber entered an area with the change in areas Uber had yet to enter: Poisson regression with location and time fixed effects, standard errors clustered by area, and BRFSS respondent counts as an exposure term."),
     A("burtch_2021", "Results > Robustness and Sensitivity Results, 1st paragraph", "The leading, or preperiod, estimates are uniformly small and statistically insignificant",
       "In high-density areas, binge-drinking estimates for the years before Uber's entry (t-7 to t-3, against the 2 years before entry) are uniformly small and statistically insignificant with 90% confidence intervals, which the authors read as no violation of the parallel trends assumption; the association with binge drinking persists in the years after entry (t+1 to t+5)."),
     A("burtch_2021", "Discussion > Limitations, 3rd paragraph", "Our findings may be vulnerable to time-varying unobserved confounds",
       "The authors write that their findings may be vulnerable to time-varying unobserved confounds correlated with both Uber's entry and binge drinking, which they judge unlikely; and that the sample is potentially not representative because of the CDC's sampling criteria, the reported areas being almost uniformly larger and more densely populated.", "qualifies")]
rep(r, "statement", "all 23,491 motor vehicle crash injuries in people over 16 seen at the area's only two level 1 trauma centres", "all 23,491 motor vehicle crash injuries in people aged 16 and over seen at the area's only two level 1 trauma centres")
rep(r, "statement", "crash injuries at the peak hours of Friday and Saturday nights fell 23.8% (from 0.26 to 0.21 an hour) and were otherwise unchanged; in a model with year, month, weekday, day or night and miles driven, more Uber rides went with fewer crash injuries (incident rate ratio 0.33, 95% CI 0.17 to 0.67, per 1000 indexed rides), while Google search volume for Uber and Lyft showed no significant link.",
    "crash injuries at the peak hours of Friday and Saturday nights, the nights with the most arrests leading to impaired-driving convictions, fell 23.8% (from 0.26 to 0.21 an hour) and were otherwise unchanged; more Uber rides went with fewer crash injuries (incident rate ratio 0.33, 95% CI 0.17 to 0.67, per 1000 indexed rides).")
rep(r, "statement", " As the authors describe their maps, convictions fell most in the city core, where Uber rides were densest, and stayed flat or rose in outlying areas.", " The geographic distribution of the arrests shifted from Houston's core to outside it after 2014.")
rep(r, "statement", "a before-and-after comparison in which other changes over the same years may play a part; lower-level trauma centres not included; no data from Lyft; the authors note that earlier studies disagree, some finding more crashes with ride services.",
    "a before-and-after comparison in which other changes over the same years may play a part; lower-level trauma centres not included; no data from Lyft.")
rep(r, "statement", "The share of people who drank at all did not change significantly (above-median", "The share of people who drank at all showed no clear change (above-median")
rep(r, "statement", "in the less dense areas it did not change (−0.12, −1.31 to 1.07)", "in the less dense areas it showed no clear change (−0.12, −1.31 to 1.07)")
rep(r, "statement", "the paper gives the binge-drinking window both as the past week (Methods) and the past 30 days (Table 1 note); the abstract prints the less dense areas' result for any drinking with the denser areas' figures; changes timed with Uber's arrival that were not measured cannot be ruled out; the authors say the reasons for the rise in binge drinking are not clear.",
    "the paper gives the binge-drinking window both as the past week (Methods) and the past 30 days (Table 1 note); changes timed with Uber's arrival that were not measured cannot be ruled out (the authors judge this unlikely); no individual-level data; the authors say the reasons for the rise in binge drinking are not clear.")
rep(r, "plain", "Did ride apps like Uber only make nights out safer? Not only.", "Did ride apps like Uber make nights out safer? Partly, and not only that.")
rep(r, "plain", "while the share who drank at all did not change.", "while the share who drank at all showed no clear change.")
r["grade"]["domains"]["inconsistency"]["note"] = "The two studies measure different outcomes and do not contradict each other."
for c in C.values():
    c["version"] = "0.1.1"
    if not any(x["version"] == "0.1.1" for x in c["changelog"]):
        c["changelog"].append({"version": "0.1.1", "date": "2026-12-18", "change": "Fix pass after checker 1415 (AI reader 1405): corrected anchors carried through statement, plain, magnitude and limits; parts not carried re-anchored at the source or removed; non-significant results worded as no clear difference."})
json.dump(list(C.values()), open(P, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
open(P, "a").write("\n")
print("ok")
