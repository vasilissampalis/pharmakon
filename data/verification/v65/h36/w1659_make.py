#!/usr/bin/env python3
"""Writer 1659, batch h36: builds v65_w1659.json (2 new answers), patch_v65_w1659.json (2 patches),
w1659_simple.json and the four slim cards. Run from the repository root with python3 -I."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
D = "2026-12-18"
BY = "AI reader 1659 (v65 writer), from the PMC full text"
W = "AI reader 1659 (v65 writer)"


def a(ref, loc, locate, ext, role="supports", src=None):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": ext, "role": role, "anchor_status": "ai-located", "located_by": BY, "located_on": D,
            "source_read": SRC[ref]}


SRC = {
    "lightwood_2009": "PMC full text PMC2967202 (Circulation; author manuscript), all sections and Table 1",
    "joshi_2024": "PMC full text PMC11521503 (Medical Cannabis and Cannabinoids), all sections and Table 1",
    "xu_2025": "PMC full text PMC12448000 (AJPM Focus), all sections and Tables 1 to 6",
    "tucci_2017": "PMC full text PMC5977397 (Journal of Bone and Mineral Research; author manuscript), all sections",
}

def dom(n, note=""):
    return {"levels": n, "note": note}

# ---------------------------------------------------------------- myth 1: smoke-free laws and heart attacks
L = "lightwood_2009"
smoke = {
 "id": "cl_nic_smokefree_heart_attacks",
 "substance": "nicotine",
 "section": 10,
 "statement": (
  "Strong smoke-free laws, which made public places and workplaces 100% smoke-free, were followed by fewer hospital admissions "
  "for heart attack, and the fall grew the longer a law had been in force, in a meta-analysis of before-and-after studies of laws in "
  "North America and Europe (Lightwood & Glantz, 2009, Circulation; funded by the US National Cancer Institute, which played no role "
  "in the research; no competing interests declared). The authors pooled the first such study (Helena, Montana, published in 2004), "
  "9 papers published after it and 3 studies reported only at meetings (Ireland, Massachusetts and France), with data from five "
  "countries in all; the studies' own falls in heart attack rates ranged from 11% (Italy and Ireland) to 40% (Montana). Two places "
  "(Pueblo, Colorado, and Piedmont, Italy) each gave two overlapping reports, which were treated as independent. Pooled with a "
  "random-effects model, the rate of heart attack admissions after a law was 0.81 times the rate before (95% CI 0.78 to 0.85), about "
  "19 in 100 fewer (editors' calculation). The studies differed more than chance would explain; the length of follow-up after the law "
  "accounted for 76% of that difference, the rate falling further with every month a law had been in force (log rate ratio down 0.0113 "
  "a month, P < .0005), and the fitted line started at no change (intercept not significantly different from zero), so the fall built "
  "up over time rather than appearing at once. Standardised to 12 months after each law, the pooled rate ratio was 0.83 (0.80 to 0.87), "
  "about 17 in 100 fewer admissions (editors' calculation), with differences between studies still larger than chance; the authors "
  "describe the fall from their fitted trend as about 15% in the first year, reaching about 36% at three years, the limit of the data "
  "then available, and the falls appeared slightly larger in the United States than in Europe and Canada. A funnel plot and Begg's test "
  "did not suggest publication bias. In a simulation model with stated assumptions, the authors found the size of the fall consistent "
  "with plausible estimates of the extra heart attack risk to a person from second-hand smoke, most closely with a relative risk of "
  "about 1.95 from a study that measured cotinine, a marker of smoke exposure, in the blood, higher than the roughly 30% raised risk of "
  "earlier studies based on what people reported; this is a model, not a measurement. The authors conclude that strong smoke-free laws "
  "produce rapid and substantial falls in heart attacks; that wording is causal, while the studies are natural experiments. Limits: "
  "before-and-after comparisons of whole communities, not trials, so other changes at the same time cannot be ruled out (editors' note); "
  "two studies (Scotland and Piedmont, Italy) had not allowed for possible trends already under way, and adjusting for them, like the "
  "other sensitivity analyses, did not noticeably change the results; apart from one small study, the studies had no reliable data on "
  "whether the people admitted smoked, so the fall cannot be split between people who smoke and people who do not; population "
  "measurements of second-hand smoke before and after the laws were scarce; the model treated its inputs as independent and took them "
  "from observational studies. The heart risk of second-hand smoke itself is graded in another answer (cl_nic_smoke_nearby). "
  "Certainty: low. Status: replicated."),
 "plain": (
  "Did banning smoking in pubs and workplaces cut heart attacks? The studies say it was followed by fewer of them, and quickly. A 2009 "
  "review pooled studies from five countries in North America and Europe that counted hospital admissions for heart attack before and "
  "after strong smoke-free laws. A year after a law, admissions were about 17 in 100 lower, and the fall kept growing the longer the "
  "law was in place: by the review's trend line, about 36 in 100 by three years, as far as the data went. Each place's own fall ranged "
  "from 11 in 100 (Italy, Ireland) to 40 in 100 (Montana). The authors' computer model found a fall this size fits what is known about "
  "the heart risk of breathing other people's smoke. But these were before-and-after comparisons, not trials, so other changes at the "
  "same time could play a part, and the studies mostly did not know whether the people admitted smoked."),
 "population": "Whole communities in North America and Europe (data from five countries) where strong smoke-free laws took effect, studied as natural experiments; studies published or presented from 2004 (Lightwood & Glantz, 2009)",
 "exposure": "Strong (100%) smoke-free laws for public places and workplaces",
 "comparator": "The same community's heart attack admission rate before the law",
 "outcome": "Hospital admissions for acute myocardial infarction (heart attack), as a rate after divided by the rate before the law",
 "relation": "is-associated-with",
 "magnitude": "Pooled rate ratio (random effects) 0.81 (95% CI 0.78 to 0.85); standardised to 12 months 0.83 (0.80 to 0.87), about 17 in 100 fewer admissions (editors' calculation); log rate ratio falling 0.0113 a month (SE 0.002, P < .0005), intercept −0.046 (SE .037, P = 0.242); follow-up explained 76% of between-study variance; about 15% fall in the first year and about 36% at three years by the authors' fitted trend; individual studies 11% (Italy, Ireland) to 40% (Montana); Begg's test P = .09. Simulation: 8 of 48 scenarios within the pooled 95% CI, 28 of 48 overlapping it; best fit with an individual relative risk from second-hand smoke of about 1.95.",
 "evidence": [
  a(L, "METHODS > Study Identification, 1st paragraph",
    "We used PubMed, Science Citation Index and Social Science Citation Index to locate 9 papers",
    "The first paper reporting a drop in heart attacks after a comprehensive smoke-free law (Helena, MT) was published in 2004; PubMed, Science Citation Index and Social Science Citation Index located 9 papers published since then, and 3 studies (Ireland, Massachusetts and France) were reported at meetings. Pueblo, CO gave two reports (through 18 and 36 months after the law) and Piedmont, Italy was used in a study 2 months after the law and alone after 6 months (Piedmont 25% of the cases in the 2-month study); despite overlapping data, these four studies were treated as independent observations."),
  a(L, "(main text), 1st paragraph",
    "Several such laws in North America and Europe have been studied as natural experiments",
    "Laws in North America and Europe were studied as natural experiments estimating the reduction in community heart attack risk, with reductions ranging from 11% (Italy and Ireland) to 40% (Montana); these seemed large against early estimates of an approximately 30% increase in heart disease risk from chronic second-hand smoke exposure, which the authors say may be underestimates because self-reported exposure is misclassified."),
  a(L, "RESULTS > Meta-analysis, 1st and 2nd paragraphs; Figure 2 legend",
    "which yielded a pooled RRAMI of 0.81 (95% CI: 0.78, 0.85)",
    "A random-effects model was used because of significant heterogeneity, giving a pooled ratio of heart attack rates after versus before the law of 0.81 (95% CI 0.78 to 0.85); a funnel plot and Begg's test did not suggest publication bias (P = .09). Some heterogeneity could be due to differences in end points, confounding variables considered, analytical methods, changes in second-hand smoke exposure after the law and duration of follow-up."),
  a(L, "RESULTS > Meta-analysis, 3rd paragraph",
    "The random effects meta-analysis of the resulting values adjusted to 12 months yielded",
    "Duration of follow-up was significantly related to the rate ratio: ln RR fell by 0.0113 a month (SE 0.002, P < .0005); the intercept was not significantly different from 0 (−0.046, SE .037, P = 0.242); follow-up accounted for 76% of the between-study variance. With every study standardised to 12 months after the law, the pooled estimate was 0.83 (95% CI 0.80 to 0.87); significant heterogeneity remained, and after adjustment the reductions appeared slightly larger in the United States than in Europe and Canada."),
  a(L, "DISCUSSION, 1st paragraph",
    "with about a 15% drop during the first year and continuing exponential declines",
    "After adjusting for length of follow-up, the studies gave remarkably consistent benefits: about a 15% drop during the first year and continuing exponential declines, reaching about 36% in 3 years (the limit of currently available data). The zero intercept is consistent with a large New York State study that found no immediate shift in the heart attack rate when the law took effect but a continuous decline afterwards; Bowling Green, OH and Pueblo, CO also showed rates falling with time."),
  a(L, "RESULTS > Simulation Results, 1st and 2nd paragraphs; METHODS > Model Parameters and Distributions > Risk of AMI associated with passive smoking, 2nd to 4th paragraphs",
    "The scenarios that are most consistent with the pooled community risk ratio at one year",
    "Of 48 simulated scenarios, 8 gave point estimates within the 95% CI of the pooled 12-month estimate (0.80 to 0.87) and 28 had intervals overlapping it; those most consistent used an individual second-hand smoke relative risk of 1.95; a dose-response and quitting due to the law were not required for reasonable agreement; sensitivity analyses did not noticeably change the meta-analysis or simulation results. The individual relative risks tried were 1.31 (a meta-analysis of studies mostly based on self-reported exposure) and 1.49, 1.95 and 3.73 (Whincup et al., classified by cotinine measured at baseline). Editors' note: the Discussion's 2nd paragraph gives this risk as 1.94."),
  a(L, "METHODS > Sensitivity Analysis, 1st paragraph",
    "which had not accounted for possible secular trends in AMI",
    "Sensitivity analyses dropped the initial 18-month Pueblo estimate and one Piedmont estimate so that all remaining observations were independent, adjusted for an insignificant trend in baseline heart attack incidence for Scotland and Piedmont, Italy, which had not accounted for possible secular trends, and used non-parametric tests and alternative random-effects estimators."),
  a(L, "DISCUSSION > Limitations, 1st, 2nd and 4th paragraphs",
    "there are no reliable data on smoking status at the time of admission",
    "The largest shortcoming of the simulation is the lack of biomarker-based population exposure to second-hand smoke before and after the laws; most data are self-reported, and cotinine data are mostly limited to restaurant and bar workers. Apart from one study (omitted from the meta-analysis because of small sample size) there are no reliable data on the smoking status of the people admitted, so effects on people who smoke and people who do not cannot be separated. The model's parameters were treated as independent although some may covary, and came from observational studies that may be subject to bias.", role="qualifies"),
  a(L, "DISCUSSION > Conclusion, 2nd paragraph; Abstract, Conclusions",
    "This analysis shows, using data from five countries, that passage of strong smokefree legislation",
    "The authors conclude, using data from five countries, that passage of strong smoke-free legislation produces rapid and substantial benefits in terms of reduced acute myocardial infarctions and that these benefits grow with time."),
  a(L, "Acknowledgments; DISCLOSURES note",
    "work was funded by National Cancer Institute Grant CA-061021. The funding agency played no role",
    "Funded by US National Cancer Institute grant CA-061021; the funder played no role in the design or conduct of the research or preparation of the manuscript; the authors declare no competing interests or conflicts of interest."),
 ],
 "grade": {
  "starting_level": "low",
  "domains": {
   "risk_of_bias": dom(0, "Before-and-after natural experiments in whole communities; two studies had not allowed for trends already under way (adjusting changed nothing) and smoking status of admitted people is unknown. Not rated down because the answer is worded as a fall that followed the laws, a link, with other changes at the same time named as a limit."),
   "inconsistency": dom(0, "Every study found a fall (11% to 40%); the differences in size were mostly (76%) explained by how long after the law each study looked, though some unexplained difference remains."),
   "indirectness": dom(0, "Rated as worded: hospital admissions for heart attack in communities with strong laws in North America and Europe."),
   "imprecision": dom(0, "Pooled interval 0.80 to 0.87 at 12 months."),
   "publication_bias": dom(0, "Funnel plot and Begg's test did not suggest it (P = .09)."),
   "large_effect": dom(0, "Not rated up: before-and-after designs and a fall of about 17 in 100 at a year."),
   "dose_response": dom(0, "The fall grew with time since the law; not rated up, as this is time, not dose."),
   "plausible_confounding": dom(0, "")},
  "certainty": "low",
  "reasoning": "A meta-analysis of observational natural experiments starts low and is not rated down: the answer says the laws were followed by fewer heart attack admissions, a link, and states that before-and-after comparisons cannot rule out other changes at the same time; the authors' causal wording is attributed to them, and the model's fit is called a model. Status replicated: studies from separate places in five countries found falls in the same direction, read here only through this meta-analysis."},
 "status": "replicated",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "New answer for the myth list (round h36): heart attack admissions after smoke-free laws, from Lightwood & Glantz (2009, Circulation), read in the PMC full text; anchors ai-located."}],
 "verification": {"status": "draft", "drafted_by": W, "drafted_on": D},
}
for e in smoke["grade"]["domains"].values():
    if e.get("note") == "": e.pop("note")

# ---------------------------------------------------------------- myth 2: cannabis and glaucoma
J = "joshi_2024"
glau = {
 "id": "cl_can_glaucoma_eye_pressure",
 "substance": "cannabis",
 "section": 12,
 "statement": (
  "Cannabis and its compounds (cannabinoids) lower the pressure inside the eye, the main thing glaucoma treatment aims to lower, but "
  "the effect is short-lived, side effects follow, and there is no well-formulated way to deliver them to the eye, so the evidence is "
  "inadequate to recommend them for routine glaucoma treatment, by a narrative review of clinical studies (Joshi, Mariam & Kamath, 2024, "
  "Medical Cannabis and Cannabinoids; no sponsor or funder; no conflicts of interest declared). Glaucoma is an eye disease marked by "
  "raised eye pressure that can lead to permanent loss of sight; lowering that pressure is the only treatment, and the review gives the "
  "World Health Organization's estimate that it causes 8.5% of blindness, third after cataract and uncorrected refractive errors "
  "(second-hand). Cannabinoids have been studied for glaucoma since the 1970s. Two authors screened 293 records from PubMed and Embase "
  "(to July 2024) and kept 7 papers from 2000 onwards on studies in healthy volunteers or patients, adding a few earlier ones as "
  "representative. All were small, from 6 to 28 people (editors' count from Table 1). In 8 people whose glaucoma resisted the usual "
  "treatments, a synthetic cannabinoid eye drop, given in one eye with the other as control, lowered eye pressure by 15% to 23% within "
  "30 minutes and 20% to 31% at 60 minutes, by strength, but after 2 hours the treated eyes no longer differed significantly from the "
  "control eyes; safety was not reported. In an uncontrolled, unblinded study of 9 people whose open-angle glaucoma did not respond to "
  "usual treatment, given THC by mouth or as cannabis cigarettes, 4 reached their target pressure over 1 to 9 months, with falls of 1 to "
  "5 mm Hg; tolerance possibly developed, and all had side effects that, from the patients' point of view, masked the benefit: "
  "dizziness, light-headedness, sleepiness, dry mouth, confusion, weight gain, anxiety, depression, elation and distorted perception. "
  "In a placebo-controlled crossover study of a single dose in 6 people with raised eye pressure or early glaucoma, THC under the tongue "
  "lowered eye pressure significantly more than placebo, CBD did not, and the higher strength of CBD briefly raised it; one person had a "
  "short, mild panic-like reaction with THC; most side effects were mild and none serious. In 18 people with glaucoma who smoked "
  "cannabis, blood pressure fell and then eye pressure; 8 had anxiety with a fast heartbeat and palpitations, 5 a fall in blood pressure "
  "on standing, all 18 changes in how they felt (hunger, thirst, euphoria, drowsiness, feeling cold) and 9 red eyes and drooping "
  "eyelids; the review explains the fall in eye pressure after smoking by the fall in blood pressure. In 14 healthy adults who regularly "
  "smoked cannabis (11 given cannabis, 3 placebo), eye pressure fell from where it started but not consistently more than with placebo. "
  "The review writes that in early studies the fall in eye pressure came with a fall in blood pressure or with euphoria, both ruling out "
  "long-term use; that no study has shown a benefit clear and large enough to make cannabis medicines even a second- or third-line "
  "choice; that usual glaucoma medicines lower eye pressure on average by 2.49 to 5.61 mm Hg (second-hand); that cannabinoids dissolve "
  "poorly in water, which hampers eye drops, and better formulations are mostly still at the preclinical stage; and that specialist "
  "groups' lack of support a decade earlier for any form of cannabinoids in glaucoma, for lack of efficacy and possible side effects, "
  "seems to hold good today. The studies measured eye pressure or blood flow in the eye over hours to months, not whether people kept "
  "their sight (editors' reading of Table 1). Limits: a narrative review that searched two databases; it set aside harms of non-medical "
  "use; some studies did not give exact changes, so its figures for changes in eye pressure are approximate. This answer is about "
  "cannabinoids as a glaucoma treatment; it does not show that cannabis harms the eyes. Certainty: very low. Status: single study."),
 "plain": (
  "Is weed a good treatment for glaucoma? Not by the research so far. Cannabis and its compounds do lower the pressure inside the eye, "
  "which is what glaucoma treatment aims at, but only for a short time: in one small study, an eye drop made from a lab-made cannabis "
  "compound worked within an hour, and after two hours the difference had gone. In other small studies, smoking cannabis or taking THC "
  "by mouth lowered eye pressure along with blood pressure and brought side effects: anxiety with a racing heart, a drop in blood "
  "pressure on standing, dizziness, confusion and feeling high; in one study, the patients felt the side effects masked the benefit. "
  "There is still no good way to get these compounds into the eye. A 2024 review concludes the evidence is not good enough to recommend "
  "them for routine glaucoma treatment. The studies were all small and short, and measured eye pressure, not whether people kept their "
  "sight."),
 "population": "Healthy volunteers and people with glaucoma or raised eye pressure in clinical studies (6 to 28 people each), 7 papers from 2000 onwards and a few earlier ones, gathered by a narrative review (Joshi et al., 2024)",
 "exposure": "Cannabis smoked, THC or CBD by mouth or under the tongue, THC derivatives, and a synthetic cannabinoid eye drop",
 "comparator": "Placebo, the untreated eye, or the person's own pressure before treatment; usual glaucoma medicines only by the review's account",
 "outcome": "Pressure inside the eye (intraocular pressure), how long the fall lasted, and side effects",
 "relation": "insufficient-evidence",
 "magnitude": "Eye drop (8 patients): falls of 15% and 23% at 30 minutes and 20% and 31% at 60 minutes, no significant difference from the control eye at 2 hours. THC or cannabis, uncontrolled (9 patients): 4 reached target pressure over 1 to 9 months, falls of 1 to 5 mm Hg; all had side effects. Smoked cannabis (18 patients): anxiety with tachycardia and palpitations 8, postural hypotension 5, altered sensorium 18, conjunctival hyperaemia and ptosis 9. Regular cannabis smokers (11 cannabis, 3 placebo): no consistent difference from placebo. Usual medicines 2.49 to 5.61 mm Hg on average (second-hand).",
 "evidence": [
  a(J, "Abstract, Summary and Key Messages",
    "Cannabinoids lower intraocular pressure. However, the effect is short-lived.",
    "Natural and synthetic cannabis derivatives have been studied in glaucoma since the 1970s. Key messages: cannabinoids lower intraocular pressure, but the effect is short-lived; there is a lack of a well-formulated ocular delivery system; the available evidence is inadequate to recommend cannabinoids for the routine treatment of glaucoma."),
  a(J, "Introduction, 1st paragraph",
    "a recent estimate by the World Health Organization ranks glaucoma third in terms of causing",
    "Glaucoma is a progressive condition of the eyes characterised by elevated intraocular pressure, which can result in permanent vision loss; reducing aqueous humor formation and/or enhancing its drainage is the only treatment. A World Health Organization estimate ranks glaucoma third as a cause of blindness (8.5%), after cataract (35.2%) and uncorrected refractive errors (20.3%) (second-hand)."),
  a(J, "Methodology, 1st paragraph",
    "Seven papers, post the year 2000, describing clinical studies of marijuana/cannabinoids",
    "PubMed and Embase searched from inception to July 2024: four hundred and twenty-eight articles (182 PubMed, 246 Embase), 293 after duplicates; two authors independently screened titles and abstracts; 26 papers read in full. Papers from 2000 onwards were considered, with only a few representative earlier papers, as those mainly evaluated inhaled use; animal, cell-line and review papers excluded. Seven papers after 2000 describing clinical studies in healthy volunteers or patients were identified (Table 1). Editors' count from Table 1: the studies had 6 to 28 participants each."),
  a(J, "Discussion > Efficacy Data from Clinical Studies, 2nd paragraph; Table 1, row 'Porcella et al. [37] (2001)'; Discussion > Safety Data from Clinical Studies, 4th paragraph",
    "there was no statistically significant difference between the test and control eyes",
    "The only study of a topical synthetic cannabinoid (a CB1 agonist eye drop; Porcella et al., 2001) was in 8 patients with glaucoma resistant to conventional therapy, one eye treated: the two strengths lowered intraocular pressure by 15% and 23% in the first 30 minutes and by 20% and 31% after 60 minutes; at 2 hours there was no statistically significant difference between test and control eyes, indicating a short duration of action. The study did not report safety."),
  a(J, "Discussion > Efficacy Data from Clinical Studies, 2nd paragraph; Discussion > Safety Data from Clinical Studies, 3rd paragraph; Table 1, row 'Flach [36] (2002)'",
    "all subjects experienced adverse effects that masked the therapeutic benefit from the patients' perspective",
    "Flach (2002): uncontrolled, unmasked, nonrandomised study of 9 patients with open-angle glaucoma not responding to conventional treatment, given oral THC (Table 1 also lists marijuana cigarettes); 4 achieved the target pressure over 1 to 9 months, reductions of 1 to 5 mm Hg; followed for 3 to 36 weeks; besides possible tolerance, all experienced adverse effects that masked the benefit from the patients' perspective: dizziness, light-headedness, sleepiness, dry mouth, confusion, weight increase, anxiety, depression, elation and distorted perception, of varying severity."),
  a(J, "Discussion > Efficacy Data from Clinical Studies, 2nd paragraph; Table 1, row 'Tomida et al. [35] (2006)'; Discussion > Safety Data from Clinical Studies, 4th paragraph",
    "While the IOP reduction with CBD was not significantly different from that obtained with placebo",
    "Tomida et al. (2006): randomised, double-blind, placebo-controlled four-way crossover of single doses of sublingual THC and two strengths of CBD in 6 patients with ocular hypertension or early primary open-angle glaucoma: THC lowered intraocular pressure significantly more than placebo (Table 1: at 2 hours; the text says maximum reductions at 6 to 12 hours), CBD did not differ from placebo, and the higher CBD strength produced a transient increase at 4 hours (Table 1). One patient had a transient, mild panic-like reaction with THC; most adverse events were mild, none serious or severe."),
  a(J, "Discussion > Safety Data from Clinical Studies, 2nd paragraph; Table 1, row 'Merritt et al. [39] (1980)'; Discussion > Potential Mechanisms of Cannabinoids in Glaucoma, 1st paragraph (last two sentences)",
    "reported the occurrence of anxiety with tachycardia and palpitations in 8, postural hypotension in 5",
    "Merritt et al. (1980), 18 patients with glaucoma smoking a marijuana cigarette, single-arm: a fall in blood pressure followed by a fall in intraocular pressure; anxiety with tachycardia and palpitations in 8, postural hypotension in 5, alterations in sensorium (hunger, thirst, euphoria, drowsiness, feeling cold) in 18, bulbar conjunctival hyperaemia and ptosis in 9; hypotension occurred even in a frequent cannabis smoker. The review attributes the fall in intraocular pressure after inhaled cannabis to lowered blood pressure in the ciliary body vessels from peripheral vasodilation."),
  a(J, "Table 1, row 'Mosaed et al. [31] (2020) and [32] (2021)'",
    "Significant lowering of IOP compared with baseline but no consistent difference compared with placebo",
    "Mosaed et al. (2020, 2021): prospective, randomised, double-blind, placebo-controlled study in adult healthy regular cannabis smokers, 11 participants in the test group and 3 in the placebo group, inhaled cannabis: significant lowering of intraocular pressure compared with baseline but no consistent difference compared with placebo."),
  a(J, "Discussion > Efficacy Data from Clinical Studies, 1st paragraph",
    "it was either accompanied by a fall in blood pressure or euphoria",
    "Early studies of oral and intravenous cannabinoids observed a fall in intraocular pressure that was accompanied by a fall in blood pressure or by euphoria, depending on the route and compound, both precluding long-term clinical use in glaucoma; modest benefits and legal or regulatory hurdles probably explain the limited number of studies, the former probably more."),
  a(J, "Discussion > Status of Cannabinoid Use in Glaucoma, 1st paragraph",
    "The studies so far have not been able to provide evidence of an unequivocal benefit",
    "The review states that the studies so far have not provided evidence of an unequivocal benefit large enough to place cannabis derivatives as a second- or third-line option in glaucoma treatment, and that robust data would be the main factor for clinical use."),
  a(J, "Discussion > Status of Cannabinoid Use in Glaucoma, 2nd paragraph",
    "Poor water solubility impairs ocular delivery of the drug on topical administration",
    "Mean intraocular pressure reductions with conventional medications range from 5.61 mm Hg (prostaglandin analogues) to 2.49 mm Hg (carbonic anhydrase inhibitors) (second-hand). The short action of the topical formulation and possible systemic adverse effects of non-topical forms are limitations against existing drugs; poor water solubility impairs delivery to the eye, and special formulations are mostly preclinical; the lack of support expressed by specialist groups a decade ago for any form of cannabinoids in glaucoma, for lack of efficacy and potential adverse effects, seems to hold good today."),
  a(J, "Discussion > Status of Cannabinoid Use in Glaucoma, 3rd paragraph; Discussion > Safety Data from Clinical Studies, 1st paragraph",
    "The search for relevant publications was limited to two databases",
    "Limits stated by the authors: search limited to two databases; effects in non-medical use not considered (the safety section excludes possible harms of non-medical use); some studies lacked precise data on changes in intraocular pressure against control, so mean changes are approximate, which the authors judge unlikely to alter the main conclusion.", role="qualifies"),
  a(J, "Funding Sources; Conflict of Interest Statement",
    "This study was not supported by any sponsor or funder",
    "No sponsor or funder; the authors declare no conflicts of interest."),
 ],
 "grade": {
  "starting_level": "low",
  "domains": {
   "risk_of_bias": dom(1, "A narrative review with no appraisal of its studies; the studies are tiny (6 to 28 people), several uncontrolled or unblinded, and one single-dose; seen through the review's summary."),
   "inconsistency": dom(0, "The studies agree that eye pressure falls briefly; the one controlled study in regular smokers found no consistent difference from placebo, which the answer states."),
   "indirectness": dom(0, "Rated as worded: short-term eye pressure, not sight; the answer says so."),
   "imprecision": dom(0, "No pooled estimate is claimed; the answer says the evidence is inadequate."),
   "publication_bias": dom(0, "Not assessable for a narrative review."),
   "large_effect": dom(0), "dose_response": dom(0), "plausible_confounding": dom(0)},
  "certainty": "very-low",
  "reasoning": "Mostly small uncontrolled or short studies, seen through one narrative review, start low and are rated down once for the review's lack of appraisal and the studies' design, to very low. Rated as worded: cannabinoids lower eye pressure briefly with side effects, and the evidence is inadequate to recommend them for glaucoma; nothing is claimed about sight or about harm to the eyes. Status single study: one review read here; an earlier meta-analysis on the site (cl_can_med_other_conditions) also found too few trials."},
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "New answer for the myth list (round h36): cannabinoids and glaucoma, from Joshi, Mariam & Kamath (2024, Medical Cannabis and Cannabinoids), read in the PMC full text; anchors ai-located."}],
 "verification": {"status": "draft", "drafted_by": W, "drafted_on": D},
}
for k in ("large_effect", "dose_response", "plausible_confounding"):
    glau["grade"]["domains"][k].pop("note", None)

# ---------------------------------------------------------------- myth 3: patch, cannabis laws and sleep
X = "xu_2025"
sleep_add = (
  " A second study, of laws rather than of people, points the same way (Xu & Sturman, 2025, AJPM Focus; no funding; no conflicts "
  "declared). In the American Time Use Survey, a national survey by the US Bureau of Labor Statistics of how people spend their time, "
  "175,493 people aged 18 to 65 in all 50 states and the District of Columbia from 2003 to 2021 were compared before and after their "
  "state's cannabis laws took effect, against states without such laws (a two-way fixed-effects difference-in-differences design, "
  "allowing for differences between states and between years and for age, sex, race, children at home, marriage, work, veteran status, "
  "weekday, holiday and sunset time). Recreational cannabis laws were linked to 5.37 minutes less sleep a night (99% CI 0.91 to 9.83; "
  "5.69 minutes without California) and to falling asleep 7.14 minutes later (3.12 to 11.16), with no significant change in waking "
  "time; medical cannabis laws were not significantly linked to sleep duration (1.79 minutes more), were linked to falling asleep 3.31 "
  "minutes earlier (95% CI 0.69 to 5.93), and to 10.6 minutes more sleep (0.80 to 20.40) only in people aged 18 to 24, which the "
  "authors say is not well understood. The fall with recreational laws was concentrated in people aged 25 and over (6.06 minutes) and "
  "was 6.21 minutes in men against 4.36 in women (not significant); of other activities, only eating and drinking changed, by 1.90 "
  "minutes more (0.45 to 3.35). Event-study checks showed no sign of trends before the laws. The abstract calls this a negative effect "
  "of recreational laws on sleep, but the paper's limits say it does not establish cause, and its conclusion calls the size (about 38 "
  "minutes a week) small and not clinically significant. The authors cite one study suggesting that up to 80% of people who use "
  "cannabis use it for sleep (second-hand). Limits of that study: it measured laws, not cannabis use, so it cannot say whether any change "
  "comes from using cannabis; sleep was reported in a survey, not measured, and sleep quality was not assessed; the design can give "
  "biased, even wrong-signed, estimates when states adopt laws at different times; cross-border access and differences between states' "
  "laws were not captured; with so large a sample, effects too small to matter to a person can be detected.")
sleep_patch = {
 "claim": "cl_can_sleep_midlife_actigraphy",
 "expect": {"version": "0.1.4"},
 "replace": [["statement", "findings may not apply to younger people or to today's higher-potency products.",
              "findings may not apply to younger people or to today's higher-potency products." + sleep_add]],
 "set": {
  "plain": (
   "Does weed help you sleep better? In a US study that followed adults for 35 years, the answer from a sleep monitor was no. When "
   "about 900 people around age 60 wore a wrist monitor for a week, those who had used weed on more days over their lives, and those "
   "who had used it in the past month, had more broken sleep and were awake longer in total after first falling asleep. People using "
   "weed now also slept longer than people who never used, which the authors warn is not the same as sleeping better. Yet on a "
   "questionnaire, people's ratings of their own sleep showed no link with their weed use: the authors suggest people may not notice "
   "poorer sleep, which they did not test. This study shows a link, not that weed caused poor sleep: weed use was self-reported, other "
   "differences between people could still be missed, sleep was measured for only one week, and the people were middle-aged. A second, "
   "national study points the same way for whole populations: in a US survey of about 175,000 adults from 2003 to 2021, after states "
   "legalized weed for recreational use, people there reported about 5 minutes less sleep a night on average and fell asleep about 7 "
   "minutes later, while medical weed laws were not linked to how long people slept. That study did not measure who used weed, the "
   "change was small (the authors call it not clinically significant), and it shows a link, not a cause."),
  "population": "Middle-aged US adults in the CARDIA cohort (Black and White, recruited at ages 18 to 30 in 1985 to 1986 in Birmingham, Chicago, Minneapolis and Oakland), examined at year 35 (2020 to 2022): 891 with wrist actigraphy (mean age 60.7), 1,128 with the Pittsburgh Sleep Quality Index, 1,266 in all; and 175,493 US adults aged 18 to 65 in the American Time Use Survey, 2003 to 2021 (Xu & Sturman, 2025)",
  "exposure": "Self-reported non-medical cannabis use: cumulative cannabis-years over 35 years; recent (past 30-day) use at year 35. In the second study, a state's recreational or medical cannabis law in effect (cannabis use not measured)",
  "comparator": "Fewer cannabis-years; former use and never use. In the second study, the same states before their laws and states without such laws",
  "outcome": "Sleep measured by 7-day wrist actigraphy (duration, sleep percentage, fragmentation, waking after sleep onset) and self-rated sleep quality (Pittsburgh Sleep Quality Index); in the second study, survey-reported minutes of sleep a night and times of falling asleep and waking",
  "magnitude": "Per cannabis-year (adjusted): low sleep percentage OR 1.10 (95% CI 1.06 to 1.14); high fragmentation OR 1.04 (1.01 to 1.08); prolonged waking after sleep onset OR 1.21 (1.10 to 1.34); poor self-rated sleep OR 1.01 (0.98 to 1.04). Unadjusted, prolonged waking: 91.7% (165 of 180) with more than 2 cannabis-years against 68.1% (96 of 141) never use. Recent against never use (adjusted): sleep 0.33 hours longer (0.07 to 0.59); sleep percentage −1.74 points; fragmentation +2.14 points; waking after sleep onset +11.09 minutes (6.03 to 16.16); prolonged waking OR 3.23 (1.44 to 7.27); sleep over 8 hours OR 4.60 (1.81 to 11.70). About 92 in 100 against 68 in 100 (editors' rounding). Xu & Sturman (2025), recreational laws: sleep −5.37 minutes a night (99% CI 0.91 to 9.83), −5.69 without California; falling asleep 7.14 minutes later (99% CI 3.12 to 11.16); waking time not significantly changed; men −6.21, women −4.36 (not significant), aged 25 and over −6.06, aged 18 to 24 +2.71 (not significant); eating and drinking +1.90 minutes (95% CI 0.45 to 3.35). Medical laws: sleep +1.79 (not significant); falling asleep 3.31 minutes earlier (95% CI 0.69 to 5.93); aged 18 to 24 +10.6 (0.80 to 20.40).",
  "grade.domains.inconsistency.note": "One cohort; the authors report that earlier, smaller studies with objective sleep measures generally point the same way, and a US study of state cannabis laws found recreational laws linked to slightly less sleep (Xu & Sturman, 2025).",
  "grade.domains.indirectness.note": "Rated as worded: middle-aged US adults, non-medical use, one week of wrist-monitor sleep. The laws study is indirect for this question (it measured laws, not use, and survey-reported sleep), and is worded as such.",
  "grade.reasoning": "One observational cohort, starting low. As worded, a link between cannabis use and poorer wrist-monitor sleep in middle age, with no difference in self-rated sleep; it cannot show that cannabis caused the poorer sleep, and the authors' reading that people may not notice is attributed to them. A national study of state laws points the same way (slightly less sleep after recreational laws), but it did not measure cannabis use, so it supports the direction without counting as replication. Status single study.",
 },
 "evidence_add": [
  a(X, "Abstract, Methods; METHODS > Study Sample, 1st paragraph",
    "All respondents aged between 18 and 65 years were eligible for this study",
    "The American Time Use Survey, run by the Bureau of Labor Statistics, measures how people in the US allocate their time; respondents come from households in the Current Population Survey; survey weights give nationally representative estimates. Data for all 50 states and the District of Columbia, 2003 to 2021; all respondents aged 18 to 65 years were eligible: 175,493 respondents."),
  a(X, "METHODS > Statistical Analysis, 1st and 2nd paragraphs",
    "A two-way-fixed-effects difference-in-difference regression was estimated using the following specification",
    "Two-way fixed-effects difference-in-differences regression of minutes of sleep on whether a state had a medical or recreational cannabis law, with state and year fixed effects, controls for children aged under 13 in the household, age, sex, marital status, weekday, holiday, race, veteran status, a state sunset time earlier than 6:30PM and employment status, errors clustered by state; analyses with and without California; event-study models to check for pre-existing trends."),
  a(X, "RESULTS, 1st paragraph; Table 3",
    "RCLs were associated with an average reduction in sleep of 5.37 minutes per night",
    "Recreational cannabis laws were associated with an average reduction in sleep of 5.37 minutes per night (99% CI 0.91 to 9.83); excluding California, 5.69 minutes (95% CI 0.89 to 10.49; 157,990 observations); without controls, 4.44. Medical cannabis laws: an increase of 1.79 minutes, not statistically significant."),
  a(X, "RESULTS, 2nd paragraph; Table 6",
    "There were no significant changes in waking-up times in response to either MCLs or RCLs",
    "Recreational laws were associated with falling asleep an average of 7.14 minutes later at night (99% CI 3.12 to 11.16); medical laws with falling asleep 3.31 minutes earlier (95% CI 0.69 to 5.93); no significant change in waking-up times with either."),
  a(X, "RESULTS, 2nd paragraph; Table 4; Table 5",
    "The relationship between RCLs and sleep is most significant for males and for those aged",
    "Recreational laws: 6.2 minutes of sleep lost for males (Table 4: −6.21, one star, which the table note defines as p<0.01, probably a misprint for p<0.1, as in Table 5's note) and 4.36 for females (not significant); aged 25 and over −6.06 (p<0.01), aged 18 to 24 +2.71 (not significant); the relationship is most significant for males and those aged at least 25. Medical laws: 10.6 minutes more sleep only for those aged 18 to 24 (95% CI 0.80 to 20.40). Of other time-use categories, only eating and drinking changed significantly, by 1.90 minutes more (95% CI 0.45 to 3.35)."),
  a(X, "RESULTS, 3rd paragraph",
    "the lack of evidence for pretrends in these figures helps to alleviate concerns",
    "Event studies centred on the years before and after each law showed no change in sleep with medical laws and a reduction with recreational laws that remained stable; the lack of evidence for pre-existing trends helps to alleviate concerns about the parallel-trends assumption."),
  a(X, "DISCUSSION, 2nd paragraph",
    "The observed association between MCLs and increased sleep duration only among those aged",
    "The authors say the association between medical laws and longer sleep in the youngest group is not well understood (the paragraph writes 12 to 24 years; the analysis used 18 to 24); one possible reason medical laws had no overall effect is that insomnia and other sleep disorders are not qualifying conditions in any state with a medical law.", role="qualifies"),
  a(X, "DISCUSSION > Limitations, 1st and 2nd paragraphs",
    "did not directly measure cannabis use or its mode of administration",
    "Limits: two-way fixed-effects models can give wrong-signed, biased estimates when later-treated states are compared with earlier-treated ones; survey-based sleep data rather than objective measures; sleep quality could not be assessed; time trying to fall asleep not separated from time awake on purpose; laws coded by date of passage without dispensary access, enforcement or qualifying conditions; cross-border spillovers not accounted for; cannabis use, mode and formulation not measured, so the findings cannot show whether changes are attributable to cannabis consumption; with a large sample, effects too small to matter for a person may be detected; the paper does not establish causality.", role="qualifies"),
  a(X, "CONCLUSIONS, 1st paragraph; Abstract, Conclusions",
    "This small nonclinically significant effect size also suggests that RCLs and MCLs do not differ",
    "The conclusion describes recreational laws as linked to later sleep onset and an estimated 38 minutes less sleep each week, a small, non-clinically significant effect suggesting that recreational and medical laws do not differ meaningfully for sleep, which could be viewed as a positive for proponents of recreational legalization; the abstract's conclusion states that recreational laws have a negative effect on sleep duration."),
  a(X, "INTRODUCTION, 2nd paragraph",
    "cannabis is commonly used as a sleep therapy, with one study suggesting up to 80%",
    "As of 2021 cannabis was legal for recreational use in 19 states and for medical use in 37; cannabis is commonly used as a sleep therapy, one study suggesting up to 80% of people who use cannabis use it for this purpose (second-hand); evidence also suggests people may substitute it for over-the-counter sleep aids; existing literature suggests it might help people fall asleep sooner but may worsen overall sleep quality (second-hand)."),
  a(X, "Acknowledgments",
    "Funding: None.Declaration of interest: None.",
    "No funding; no declared interests."),
 ],
 "bump": "minor",
 "change": "Round h36 (AI reader 1659, v65 writer): added Xu & Sturman (2025, AJPM Focus), read in the PMC full text: recreational cannabis laws linked to about 5 minutes less sleep a night and later sleep onset across US states, medical laws not linked to sleep duration; a policy study that did not measure use; 11 new anchors (ai-located); plain, magnitude, PECO fields and grade notes updated; certainty unchanged.",
}

# ---------------------------------------------------------------- myth 4: patch, inhalants and bones
T = "tucci_2017"
inh_add = (
  "Sniffing can also do harm slowly. A case report read here (Tucci et al., 2017, Journal of Bone and Mineral Research; funded in part "
  "by Shriners Hospitals for Children and the US National Institute of Diabetes and Digestive and Kidney Diseases; no disclosures) "
  "describes a 28-year-old American office worker who had regularly sniffed a computer duster spray containing 1,1-difluoroethane for "
  "its highs for 3 to 4 years. Over two years he developed difficulty walking, an abnormal gait, pain in the left hip, which became "
  "almost fused, loss of movement in his right forearm and wrist, and bony growths that enlarged the fingers of both hands. His bones "
  "had become abnormally dense (bone density Z-scores of +6.2 at the spine and +4.8 at the femoral neck of the hip; a Z-score of 0 is "
  "average for age, editors' note), and fluoride was high in his blood, urine and bone (16.4 g per kg of bone ash, against about 0.5 to "
  "1.2 normally): skeletal fluorosis, which the authors attribute to the sniffing; the fluoride in his tap water was at acceptable "
  "levels. Six months after he stopped, fluoride in his blood and urine was still raised. Hip surgery in 2012 markedly improved his hip, "
  "and his walk became nearly normal; a later bone biopsy failed because the bone was so hard, and he had a fracture around a screw "
  "from the hip surgery, which healed (the authors' bone-strength model suggests the bone's material was not normal despite its density; "
  "a model, not a measurement). By 2014 he no longer sniffed, walked more normally and was working out, but his bone density was "
  "unchanged three years after he stopped, and the bony growths on his hands had shrunk without disappearing. The authors write that "
  "because the practice seems widespread, particularly among young people, there may be many more such cases; they give no count. They "
  "cite similar bone changes in a 33-year-old man after inhaling a duster spray with the same gas and in a 72-year-old man who inhaled "
  "Freon gas for two years (second-hand). Limits: one person's case, which cannot show how common this harm is. ")
inh_patch = {
 "claim": "cl_inh_sudden_collapse",
 "expect": {"version": "0.1.4"},
 "replace": [["statement", "Certainty: very low. Status: single study.", inh_add + "Certainty: very low. Status: single study."]],
 "set": {
  "plain": (
   "Sniffing gas, aerosols or spray cans is not a harmless cheap high. A 2025 review explains that it can suddenly stop the heart or "
   "breathing, mostly in teenagers and young adults, during or right after sniffing, and it is often fatal. Almost always, something "
   "sets it off: a fright, such as a parent walking in, or hard physical effort. People who collapse alone are often found dead. In one "
   "Australian study the review cites, 38 in 100 people whose heart stopped after sniffing left hospital alive, and how fast CPR and a "
   "defibrillator came mattered most. The review calls it uncommon, but nobody knows how often sniffing ends this way: cases are "
   "under-reported or missed, and the review counts no cases itself. Harm can also build up slowly: in one reported case, a 28-year-old "
   "US man who had sniffed a computer duster spray for 3 to 4 years got fluoride poisoning of his bones. They grew abnormally dense, with "
   "bony growths on his fingers, hip pain and a hip that almost fused; three years after he stopped, his bones were still far too dense. "
   "That is a single case, so it cannot show how often this happens. What to do in an emergency is on the site's emergency page."),
  "population": "Mostly adolescents and young adults who inhale volatile hydrocarbons, as described in a narrative review (Berling & Isbister, 2025) drawing on case reports, coroners' and poisons centre data from Australia, surveys of young people and one Queensland study of out-of-hospital cardiac arrests; and one 28-year-old US man in a case report (Tucci et al., 2017)",
  "exposure": "Inhaling volatile hydrocarbons (butane and propane propellants in deodorant and air freshener cans, spray paint, glue and toluene, lighter fuel and gas canisters), by sniffing, huffing or bagging; in the case report, regular sniffing of a computer duster spray containing 1,1-difluoroethane for 3 to 4 years",
  "outcome": "Sudden collapse (cardiac and/or respiratory arrest) during or straight after use; death; survival after witnessed collapse with immediate CPR and defibrillation; in the case report, skeletal fluorosis (abnormally dense, deformed bones with raised fluoride) and its course after stopping",
  "magnitude": "Berling & Isbister (2025), all figures second-hand from cited studies: Queensland out-of-hospital cardiac arrests linked to inhaled hydrocarbons, 69% survived at the time of arrest and 38% to hospital discharge; Australian inhalant-related deaths 70% to 80% male, median age early to mid-20s; sudden collapse noted in 29% of inhalant-related deaths in one report, witnessed in almost half; 10% to 20% of adolescents in many places have used inhaled hydrocarbons. No rate of collapse per use or per person who sniffs can be given. Tucci et al. (2017), one case: bone density Z-scores +6.2 (lumbar spine), +4.8 (femoral neck), +3.0 (total hip), −0.2 (forearm); bone fluoride 16.4 g/kg ash (normal about 0.5 to 1.2); six months after stopping, plasma fluoride 0.16 mg/L (normal up to 0.08) and 24-hour urine fluoride 18.9 mg/L (normal 0.2 to 3.2).",
  "grade.domains.indirectness.note": "Worded as described: a pattern of events and survival figures from one Australian state, with no rate per use claimed; the bone harm rests on one case report and is worded as one case.",
  "grade.reasoning": "Observational sources start low; seen only through one narrative review that gives other studies' figures second-hand, it is rated down once to very low. Rated as worded: a description of how sudden collapse after inhaling hydrocarbons happens and who it happens to, and that survival is far better when the collapse is witnessed and CPR and defibrillation come at once (one Queensland study, second-hand); no frequency is claimed. The harm itself is not in doubt: deaths have been recorded for decades (see cl_inh_sudden_death); the low rating is about how well its frequency and circumstances are measured. A single case report adds slow bone harm (skeletal fluorosis) after years of sniffing a duster spray; it shows that this can happen, not how often. Status single study: one review read here, with one case report on a different harm.",
 },
 "evidence_add": [
  a(T, "III) Case Report, 1st paragraph; Abstract",
    "this 28-year-old American office worker had been healthy until two years earlier",
    "In 2010 a 28-year-old American office worker, healthy until two years earlier, had developed difficulty walking, an abnormal gait, pain in the anterior left hip, loss of movement of the right forearm and wrist, and progressive deformities including enlargement of bone in both hands; flexion contractures of both hips; marked bony masses along the phalanges of all digits; limited finger joint motion; imaging showed multiple exostoses and ossification of the left hip capsule nearly with ankylosis; serum alkaline phosphatase raised at 227 U/L (normal 40 to 130)."),
  a(T, "III) Case Report, 3rd paragraph",
    "He admitted to regularly sniffing for 3 to 4 years a computer cleaner",
    "Questioned in May 2011, he admitted to regularly sniffing a computer cleaner (Dust Off) for its highs for 3 to 4 years; this stopped 5 months later, in October 2011; the fluoride content of his municipal water was at acceptable levels. DXA bone density Z-scores: +6.2 lumbar spine, +4.8 femoral neck, +3.0 total hip, -0.2 forearm one-third. A similar 2008 report (Little et al.) described a 33-year-old man intoxicated from inhaling a 1,1-difluoroethane duster propellant, with rapid pathologic bone formation months later, attributed to the aerosol use (second-hand)."),
  a(T, "III) Case Report, 4th and 5th paragraphs",
    "The bone F- concentration was markedly elevated at 16.4 gm",
    "In February 2012, left hip arthrotomy for ankylosis; six months later hip function was markedly improved and gait nearly normal. Bone from the femoral exostosis had fluoride of 16.4 g F-/kg of ash (normal about 0.5 to 1.2). Six months after reportedly no longer sniffing, plasma fluoride was still elevated at 0.16 mg/L (normal up to 0.08) and 24-hour urine fluoride at 18.9 mg/L (normal 0.2 to 3.2)."),
  a(T, "III) Case Report, 6th paragraph; IV) Results > C) Finite Element Analysis, 1st paragraph; V) Discussion, 6th paragraph",
    "bone biopsy was unsuccessful due to the extremely hard bone",
    "In January 2013 a transiliac crest bone biopsy was unsuccessful because of the extremely hard bone; later he had severe left hip pain from a pathologic fracture around a femoral screw placed during hip surgery, which healed. The finite element analysis (assuming normal bone material) estimated femoral strength of 11,920 N, about two-fold higher than expected for an average 30-year-old white man; the authors infer that, given his non-traumatic femoral neck fracture, his bone material quality was likely not normal. The Discussion states the femur fractured during the attempted iliac crest biopsy, which differs from the Case Report.", role="qualifies"),
  a(T, "III) Case Report, 9th paragraph; IV) Results > A) Radiographic Features of Skeletal Fluorosis, 2nd paragraph; V) Discussion, 8th paragraph",
    "was doing well, walking more normally, and regularly",
    "In 2014 bone density was essentially unchanged from 2011 and 2012; he no longer sniffed and was doing well, walking more normally and regularly working out; in 2015 he expressed no interest in follow-up. The bony proliferations of the hands decreased and became smoother on later radiographs, but none disappeared. Bone density remained markedly elevated at the spine and hip three years after the huffing stopped; the authors write that skeletal fluorosis is slowly reversible after fluoride intake stops but elevated skeletal mass and fluoride last many years."),
  a(T, "Abstract; V) Discussion, 6th paragraph",
    "this practice seems widespread, particularly in the young, there may be many more",
    "The authors attribute his skeletal fluorosis to inhalation of a commercial duster containing difluoroethane, suggested by periostitis deformans and raised spine and hip bone density and confirmed by raised fluoride in blood, urine and bone; they write that because this practice seems widespread, particularly in the young, there may be many more such cases (no data on how common it is are given)."),
  a(T, "V) Discussion, 4th paragraph",
    "by a 72-year-old man caused numerous hard fixed masses on all extremities",
    "The authors cite earlier reports (second-hand): sudden deaths in young Americans after sniffing volatile hydrocarbons since the 1960s; serious and fatal car crashes from driver unconsciousness after inhaling a difluoroethane duster; periostitis deformans and high serum fluoride after chronic huffing of Freon; and a 72-year-old man who inhaled Freon for two years with numerous hard masses on all limbs and a serum fluoride of 3.9 mg/l."),
  a(T, "Acknowledgments; Supplementary Material, notes",
    "Funded in part by Shriners Hospitals for Children and the National Institute of Diabetes",
    "Funded in part by Shriners Hospitals for Children and the National Institute of Diabetes and Digestive and Kidney Diseases of the US National Institutes of Health (award DK067145); disclosures: none."),
 ],
 "bump": "minor",
 "change": "Round h36 (AI reader 1659, v65 writer): added Tucci et al. (2017, Journal of Bone and Mineral Research), read in the PMC full text: one case of skeletal fluorosis after 3 to 4 years of sniffing a difluoroethane computer duster; 8 new anchors (ai-located); plain, magnitude, population, exposure, outcome and grade notes updated; sudden-collapse facts kept first; certainty unchanged.",
}

# ---------------------------------------------------------------- lines
simple = {"claims": {
 "cl_nic_smokefree_heart_attacks": {
  "q": "Did banning smoking in pubs and workplaces cut heart attacks?",
  "topic": "Myths and facts", "myth_section": "m-policy", "pages": ["nicotine"],
  "short": "Yes, it seems so: a year after strong smoke-free laws, hospital admissions for heart attack were about 17 in 100 lower, in studies from five countries.",
  "but": "These were before-and-after comparisons, not trials, so other changes at the same time cannot be ruled out, and most studies did not know who smoked.",
  "how": [
   "The fall grew the longer a law was in place: by the review's trend line, about 36 in 100 fewer admissions by three years, the limit of the data.",
   "Each place's own fall ranged from 11 in 100 (Italy and Ireland) to 40 in 100 (Montana).",
   "The fall built up month by month rather than appearing the day a law began, and it looked slightly larger in the United States than in Europe and Canada.",
   "In the authors' computer model, a fall this size fits what is known about the heart risk of breathing other people's smoke; that is a model, not a measurement."],
  "how_src": [[L], [L], [L], [L]],
  "rate": "Low: places in five countries all saw a fall, but each study compared heart attacks before and after a law, with no comparison group like a trial's, and the size of the fall differed between places."},
 "cl_can_glaucoma_eye_pressure": {
  "q": "Is weed a good treatment for glaucoma?",
  "topic": "Myths and facts", "myth_section": "m-cannabis", "pages": ["cannabis"],
  "short": "Not as the story goes: in small studies of people with glaucoma, cannabis compounds lowered eye pressure only briefly, with side effects; a 2024 review calls the evidence inadequate.",
  "but": "The studies were tiny, 6 to 28 people each, and measured eye pressure, not whether people kept their sight; the review does not say cannabis harms the eyes.",
  "how": [
   "A lab-made cannabis compound in eye drops lowered pressure within an hour in 8 people with hard-to-treat glaucoma, but after two hours the treated eye no longer clearly differed.",
   "Smoking cannabis lowered blood pressure and then eye pressure; of 18 people with glaucoma, 8 had anxiety with a racing heart and 5 a drop in blood pressure on standing.",
   "In 9 people whose glaucoma did not respond to usual treatment, THC helped 4 reach their target pressure, but all had side effects that, as they saw it, masked the benefit.",
   "Cannabis compounds dissolve poorly in water, so there is still no good eye drop; better forms are mostly at the laboratory stage."],
  "how_src": [[J], [J], [J], [J]],
  "rate": "Very low: one review of a handful of tiny, mostly short studies, several with no comparison group; they measured eye pressure, not sight, and the review searched only two databases."},
 "cl_can_sleep_midlife_actigraphy": {
  "q": "Does weed help you sleep better?",
  "topic": "Myths and facts", "myth_section": "m-cannabis", "pages": ["cannabis"],
  "short": "Not by a sleep monitor. In US adults about 60, more weed use, now or over the years, went with more broken sleep, yet they rated their sleep no worse.",
  "but": "This study shows a link, not that weed caused poor sleep: weed use was self-reported and sleep was measured for one week.",
  "how": [
   "Among people with the most lifetime weed use, 92 in 100 were awake 30 minutes or more in total after first falling asleep, against 68 in 100 who never used, before other differences were taken into account.",
   "Their own sleep ratings showed no link with weed use, and people using weed now also slept longer; the authors suggest people may not notice poorer sleep or may take longer sleep for better (their reading, not tested).",
   "The links held after allowing for smoking, drinking, other drugs, depression and sleep medicines, though other differences could still be missed.",
   "In a national US survey (2003 to 2021), recreational weed laws went with about 5 minutes less sleep a night and falling asleep 7 minutes later; it never measured anyone's weed use, and the change was small."],
  "how_src": [["vu_2026"], ["vu_2026"], ["vu_2026"], [X]],
  "rate": "Low: one long study that followed people for 35 years, plus a national survey comparing states before and after their laws; both show links only, and the survey never asked about weed use."},
 "cl_inh_sudden_collapse": {
  "q": "Is sniffing gas or aerosols a harmless cheap high?",
  "topic": "Myths and facts", "myth_section": "m-everyday", "pages": ["alkyl-nitrites-and-inhalants"],
  "short": "No. A 2025 review: sniffing gas or aerosols can suddenly stop the heart or breathing, mostly in teens and young adults, often fatally, usually set off by fright or effort.",
  "but": "The review calls it uncommon, but nobody knows how often it happens: cases are under-reported or missed, the review counts no cases itself, and its figures come from other studies.",
  "how": [
   "It happens during or right after sniffing, almost always set off by a shock or hard effort, such as a parent walking in; people who collapse alone are often found dead.",
   "In one Queensland study the review cites, 38 in 100 people whose heart stopped after sniffing left hospital alive; how fast CPR and a defibrillator came mattered most.",
   "In Australian deaths linked to inhalant use, 70 to 80 in 100 of those who died were male, with a median age in the early to mid-20s.",
   "Harm can also build slowly: one man who sniffed a computer duster spray for 3 to 4 years got fluoride poisoning of his bones, still far too dense three years after he stopped."],
  "how_src": [["berling_2025"], ["berling_2025"], ["berling_2025"], [T]],
  "rate": "One review that gathers other studies and counts no cases of its own, plus a single case report on bone harm: neither can say how often sniffing ends in collapse or bone damage."},
},
"tf": {
 "nicotine": [
  {"claim": "cl_nic_smokefree_heart_attacks",
   "statement": "A year after strong smoke-free laws, hospital admissions for heart attack were about 17 in 100 lower, in studies from five countries.",
   "answer": True,
   "why": "A 2009 review pooled before-and-after studies from North America and Europe. They are not trials, so other changes at the same time could play a part."},
  {"claim": "cl_nic_smokefree_heart_attacks",
   "statement": "Banning smoking in pubs and workplaces made no measurable difference to heart attacks.",
   "answer": False,
   "why": "In a 2009 review of studies from five countries, heart attack admissions fell after strong laws, and the fall grew over time. The studies compared before and after, so other changes could play a part."}],
 "cannabis": [
  {"claim": "cl_can_glaucoma_eye_pressure",
   "statement": "In small studies of glaucoma, cannabis compounds lowered the pressure in the eye, but the effect wore off quickly.",
   "answer": True,
   "why": "In one study, an eye drop's effect was gone within two hours. A 2024 review found the evidence too weak to recommend cannabis for routine glaucoma treatment."},
  {"claim": "cl_can_glaucoma_eye_pressure",
   "statement": "A 2024 review of the studies found smoking weed works well as a long-term treatment for glaucoma.",
   "answer": False,
   "why": "The review found only short-lived drops in eye pressure, with side effects such as a racing heart and anxiety, and called the evidence inadequate."},
  {"claim": "cl_can_sleep_midlife_actigraphy",
   "statement": "In a US study of adults around 60, people who had used more weed slept more soundly on a wrist sleep monitor.",
   "answer": False,
   "why": "Their sleep on the monitor was more broken, with more time awake after first falling asleep. It was a link in one study, not proof that weed caused it."},
  {"claim": "cl_can_sleep_midlife_actigraphy",
   "statement": "After US states legalized weed for recreational use, adults there reported slightly less sleep a night, not more.",
   "answer": True,
   "why": "About 5 minutes less a night, in a national survey from 2003 to 2021. The study did not measure anyone's weed use, and the authors call the change not clinically significant."}],
 "alkyl-nitrites-and-inhalants": [
  {"claim": "cl_inh_sudden_collapse",
   "statement": "Sniffing gas or aerosol sprays can be followed by the heart or breathing stopping suddenly, mostly in teenagers and young adults, a 2025 review says.",
   "answer": True,
   "why": "A 2025 review describes sudden collapse, often fatal, during or right after sniffing, mostly in young people."},
  {"claim": "cl_inh_sudden_collapse",
   "statement": "A US man who sniffed a computer duster spray for years got fluoride poisoning of his bones, which grew abnormally dense.",
   "answer": True,
   "why": "One case report describes it, with high fluoride in his blood, urine and bone. A single case cannot show how common this is."}],
}}

# ---------------------------------------------------------------- slim cards
def card(ref, sub, design, detail, can, cannot, sample, exposure, comparison, outcomes, analysis, gap, repl, funding, settle, rob, kf):
    return {"id": "sc_" + ref, "substance": sub, "reference": ref, "design": design, "design_detail": detail,
            "can_establish": can, "cannot_establish": cannot, "sample": sample, "exposure": exposure, "comparison": comparison,
            "outcomes": outcomes, "analysis": analysis, "interpretation_gap": gap, "replication": repl, "funding": funding,
            "what_would_settle_it": settle, "risk_of_bias": rob,
            "key_findings": [{"finding": f, "page": "PMC HTML", "locator": l} for f, l in kf],
            "verification": {"status": "first-pass", "first_pass_by": W, "first_pass_on": D, "source_read": SRC[ref]}}

cards = {
 "nicotine/sc_lightwood_2009.json": card(L, "nicotine", "meta-analysis",
   "Random-effects meta-analysis and meta-regression on follow-up time of before-and-after community studies of strong smoke-free laws (North America and Europe, 2004 onward, 3 from meetings), with a Monte Carlo simulation of expected falls from individual second-hand smoke risk.",
   "Whether heart attack admissions fell after strong smoke-free laws across places, and how the fall changed with time since the law.",
   "That the laws caused the fall (no control communities in most studies), or how the fall splits between people who smoke and people who do not.",
   {"n_total": None, "recruitment": "Published studies found in PubMed, Science Citation Index and Social Science Citation Index from 2004, plus 3 meeting reports (METHODS > Study Identification).", "selection_effects": "Overlapping data from Pueblo and Piedmont treated as independent; meeting reports not peer reviewed."},
   {"measurement": "Date of a strong (100%) smoke-free law in each community.", "polysubstance": "Not applicable."},
   {"controls": "Each community's own rate before the law.", "unmeasured_premorbid": "Secular trends in heart attack and other policies at the same time; smoking status of admitted people unknown."},
   {"instruments": "Hospital admission records for acute myocardial infarction, as used by each study.", "operationalization": "Ratio of community heart attack rates after versus before the law.", "n_outcomes_tested": 1, "multiplicity_correction": "Not applicable."},
   {"effect_sizes": "Pooled RR 0.81 (0.78 to 0.85); standardised to 12 months 0.83 (0.80 to 0.87); ln RR −0.0113 a month (SE 0.002); follow-up explained 76% of between-study variance.", "preregistration": "none"},
   {"results_show": "Heart attack admissions lower after strong laws, more so with longer follow-up; the model fits plausible individual risks.", "claimed": "Strong smoke-free legislation produces rapid and substantial benefits that grow with time (Abstract, Conclusions; DISCUSSION > Conclusion).", "gap_assessment": "minor"},
   {"status": "replicated", "where_it_stands": "The pooled studies, from separate places, all found falls (11% to 40%)."},
   {"funder": "US National Cancer Institute grant CA-061021 (no role).", "declared_conflicts": "None declared."},
   "Controlled comparisons with communities without laws, and admission data recording smoking status and cotinine.",
   {"instrument": "AMSTAR 2", "domains": [
     {"domain": "2. Protocol registered before review (critical)", "judgment": "no", "note": "None stated."},
     {"domain": "4. Comprehensive literature search (critical)", "judgment": "partial-yes", "note": "Three citation databases plus meeting reports; no search strings given."},
     {"domain": "9. Satisfactory risk-of-bias assessment of included studies (critical)", "judgment": "no", "note": "No appraisal of the studies; heterogeneity explored by meta-regression."},
     {"domain": "15. Publication bias investigated", "judgment": "yes", "note": "Funnel plot and Begg's test (P = .09)."},
     {"domain": "16. Conflicts of interest and funding reported", "judgment": "yes", "note": "NCI funding, no role; no conflicts."}],
    "overall": "low-confidence", "reasoning": "Slim card: no protocol or appraisal of the before-and-after studies, but heterogeneity is explained and sensitivity analyses are reported."},
   [("Pooled rate ratio 0.81 (0.78 to 0.85); 0.83 (0.80 to 0.87) standardised to 12 months; fall grows 0.0113 log units a month.", "RESULTS > Meta-analysis, 1st and 3rd paragraphs"),
    ("About 15% fall in the first year and about 36% at three years by the fitted trend.", "DISCUSSION, 1st paragraph"),
    ("No reliable smoking status of admitted people; parameters from observational studies.", "DISCUSSION > Limitations")]),
 "cannabis/sc_joshi_2024.json": card(J, "cannabis", "narrative-review",
   "Narrative review of clinical studies of cannabinoids in glaucoma or eye pressure (PubMed and Embase to July 2024; 7 papers from 2000 onward plus a few earlier ones), with mechanisms, efficacy, safety and regulatory status.",
   "What small clinical studies report about cannabinoids and eye pressure and their side effects.",
   "Whether cannabinoids preserve sight, or long-term benefit or harm; the review does not appraise or pool studies.",
   {"n_total": None, "recruitment": "293 records screened by two authors, 26 read in full (Methodology).", "selection_effects": "Two databases; studies before 2000 only as representative examples."},
   {"measurement": "Smoked cannabis, oral or sublingual THC and CBD, THC derivatives, and a synthetic cannabinoid eye drop, as given in each study.", "polysubstance": "Not addressed."},
   {"controls": "Placebo, the untreated eye, or baseline, by study; several uncontrolled.", "unmeasured_premorbid": "Not applicable."},
   {"instruments": "Intraocular pressure, ocular blood flow and reported adverse effects, by study.", "operationalization": "Change in intraocular pressure; adverse events.", "n_outcomes_tested": None, "multiplicity_correction": "Not applicable."},
   {"effect_sizes": "Eye drop: 15% to 31% falls within 60 minutes, gone by 2 hours; oral THC: 4 of 9 reached target, 1 to 5 mm Hg; smoked: side effects in many of 18.", "preregistration": "none"},
   {"results_show": "Short-lived falls in eye pressure with side effects in tiny studies.", "claimed": "Evidence inadequate to recommend cannabinoids for routine glaucoma treatment (Abstract, Key Messages; Conclusion).", "gap_assessment": "none"},
   {"status": "n/a", "where_it_stands": "Consistent with an earlier meta-analysis on the site that found too few trials (cl_can_med_other_conditions)."},
   {"funder": "No sponsor or funder.", "declared_conflicts": "None declared."},
   "Larger, longer randomised trials of an eye-drop formulation measuring visual field loss, not only pressure.",
   {"instrument": "none-applicable", "domains": [
     {"domain": "Search and selection", "judgment": "some-concerns", "note": "Two databases with a stated search string and two screeners; earlier studies chosen as representative."},
     {"domain": "Appraisal of the included studies", "judgment": "high", "note": "No quality appraisal; uncontrolled and controlled studies described side by side."},
     {"domain": "Synthesis and weighting", "judgment": "some-concerns", "note": "Narrative; the text and Table 1 disagree on when THC's effect peaked in one study."},
     {"domain": "Independence", "judgment": "low", "note": "No funder; no conflicts declared."}],
    "overall": "high", "reasoning": "Slim card: a narrative review with no appraisal; useful for what the small studies report and for the authors' conclusion, not as a measure."},
   [("Synthetic cannabinoid eye drop in 8 resistant patients: falls of 15% and 23% at 30 minutes, 20% and 31% at 60; no difference from control eye at 2 hours.", "Discussion > Efficacy Data from Clinical Studies, 2nd paragraph"),
    ("Oral THC in 9 patients: 4 reached target; all had side effects masking benefit.", "Discussion > Safety Data from Clinical Studies, 3rd paragraph"),
    ("Smoked cannabis in 18 patients: anxiety with tachycardia 8, postural hypotension 5.", "Discussion > Safety Data from Clinical Studies, 2nd paragraph"),
    ("Evidence inadequate to recommend for routine treatment; poor water solubility hampers eye drops.", "Abstract, Key Messages; Discussion > Status of Cannabinoid Use in Glaucoma")]),
 "cannabis/sc_xu_2025.json": card(X, "cannabis", "cross-sectional",
   "Repeated cross-sections of the American Time Use Survey (2003 to 2021; 175,493 adults aged 18 to 65) analysed by two-way fixed-effects difference-in-differences on state medical and recreational cannabis laws, with event studies.",
   "Whether sleep reported in a national time-use survey changed after state cannabis laws, compared with states without them.",
   "Whether using cannabis changes sleep (use was not measured), or sleep quality.",
   {"n_total": 175493, "recruitment": "American Time Use Survey respondents drawn from Current Population Survey households (METHODS > Study Sample).", "selection_effects": "Survey weights used; the sample is more often White and employed than the US population (Table 1)."},
   {"measurement": "Whether a state's medical or recreational cannabis law was in effect, from legal sources.", "polysubstance": "Not applicable (individual use not measured)."},
   {"controls": "States before their laws and states without laws, with state and year fixed effects.", "unmeasured_premorbid": "Other state policies or trends coinciding with laws; cross-border access."},
   {"instruments": "Time-use survey: minutes of sleep, falling-asleep and waking times, other activities.", "operationalization": "Average nightly sleep duration in minutes.", "n_outcomes_tested": 9, "multiplicity_correction": "None reported."},
   {"effect_sizes": "Recreational laws: −5.37 minutes of sleep (99% CI 0.91 to 9.83); falling asleep 7.14 minutes later (99% CI 3.12 to 11.16); medical laws: +1.79 (not significant).", "preregistration": "none"},
   {"results_show": "Small reductions in reported sleep and later sleep onset after recreational laws; medical laws not linked to duration.", "claimed": "Abstract: recreational laws have a negative effect on sleep duration; Limitations: the paper does not establish causality; Conclusions: small, non-clinically significant effect.", "gap_assessment": "minor"},
   {"status": "not-attempted", "where_it_stands": "The first study of cannabis laws and sleep in these data, by the authors' framing."},
   {"funder": "None.", "declared_conflicts": "None."},
   "Studies measuring cannabis use and objective sleep in states before and after laws, with designs robust to staggered adoption.",
   {"instrument": "ROBINS-I", "domains": [
     {"domain": "Confounding", "judgment": "moderate", "note": "State and year fixed effects and event studies; other coinciding policies possible."},
     {"domain": "Classification of interventions", "judgment": "moderate", "note": "Laws coded by date of passage, without dispensary access or enforcement."},
     {"domain": "Measurement of outcomes", "judgment": "moderate", "note": "Self-reported time use, not measured sleep."},
     {"domain": "Selection of the reported result", "judgment": "moderate", "note": "Several outcomes and subgroups; no registration; a table note misdefines one significance mark."}],
    "overall": "moderate", "reasoning": "Slim card: a reasonable policy design, but it measures laws, not use, and survey-reported sleep."},
   [("Recreational laws: −5.37 minutes of sleep a night (99% CI 0.91 to 9.83).", "RESULTS, 1st paragraph; Table 3"),
    ("Falling asleep 7.14 minutes later; waking time unchanged.", "RESULTS, 2nd paragraph; Table 6"),
    ("Did not measure cannabis use; not causal.", "DISCUSSION > Limitations, 2nd paragraph")]),
 "alkyl-nitrites-and-inhalants/sc_tucci_2017.json": card(T, "alkyl-nitrites-and-inhalants", "case-report",
   "Case report of a 28-year-old US man with skeletal fluorosis after 3 to 4 years of sniffing a 1,1-difluoroethane computer duster, with imaging, bone fluoride, histology, finite element analysis, genetic testing and follow-up to 2014.",
   "That skeletal fluorosis can occur in a person who sniffs a difluoroethane duster for years.",
   "How common it is, or how much sniffing it takes.",
   {"n_total": 1, "recruitment": "Referred patient (III) Case Report).", "selection_effects": "A single unusual case."},
   {"measurement": "The man's own account, given when asked in 2011.", "polysubstance": "Not reported."},
   {"controls": "None; reference ranges for laboratory values.", "unmeasured_premorbid": "Other fluoride sources assessed only for tap water."},
   {"instruments": "DXA, radiographs, CT, bone scan, plasma, urine and bone fluoride, histology.", "operationalization": "Skeletal fluorosis by imaging and fluoride levels.", "n_outcomes_tested": None, "multiplicity_correction": "Not applicable."},
   {"effect_sizes": "Z-scores +6.2 spine, +4.8 femoral neck; bone fluoride 16.4 g/kg ash (normal about 0.5 to 1.2).", "preregistration": "none"},
   {"results_show": "Dense, deformed bones with high fluoride in one man who sniffed a difluoroethane duster.", "claimed": "Skeletal fluorosis due to inhaling difluoroethane; many more cases may exist because the practice seems widespread (Abstract).", "gap_assessment": "minor"},
   {"status": "n/a", "where_it_stands": "The authors cite a similar 2008 duster case and Freon cases."},
   {"funder": "Shriners Hospitals for Children; NIDDK (DK067145).", "declared_conflicts": "None."},
   "Case series or surveys of people who sniff duster sprays with fluoride measurements.",
   {"instrument": "none-applicable", "domains": [
     {"domain": "Exposure history", "judgment": "some-concerns", "note": "His own account, given after questioning; no measurement of how much he inhaled."},
     {"domain": "Diagnostic work-up", "judgment": "low", "note": "Fluoride raised in blood, urine and bone; genetic causes in three genes excluded; tap water checked."},
     {"domain": "Internal consistency", "judgment": "some-concerns", "note": "The Discussion places the femur fracture at the biopsy; the Case Report places it around a surgical screw."}],
    "overall": "some-concerns", "reasoning": "A single case report; usable for what happened to this man, not for how often it happens."},
   [("Regular sniffing of a difluoroethane duster for 3 to 4 years; Z-scores +6.2 spine, +4.8 femoral neck.", "III) Case Report, 3rd paragraph"),
    ("Bone fluoride 16.4 g/kg ash; plasma and urine fluoride still raised six months after stopping.", "III) Case Report, 4th and 5th paragraphs"),
    ("Bone density unchanged three years after stopping; hand growths smaller but none gone.", "V) Discussion, 8th paragraph; IV) Results > A), 2nd paragraph")]),
}

out = ROOT / "data"
json.dump([smoke, glau], open(out / "claims/_incoming/v65_w1659.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump([sleep_patch, inh_patch], open(out / "claims/_incoming/patch_v65_w1659.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(simple, open(out / "verification/v65/h36/w1659_simple.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for p, c in cards.items():
    f = out / "study-cards/_incoming" / p
    f.parent.mkdir(parents=True, exist_ok=True)
    json.dump(c, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("written")
