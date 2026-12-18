#!/usr/bin/env python3
"""Writer 1654, batch h36: builds the claims, the patch, the slim cards and the plain lines. Run with python3 -I from the repo root."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
DAY = "2026-12-18"
BY = "AI reader 1654 (v65 writer), from the PMC full text"
W = "AI reader 1654 (v65 writer)"


def src(pmc, extra=""):
    return f"PMC HTML full text, {pmc} (open access), every section and table read as prepared text{extra}; figures and supplements not in that text"


def a(ref, loc, locate, extracted, role="supports", pmc="", quote=None):
    e = {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": loc, "locate": locate}
    if quote:
        e["quote"] = quote
    e.update({"extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": BY,
              "located_on": DAY, "source_read": src(pmc)})
    return e


# ---------------------------------------------------------------- Myth 1: psilocybin in Parkinson's disease
BR = "PMC12170852"
br_ev = [
    a("bradley_2025", "Patients and methods > Study design and participants, 1st paragraph",
      "This was a single-arm, nonrandomized trial.",
      "A single-arm, nonrandomized trial. Enrolled people aged 40–75 with mild to moderate Parkinson's disease (Hoehn & Yahr stages 1–3) who also met DSM-5 criteria for a depressive and/or anxious disorder. Key exclusions: significant cardiovascular disease; cognitive impairment (telephone MoCA score <18); medicines that could pose a safety risk or interfere with psilocybin (including serotonin reuptake inhibitors, monoamine oxidase inhibitors, dopamine agonists and anticholinergics); a history of mania or a primary psychotic disorder; current psychosis with loss of insight. Twelve eligible participants: the first three took no dopaminergic treatment; after their safety review, the nine others were on a stable carbidopa-levodopa regimen, continued through the sessions. Approved by the US Food and Drug Administration and the UCSF Institutional Review Board.",
      pmc=BR),
    a("bradley_2025", "Patients and methods > Procedures, 1st paragraph",
      "The participant remained in the research unit under continuous supervision",
      "Each participant was paired with a licensed therapist: three meetings before the first psilocybin session, two between the sessions and three after the second. A first, lower safety dose; if well tolerated, a higher treatment dose about two weeks later. Both sessions on a research unit at UCSF: the capsule was taken in a quiet room with the therapist present, who reported to an on-site study physician; vital signs were taken repeatedly; medicines for heart and blood-pressure effects, agitation and psychotic symptoms were on hand; a movement-disorders neurologist was available by telephone; the participant stayed under continuous supervision through the drug's effects and overnight, and was discharged to a care partner after a physician's safety check.",
      pmc=BR),
    a("bradley_2025", "Results, 1st paragraph; Table 1, rows 'White-identified' and 'Lifetime psychedelic use'",
      "Twelve participants (7 men and 5 women; mean [SD] age, 63.2",
      "Twelve participants (7 men and 5 women; mean age 63.2, SD 8.2; mean 4.5 years since diagnosis) completed the protocol, with no missing data. Baseline depression (MADRS) 21.0 and anxiety (HAM-A) 17.0, called moderate. Table 1: White-identified 12 (100%); lifetime psychedelic use 7 (58.3%).",
      pmc=BR),
    a("bradley_2025", "Results > Safety and tolerability outcomes, 1st paragraph",
      "We observed no serious AEs.",
      "No serious adverse events. Most adverse events occurred during the sessions; anxiety, nausea, headache and rises in blood pressure and heart rate were the most common; none required medical intervention. One participant had more tremor that resolved by itself within the period of acute effects. Two participants had severe anxiety during one of their sessions. One of them reported more tremor throughout the first session and worse motor function after each session, lasting until 30 days after the second session (the Parkinson's rating scale did not show worse motor function), and at that time point an increase in suicidal ideation on the Columbia scale: more thoughts about seeking medically assisted dying if Parkinson's disabled them in the future, without a current wish to die or intent to act, so not counted as a serious adverse event. In the whole sample suicidal ideation decreased significantly after treatment (average Hedges' g = 0.87). The other participant with severe anxiety reported anxiety, dry mouth, sleep disruption, an unspecified sensory disturbance and feeling abnormal in the following weeks.",
      role="qualifies", pmc=BR),
    a("bradley_2025", "Table 2 (Adverse events), whole table, 'Day of administration' and later rows",
      "Any adverse event | 10 (83) | 10 (83)",
      "Table 2, participants with each event on the day of the first (lower-dose) and the second (higher-dose) session, of 12: any adverse event 10 (83%) and 10 (83%); anxiety 8 (67%) and 3 (25%); nausea 6 (50%) and 6 (50%); headache 4 (33%) and 3 (25%); blood pressure increased 3 (25%) and 6 (50%); tachycardia 1 (8%) and 2 (17%); tremor 2 (17%) and 1 (8%); any serious adverse event 0 and 0. In the 1–7 days after each session, motor dysfunction in 1 (8%) after each. In the 15–30 days after the second session: suicidal ideation 1 (8%), insomnia 1, anxiety 1, sensory disturbance 1. No serious adverse event in any period.",
      role="qualifies", pmc=BR),
    a("bradley_2025", "Results > Safety and tolerability outcomes, 2nd paragraph",
      "All participants were asymptomatic during these episodes",
      "Systolic blood pressure above 160 mmHg or diastolic above 100 mmHg occurred in three participants after the lower dose and six after the higher dose; tachycardia in one and two. All participants were asymptomatic during these episodes, which resolved spontaneously within the period of acute effects. Average systolic and diastolic blood pressure and heart rate rose significantly more in the higher-dose session.",
      role="qualifies", pmc=BR),
    a("bradley_2025", "Results > Safety and tolerability outcomes, 3rd paragraph; Table 1, rows 'Part I (non-motor EDL)' to 'Part III (motor exam)'; Table 3",
      "Non-motor symptoms were significantly improved at the one-week as well as",
      "Parkinson's rating scale (MDS-UPDRS) change from baseline at one week and one month after the second session: Part I, non-motor, −13.5 and −13.8 (baseline mean 21.4); Part II, motor experiences of daily living, −6.8 and −7.5 (baseline 15.8); Part III, clinician's motor examination, −3.6 and −4.6 (baseline 37.9; smaller effect sizes, g = 0.3); all three meet the minimal clinically important differences of 2.64, 3.05 and 3.25 points. Part IV, motor complications, tended to decrease, not significantly (−0.5, p = 0.083). Psychotic symptoms, minimal at baseline (2.3), fell (−1.3 at one month). Thinking tasks: Paired Associates Learning, Spatial Working Memory and Probabilistic Reversal Learning improved at both time points; Match to Sample at one month only; no significant change on Reaction Time and One Touch Stockings of Cambridge.",
      pmc=BR),
    a("bradley_2025", "Results > Preliminary efficacy outcomes, 1st paragraph",
      "Both depression and anxiety were significantly improved at the three-month follow-up",
      "Depression (MADRS) change from baseline: −7.9 at one week, −7.4 at one month and −9.3 at three months after the second session. Anxiety (HAM-A): −4.5 at one week; −3.2 at one month, not significant (p = 0.073); −3.8 at three months (p = 0.031). The MADRS changes exceed estimates of the minimal clinically important difference (3–6 points); there is no agreed threshold for the HAM-A, and a prior study of anxiety in Parkinson's estimated 4 points.",
      pmc=BR),
    a("bradley_2025", "Results > Safety and tolerability outcomes, 4th paragraph",
      "all participants agreed to some degree that the treatment was helpful",
      "Care partners reported less severe neuropsychiatric symptoms (NPI-Q) at one week (−5.1), one month (−4.1) and three months (−5.2). At three months all participants agreed to some degree that the treatment was helpful and that they would recommend it; ten of twelve found it challenging to some extent.",
      pmc=BR),
    a("bradley_2025", "Discussion, 2nd paragraph",
      "two participants endorsed particularly challenging acute subjective experiences",
      "The authors note that participants had mild to moderate Parkinson's and minimal psychotic symptoms at baseline, so more research at other stages is needed on psychosis; that two participants had particularly challenging acute experiences and adverse events in follow-up, including, for one, thoughts about medically assisted dying in the future; and that these experiences underscore the risks of high-dose psychedelic treatment even with a consistent medicinal product, monitoring and skilled psychotherapeutic support.",
      role="qualifies", pmc=BR, quote="underscore the risks associated with high-dose psychedelic treatments"),
    a("bradley_2025", "Discussion, 5th paragraph",
      "the small sample size and open-label design mean that all findings must be interpreted",
      "Limits named by the authors: small sample and open-label design, so all findings must be interpreted with caution; positive expectancy drives placebo responses in psychedelic studies and placebo effects are common in Parkinson's treatment; randomized trials are needed. The sample had mild to moderate Parkinson's and excluded dementia, serious cardiovascular disease and multiple medicines; racial and ethnic diversity was poor; the best dose is not known; the drug and the psychotherapy were given together, so their contributions cannot be separated.",
      role="qualifies", pmc=BR),
    a("bradley_2025", "Patients and methods > Data analysis, 1st paragraph; Acknowledgments, funding note",
      "present raw p-values without correction for multiple comparisons",
      "Mixed-effects models; raw p-values without correction for multiple comparisons, given the exploratory nature of the study; no power analysis, as a pilot; model assumptions could not be unequivocally confirmed with the small sample. Funding: an anonymous donor.",
      role="qualifies", pmc=BR),
]

br_claim = {
    "id": "cl_psi_parkinsons_pilot",
    "substance": "psilocybin",
    "section": 12,
    "statement": "In 12 adults (7 men, 5 women; mean age 63.2; all identifying as White; 7 had used psychedelics before) with mild to moderate Parkinson's disease and a depressive or anxiety disorder, in a single-arm, open-label pilot trial at the University of California, San Francisco, with no comparison group (Bradley et al., 2025; Neuropsychopharmacology; funded by an anonymous donor), psilocybin therapy was followed by no serious adverse events and no worsening of Parkinson's on its standard rating scale. The authors write that safety concerns had kept people with neurodegenerative disease out of earlier psilocybin trials. Each person had two psilocybin sessions about two weeks apart, a lower safety dose and then a higher treatment dose (the study's conditions), each in a quiet room with a therapist, monitored by a physician and followed by a night on the research unit, with therapy meetings before, between and after. Nine were on carbidopa-levodopa throughout. No adverse event needed medical treatment and psychotic symptoms did not worsen. But side effects were common: on the day of each session 10 of the 12 had at least one; anxiety affected 8 of 12 at the first session and 3 at the second, nausea 6 at each, raised blood pressure 3 and 6 (in those 3 and 6, above 160 systolic or 100 diastolic), headache 4 and 3, a fast heart rate 1 and 2 and more tremor 2 and 1; the blood-pressure and heart-rate rises caused no symptoms and settled by themselves, and they were larger in the higher-dose session. Two people had severe anxiety in a session. One of them reported more tremor and worse movement until a month after the second session, which the rating scale did not show, and at one month more thoughts about seeking medically assisted dying if Parkinson's disabled them in future, without a current wish to die; across the group, suicidal thoughts decreased. The other reported anxiety, dry mouth, poor sleep and feeling abnormal in the following weeks. On the rating scale, non-motor symptoms improved by 13.8 points (from a mean of 21.4), movement-related daily living by 7.5 (from 15.8) and the clinician's movement examination by 4.6 (from 37.9) one month after the second session, each above the smallest change counted as meaningful; two of five computer thinking tasks improved at both time points and a third at one month only, as did a task of mental flexibility. Depression scores fell by 9.3 points from 21.0 and anxiety scores by 3.8 from 17.0 three months after the second session; the anxiety change was not significant at one month, and is just under the 4 points a prior Parkinson's study counted as meaningful (editors' note). Care partners also reported fewer neuropsychiatric symptoms, every participant called the treatment helpful to some degree, and 10 of 12 found it challenging. Limits: 12 carefully screened people with no comparison group, open label, so expectation and placebo effects, common in Parkinson's and psychedelic studies, cannot be separated, and drug and therapy were given together; dementia, serious heart disease, a history of mania or psychotic disorder, current psychosis with loss of insight and many common medicines (including serotonin reuptake inhibitor antidepressants and dopamine agonists) kept people out; raw p-values without correction for many comparisons; Parkinson's ratings followed for one month and mood for three. The authors call for randomized trials and write that the two difficult cases underscore the risks of high-dose psychedelic treatment even in a monitored setting. Nothing here is about mushrooms taken outside a clinic. Certainty: very low. Status: single study.",
    "plain": "Is a magic mushroom trip too risky for people with Parkinson's? In the one small clinic trial read here, 12 people with mild to moderate Parkinson's and depression or anxiety had two psilocybin sessions with a therapist, a doctor nearby and a night on the ward. None had a serious side effect, and Parkinson's did not get worse on its rating scale: movement and other symptoms, some thinking tasks and depression scores improved, and mood stayed better three months later. But 10 of 12 had side effects during sessions, mostly anxiety, nausea, headache and blood-pressure rises that settled by themselves, and two had severe anxiety; one later reported a month of worse movement and thoughts of seeking assisted dying in the future. There was no comparison group, people with dementia, heart disease, past psychosis or many common medicines were kept out, and hope can explain some gains.",
    "population": "12 adults aged 40 to 75 (mean 63.2; 7 men, 5 women; all White-identified) with mild to moderate Parkinson's disease (Hoehn & Yahr stages 1 to 3) and a DSM-5 depressive and/or anxiety disorder, at the University of California, San Francisco; nine on carbidopa-levodopa",
    "exposure": "Psilocybin therapy: two oral psilocybin sessions about two weeks apart, a lower safety dose then a higher treatment dose, with a therapist present, physician monitoring and an overnight stay, plus eight psychotherapy meetings",
    "comparator": "None: each person's own scores before treatment (single-arm, open label)",
    "outcome": "Adverse events, blood pressure and heart rate, Parkinson's symptoms (MDS-UPDRS), psychotic symptoms, suicidal ideation, thinking tasks (CANTAB and reversal learning), depression (MADRS) and anxiety (HAM-A), care partners' reports",
    "relation": "describes",
    "magnitude": "Serious adverse events 0 of 12. On the day of the lower- and higher-dose sessions: any adverse event 10 and 10 of 12; anxiety 8 and 3; nausea 6 and 6; blood pressure increased 3 and 6; headache 4 and 3; tachycardia 1 and 2; tremor 2 and 1. Severe anxiety in 2 of 12. MDS-UPDRS change one month after the second session: Part I −13.8 (baseline 21.4), Part II −7.5 (15.8), Part III −4.6 (37.9); Part IV −0.5, not significant. MADRS −9.3 from 21.0 and HAM-A −3.8 from 17.0 at three months; HAM-A −3.2 at one month, p = 0.073. Raw p-values, no correction for multiple comparisons; no comparison group.",
    "evidence": br_ev,
    "grade": {
        "starting_level": "low",
        "domains": {
            "risk_of_bias": {"levels": 1, "note": "Single-arm, open-label: no comparison group and no blinding of participants or raters, so expectation, placebo effects and natural change cannot be separated from the treatment; drug and psychotherapy were given together; raw p-values across many outcomes without correction."},
            "inconsistency": {"levels": 0, "note": "One study."},
            "indirectness": {"levels": 1, "note": "Carefully screened volunteers with mild to moderate disease and few psychotic symptoms, without dementia, serious heart disease or many medicines, all White-identified, given pharmaceutical psilocybin in a research clinic with a therapist and overnight care: not people with Parkinson's in general, and not mushrooms used elsewhere."},
            "imprecision": {"levels": 1, "note": "12 people: rare serious harms cannot be ruled out, and the estimates of benefit are imprecise."},
            "publication_bias": {"levels": 0, "note": "Not assessable for one registered pilot (NCT04932434)."},
        },
        "certainty": "very-low",
        "reasoning": "A non-randomized single-arm pilot starts low; one level down each for risk of bias, indirectness and imprecision reaches very low. It shows what happened to 12 screened people in a clinic: no serious adverse events and no worsening of Parkinson's ratings, with common side effects during sessions and two difficult cases. It cannot show how safe or effective psilocybin is for people with Parkinson's in general.",
    },
    "status": "single-study",
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": DAY, "change": "New answer for the myth list (batch h36): the first trial of psilocybin therapy in Parkinson's disease, an open-label pilot in 12 people."}],
    "verification": {"status": "draft", "drafted_by": "AI reader 1654 (v65 writer)", "drafted_on": DAY},
}

# ---------------------------------------------------------------- Myth 3: psilocybin and lifespan (cells and mice)
KA = "PMC12238350"
ka_ev = [
    a("kato_2025", "Abstract, 1st paragraph",
      "suggesting that psilocybin may be a potent geroprotective agent",
      "The authors present the first experimental evidence that psilocin (the active metabolite of psilocybin) extends cellular lifespan and that psilocybin promotes increased longevity in aged mice, suggesting that psilocybin may be a potent geroprotective (ageing-protective) agent; this is their reading of cell and mouse results.",
      pmc=KA, quote="psilocybin may be a potent geroprotective agent"),
    a("kato_2025", "Introduction (unheaded text), 2nd paragraph",
      "resulted in a 29% extension of cellular lifespan",
      "Human fetal lung fibroblasts were grown in dishes with psilocin or a vehicle (solvent only) until they stopped dividing (replicative senescence). Psilocin extended cellular lifespan by 29% at the lower concentration and 57% at the higher one; in adult human skin fibroblasts the higher concentration extended it by 51%. Both groups eventually reached senescence, with no evidence of oncogenic (cancer-like) transformation, but its onset was delayed with psilocin. Psilocin-treated cells showed less senescence-associated β-gal activity, lower markers of cell-cycle arrest, higher SIRT1, lower GADD45a, less oxidative stress, and telomere length preserved compared with senescent vehicle-treated cells.",
      pmc=KA),
    a("kato_2025", "Methods > Statistical analysis, 1st paragraph",
      "were analyzed using 3–5 technical replicates per group",
      "Cell growth was calculated from direct counts in four technical replicates at each passage; β-galactosidase activity, oxidative stress and telomere length were analysed with 3–5 technical replicates per group, compared by two-tailed unpaired t-tests with unequal variance or two-way ANOVA; mouse survival by the log-rank Mantel–Cox test; all mice euthanized at 10 months after the first treatment, when the first group reached median survival.",
      role="qualifies", pmc=KA),
    a("kato_2025", "Introduction (unheaded text), 3rd paragraph; Fig. 2 legend",
      "psilocybin treated mice demonstrated significantly higher survival (80%), compared to vehicle (50%)",
      "Aged (19-month-old) female mice, which the authors equate roughly to 60–65 human years, were given psilocybin or vehicle by mouth once a month for 10 months, 10 treatments in all. They showed head-twitch responses, a sign of psilocybin's hallucinogenic effects in mice. Both groups lost some weight, without a significant difference. Survival at 10 months: 24 of 30 psilocybin-treated mice (80%) against 14 of 28 vehicle-treated mice (50%), p = 0.014 (log-rank test). Psilocybin-treated mice showed better fur quality, hair growth and less white hair, not quantitatively measured.",
      pmc=KA),
    a("kato_2025", "Methods > Animal studies, 1st paragraph",
      "Researchers were not blinded to group allocation during the experimental procedures",
      "Aged female C57BL/6J mice from The Jackson Laboratory were randomly allocated to control and treatment groups with comparable average body weights; treatment by oral gavage (a tube into the stomach) once a month; all mice were sacrificed once any group reached 50% mortality. Researchers were not blinded to group allocation in the procedures or the analysis, for logistical and regulatory reasons and because the study was exploratory.",
      role="qualifies", pmc=KA),
    a("kato_2025", "Introduction (unheaded text), 5th paragraph",
      "Future research should rigorously assess the potential impacts of long-term psilocybin treatment",
      "The authors say further studies are needed on the age to start, how often and how much, and whether treatment affects maximal lifespan; they used one sex of mice and call for studies of sex-specific effects; they note that delayed senescence could bear on cancer development or progression and that future research should rigorously assess long-term psilocybin treatment in animals for cancer incidence; few studies have evaluated long-term repeated dosing.",
      role="qualifies", pmc=KA),
    a("kato_2025", "Acknowledgments, funding note",
      "supported and made possible by the Imagine, Innovate and Impact (I3) Award",
      "Funding: the Imagine, Innovate and Impact (I3) Award from the Emory School of Medicine, the Georgia CTSA NIH award (UL1-TR002378) and a grant from the Emory Woodruff Health Sciences Center for Health in Aging; one author also had Veterans Administration funding.",
      role="qualifies", pmc=KA),
]

ka_claim = {
    "id": "cl_psi_lifespan_mice",
    "substance": "psilocybin",
    "section": 9,
    "statement": "Whether psilocybin helps people live longer has not been tested in the study read here, which is a laboratory study in cells and mice (Kato et al., 2025; npj Aging; funded by Emory University awards and a US National Institutes of Health grant). In human lung cells (fetal fibroblasts) grown in dishes until they stopped dividing, psilocin, the substance the body makes from psilocybin, extended the cells' lifespan by 29 in 100 at a lower concentration and 57 in 100 at a higher one, compared with cells given only the solvent; in adult human skin cells the higher concentration extended it by 51 in 100. The treated cells still stopped dividing in the end, with no sign of turning cancer-like, but later; they showed fewer markers of ageing and less oxidative stress, and kept telomeres (the chromosome end caps that shorten with age) longer than untreated worn-out cells. These measurements rest on 3 to 5 technical replicates per group, repeated measurements in the same experiment. In 58 aged female mice of one laboratory strain (19 months old, which the authors equate to roughly 60 to 65 human years), randomly assigned to psilocybin or salt water by stomach tube once a month for ten months, 24 of 30 psilocybin-treated mice (80 in 100) were alive when the study ended at ten months, against 14 of 28 (50 in 100) given salt water (p = 0.014). Both groups lost some weight, without a significant difference. Treated mice looked to have better fur and fewer white hairs, but this was not measured, and the researchers knew which mice got the drug. The paper does not report what the mice died of. The authors read the results as suggesting that psilocybin may protect against ageing; they also note that delaying the point at which cells stop dividing could bear on cancer, that long-term use needs testing for cancer in animals, that only female mice were used, and that whether it changes the longest lifespan is unknown. Limits: cells and mice, one laboratory, one sex and strain of mice, ten months of follow-up, unblinded; no person was studied, and nothing here is about mushrooms or about taking psilocybin repeatedly. Certainty: very low. Status: single study.",
    "plain": "Could magic mushrooms help you live longer? One lab study found a hint in mice, not people. Old female mice given psilocybin once a month were more often still alive ten months later: 24 of 30, against 14 of 28 given salt water. In dishes, psilocin, what the body turns psilocybin into, kept human lung and skin cells dividing longer before they wore out, with fewer signs of ageing. The authors think psilocybin may slow ageing, but they also say it should be tested for effects on cancer. This was one laboratory, only female mice, ten months, and the researchers knew which mice got the drug. Mouse and dish findings often do not hold in people, and no person was studied.",
    "population": "Human fetal lung fibroblasts and adult human skin fibroblasts in culture; 58 aged (19-month-old) female C57BL/6J mice in one US laboratory",
    "exposure": "Psilocin added to the culture medium (cells); psilocybin by stomach tube once a month for ten months (mice)",
    "comparator": "Cells given only the solvent; mice given salt water",
    "outcome": "Cell lifespan (population doublings before senescence) and markers of ageing; mouse survival at ten months",
    "relation": "insufficient-evidence",
    "magnitude": "Cells: lifespan extended 29% (lower concentration) and 57% (higher) in lung fibroblasts, 51% (higher) in skin fibroblasts; 3 to 5 technical replicates per group. Mice: alive at ten months 24 of 30 (80%) psilocybin against 14 of 28 (50%) salt water, p = 0.014 (log-rank). No human data.",
    "evidence": ka_ev,
    "grade": {
        "starting_level": "low",
        "domains": {
            "risk_of_bias": {"levels": 1, "note": "Mice randomly allocated, but researchers not blinded; cell results rest on technical replicates within single experiments; causes of death not reported; the fur change not measured."},
            "inconsistency": {"levels": 0, "note": "One study."},
            "indirectness": {"levels": 2, "note": "Cells in dishes and mice, not people: one sex and one strain of mice, psilocybin given by stomach tube under laboratory conditions; nothing on mushrooms or on people's lifespan."},
            "imprecision": {"levels": 1, "note": "58 mice in one experiment with 20 deaths in all (editors' count from 30 − 24 and 28 − 14), ended at ten months."},
            "publication_bias": {"levels": 0, "note": "Not assessable for one study."},
        },
        "certainty": "very-low",
        "reasoning": "Animal and cell evidence starts low here and is two levels indirect for any question about people; with one level each for risk of bias and imprecision it stays at very low. It can show that, in one experiment, more psilocybin-treated old female mice were alive at ten months; it cannot show that psilocybin or mushrooms help anyone live longer.",
    },
    "status": "single-study",
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": DAY, "change": "New answer for the myth list (batch h36): a laboratory study of psilocin in human cells and psilocybin in aged female mice."}],
    "verification": {"status": "draft", "drafted_by": "AI reader 1654 (v65 writer)", "drafted_on": DAY},
}

# ---------------------------------------------------------------- Myth 2: patch to cl_gen_deaths_excited_delirium
WA, FR = "PMC10047747", "PMC11214108"
ed_ev = [
    a("walsh_2023", "Introduction > A Continuing Lack of Clarity in Defining “Excited Delirium”, 1st paragraph",
      "no other leading medical organizations have adopted ExD as a formal diagnostic entity",
      "The criteria for 'excited delirium' have not been clearly established. Aside from the National Association of Medical Examiners, no other leading medical organization has adopted it as a formal diagnosis; the American Medical Association and the American Psychiatric Association have opposed recognizing it (the psychiatric association calling it too non-specific to describe a person; the medical association saying it lacks a clear set of diagnostic criteria). The American College of Emergency Physicians says its 2009 report was an information paper that it did not officially endorse.",
      pmc=WA),
    a("walsh_2023", "Introduction > Racialized Criteria for Diagnosis, 1st and 7th paragraphs; Abstract, Results",
      "These stereotypes are particularly notable in three of the diagnostic criteria",
      "The authors, emergency physicians, argue that the 2009 report's criteria use language that elicits and reinforces racial stereotypes, notably three: 'unusual' or 'superhuman' strength; reduced sensitivity to pain or being 'impervious' to it; and 'hyperaggressive' or 'bizarre' behaviour. They are concerned that this language may encourage biased diagnosis and treatment; this is their analysis of the report's wording and of research on stereotypes, not a measured effect of the report.",
      pmc=WA),
    a("walsh_2023", "Introduction > Excited Delirium Is a Health Equity Issue, 1st and 2nd paragraphs",
      "Grant et al found that Black individuals constituted 63% of the ExD deaths in custody",
      "Studies cited by the authors (second-hand): Black individuals were 63% of deaths in custody labelled 'excited delirium' in one study; a meta-analysis concluded that being Black was an independent risk factor for death among people given the label; in one city Black individuals were 56% of cases given the label and White individuals 35%.",
      pmc=WA),
    a("walsh_2023", "Introduction > Excited Delirium Is a Health Equity Issue, 5th paragraph",
      "Black individuals seem somewhat less likely to use cocaine or methamphetamine than White individuals",
      "Against the idea that higher stimulant use explains the gap, the authors cite the 2020 National Survey on Drug Use and Health (second-hand): among adults aged 18 and older, lifetime use of crack cocaine was marginally higher in Black than White people (4.4% against 4.1%), while lifetime methamphetamine use (2.3% against 7.3%) and lifetime powder cocaine use (9.6% against 18.6%) were far lower in Black people.",
      pmc=WA),
    a("walsh_2023", "Introduction > A Constructive Way Forward - Four Actions > 1. Emergency medicine should avoid the concept, 1st and 2nd paragraphs; 4. Consider Greater Professional and Racial Diversity, 1st paragraph",
      "There is little medical evidence that supports a distinct entity of ExD",
      "The authors conclude that there is little medical evidence for a distinct entity of 'excited delirium', growing evidence that the label is associated with health inequities, and evidence that the term is associated with patient harm; they recommend that emergency medicine avoid the concept, and that renaming alone is not enough. A Colorado public-health review panel (December 2021) rejected it as a diagnosis, and in April 2022 the American Academy of Emergency Medicine said it is not currently supportable as a medical diagnosis and should not be identified as a cause of death. Elsewhere they allow that future evidence could support a distinct diagnostic label.",
      pmc=WA),
    a("fritz_2024", "Introduction, 1st and 2nd paragraphs; Discussion, 1st paragraph",
      "California banned the term as a diagnosis, and additional societies condemned the terminology",
      "The American Psychiatric Association stated in 2020 that the term is too nonspecific to describe a person and should not be used until diagnostic criteria are validated; the American Medical Association and other bodies echoed concerns about bias, since the term, with its characterizations of aggression, erratic behaviour and superhuman strength, is more commonly applied to minority racial and ethnic groups. After high-profile poor patient outcomes in 2023, California banned the term as a diagnosis and more societies condemned it, including the American College of Emergency Physicians in an April 2023 statement.",
      pmc=FR),
    a("fritz_2024", "Results, 1st paragraph",
      "leaving 43.8% of states still including ExD",
      "Of 50 states and Washington, DC, statewide emergency medical services treatment protocols were identified for 32 states (62.7%); 21 of them (65.6%) contained the term in 2021 to 2023; 7 more removed it in 2023 to 2024 updates, leaving 43.8% of states still including it. Editors' calculation: 21 − 7 = 14 of 32 protocols.",
      pmc=FR),
    a("fritz_2024", "Results, 2nd paragraph",
      "ExD terminology appeared in 12 of 13 STPs last updated in 2021 or earlier",
      "The term appeared in 12 of 13 protocols last updated in 2021 or earlier (92.3%) and 9 of 18 updated after 2021 (50.0%), P = .02. In 2024, 9 of 12 protocols most recently revised before 2023 (75.0%) and 5 of 20 revised in 2023 to 2024 (25.0%) used it; recent revision was associated with lower likelihood of using the term, P = .01. Editors' note: the first comparison covers 31 of the 32 protocols.",
      pmc=FR),
    a("fritz_2024", "Methods, 1st and 2nd paragraphs; Discussion, 2nd paragraph",
      "Study limitations include use of publicly available STPs",
      "Cross-sectional study of 32 publicly available statewide protocols found by internet searches in August 2023 and March 2024 (mandatory or guidelines); use counted when the term appeared in a protocol's title or discussion, not when cited as historical or undesirable. Limits named by the authors: publicly available protocols may not capture all updates removing the term, and no statewide protocol was found for 19 states, which may have local or regional protocols using it.",
      role="qualifies", pmc=FR),
]

ED_ADD = ("Two newer sources bear on whether the label is an accepted medical condition at all. An analysis of the 2009 emergency-medicine white paper that defined 'excited delirium', written by emergency physicians (Walsh et al., 2023; Western Journal of Emergency Medicine; no conflicts or funding declared), reports that apart from the US National Association of Medical Examiners no leading medical organization has adopted it as a formal diagnosis, that the American Medical Association and the American Psychiatric Association opposed recognizing it, and that the American College of Emergency Physicians calls the 2009 paper an information paper it did not officially endorse; in April 2022 the American Academy of Emergency Medicine said it is not supportable as a medical diagnosis and should not be given as a cause of death. The authors argue that three of the 2009 criteria, 'unusual' or 'superhuman' strength, being 'impervious' to pain and 'hyperaggressive' or 'bizarre' behaviour, echo persistent racial stereotypes and may encourage biased diagnosis and treatment: their analysis of the wording, not a measured effect. They cite studies (second-hand) in which Black people were 63% of custody deaths given the label in one study and 56% of cases (against 35% White) in one city, and a meta-analysis finding that being Black was an independent risk factor for death among people given the label. Drug use, they argue, does not explain the gap: in the 2020 US National Survey on Drug Use and Health (second-hand), lifetime use among adults was lower in Black than in White people for powder cocaine (9.6% against 18.6%) and methamphetamine (2.3% against 7.3%), and marginally higher for crack cocaine (4.4% against 4.1%). They recommend that emergency medicine avoid the concept and that renaming alone is not enough, while allowing that future evidence could support a distinct diagnosis. A cross-sectional study of US statewide emergency medical services (ambulance) treatment protocols found online in August 2023 and March 2024 (Fritz et al., 2024; JAMA Network Open, research letter) found protocols for 32 of the 50 states and Washington, DC: 21 of the 32 (65.6%) used the term in 2021 to 2023 and 7 more dropped it in 2023 to 2024 updates, leaving 43.8% still using it in 2024 (14 of 32, editors' calculation), after the American Psychiatric Association (2020), the American Medical Association and, in 2023, the American College of Emergency Physicians had condemned it and California had banned it as a diagnosis. Protocols last updated in 2021 or earlier used the term more often than those updated later (12 of 13 against 9 of 18, P = .02; these two groups cover 31 of the 32, editors' count), and in 2024, 9 of 12 protocols last revised before 2023 did, against 5 of 20 revised in 2023 or 2024 (P = .01). Its limits: only publicly available protocols, which may miss updates, and no statewide protocol for 19 states, which may have local protocols using the term. Neither newer source counts deaths or tests what causes them. ")

ed_patch = {
    "claim": "cl_gen_deaths_excited_delirium",
    "expect": {"version": "0.4.5"},
    "replace": [
        ["statement", "Certainty: very low. Status: contested.", ED_ADD + "Certainty: very low. Status: contested."],
        ["magnitude", "2020 grouped rates are not repaired from unavailable later exchange.",
         "2020 grouped rates are not repaired from unavailable later exchange. Walsh et al. (2023), second-hand: Black people 63% of custody deaths given the label (one study); 56% Black against 35% White of cases in one city; 2020 NSDUH lifetime use, Black against White adults: powder cocaine 9.6% against 18.6%, methamphetamine 2.3% against 7.3%, crack 4.4% against 4.1%. Fritz et al. (2024): statewide protocols found for 32 of 50 states and DC (62.7%); term in 21 of 32 (65.6%) in 2021 to 2023 and in 43.8% (14 of 32, editors' calculation) in 2024; 12 of 13 updated by 2021 against 9 of 18 updated later (P = .02); in 2024, 9 of 12 revised before 2023 against 5 of 20 revised 2023 to 2024 (P = .01)."],
        ["grade.reasoning", "Draft retained.",
         "Version 0.5.0 adds an analysis of the 2009 white paper's language (Walsh et al., 2023) and a study of US state ambulance protocols (Fritz et al., 2024): they bear on the label's standing as a diagnosis and its continued use, not on what causes death, so the very-low certainty for the causal question is unchanged. Draft retained."],
    ],
    "set": {
        "plain": "Is 'excited delirium' a real medical condition? Not as an agreed diagnosis. Apart from US medical examiners, no leading medical body has adopted it, and the US psychiatrists' and doctors' associations opposed it; yet in 2024 almost half of the 32 US state ambulance protocols found online still used the term. Emergency doctors argue that its 2009 signs, such as 'superhuman' strength and feeling no pain, echo old racial stereotypes; studies they cite found it given more often to Black people, though a US survey they cite found fewer Black than White adults had ever used powder cocaine or meth. Severe agitation itself is real and risky. Reviews report no validated criteria or specific autopsy sign. In 168 published cases, force, including sedation and electrical weapons as well as being held down, was recorded in 94 of 104 deaths; only 3 cases explicitly had no force. These selected reports cannot show how often restraint, drugs or the agitated state caused death.",
        "population": "People described as in 'excited delirium' or 'agitated delirium' in published case reports and series (168 cases, to April 2020), and people who died in police or prison custody in studies from 2010 to 2025, as reviewed; the criteria of the 2009 US emergency-medicine white paper (Walsh et al., 2023); and 32 US statewide ambulance treatment protocols, 2021 to 2024 (Fritz et al., 2024)",
        "outcome": "Death, and the cause and manner of death given; whether the label is an accepted diagnosis, and its use in ambulance protocols",
    },
    "evidence_add": ed_ev,
    "bump": "minor",
    "change": "Batch h36 (writer 1654): adds Walsh et al. (2023), an analysis of the 2009 white paper's criteria, the medical bodies' positions and the racial gap in the label's use, and Fritz et al. (2024), the term's use in US statewide ambulance protocols to 2024; new plain paragraph leading with whether the label is an accepted diagnosis; the question joins the myth list (m-policy). Causal certainty unchanged.",
}

# ---------------------------------------------------------------- slim cards
def card(ref, sub, design, detail, can, cannot, sample, exposure, comparison, outcomes, analysis, gap, funding, settle, rob, kf, pmc):
    return {"id": "sc_" + ref, "substance": sub, "reference": ref, "design": design, "design_detail": detail,
            "can_establish": can, "cannot_establish": cannot, "sample": sample, "exposure": exposure,
            "comparison": comparison, "outcomes": outcomes, "analysis": analysis, "interpretation_gap": gap,
            "replication": {"status": "not-attempted"}, "funding": funding, "what_would_settle_it": settle,
            "risk_of_bias": rob, "key_findings": kf,
            "verification": {"status": "first-pass", "first_pass_by": W, "first_pass_on": DAY,
                             "source_read": src(pmc)}}


cards = {}
cards["psilocybin/sc_bradley_2025"] = card(
    "bradley_2025", "psilocybin", "case-series",
    "Single-arm, open-label, nonrandomized pilot trial (NCT04932434) at UCSF: 12 adults with mild to moderate Parkinson's disease and depression and/or anxiety, two psilocybin sessions with psychotherapy; safety primary, efficacy preliminary.",
    "What happened, in safety and symptom scores, to 12 screened people with Parkinson's given psilocybin therapy in a monitored clinic.",
    "Whether psilocybin causes any change (no comparison group, open label), or how safe it is for people with Parkinson's in general or outside a clinic.",
    {"n_total": 12, "recruitment": "Clinic-based trial at UCSF; recruitment route in the supplement, not in the text read.",
     "inclusion_exclusion": "Age 40–75, Hoehn & Yahr 1–3, DSM-5 depressive and/or anxious disorder; excluded significant cardiovascular disease, cognitive impairment, serotonergic and some other medicines, mania or psychotic disorder, current psychosis with loss of insight.",
     "demographics": "7 men, 5 women; mean age 63.2; all White-identified; 7 with lifetime psychedelic use.",
     "attrition": "None: all 12 completed, no missing data.",
     "selection_effects": "Carefully screened volunteers with mild to moderate disease; more than half had used psychedelics before."},
    {"measurement": "Pharmaceutical psilocybin given in the clinic.", "dose_frequency_duration_route": "Two oral sessions about two weeks apart, lower then higher dose (study conditions).", "purity_known": True,
     "polysubstance": "Nine continued carbidopa-levodopa; other drugs not reported beyond exclusions and a urine drug screen."},
    {"controls": "None; change from each person's baseline.", "unmeasured_premorbid": "Not applicable (single arm)."},
    {"instruments": "Adverse events, vital signs, MDS-UPDRS, eSAPS-PD, CSSRS, CANTAB tasks, reversal learning, NPI-Q, MADRS, HAM-A, acceptability questionnaire.",
     "operationalization": "Safety and tolerability primary; symptom scores as preliminary efficacy.", "n_outcomes_tested": 16,
     "multiplicity_correction": "None (raw p-values, exploratory).", "assessor_blinding": "None reported; open label."},
    {"effect_sizes": "MDS-UPDRS I −13.8, II −7.5, III −4.6 at one month; MADRS −9.3, HAM-A −3.8 at three months (mixed models, Hedges' g given).", "preregistration": "registered"},
    {"results_show": "No serious adverse events, no worsening on the Parkinson's scale, common transient side effects, two difficult cases; scores improved in an uncontrolled sample.",
     "claimed": "Abstract: both depression and anxiety improved to a clinically meaningful degree; the HAM-A change at three months (3.8) is below the 4-point threshold the Results cite and was not significant at one month.", "gap_assessment": "minor"},
    {"funder": "An anonymous donor.", "declared_conflicts": "No competing-interests statement in the PMC text read."},
    "A randomized, blinded, placebo-controlled trial in a wider range of people with Parkinson's, with longer follow-up.",
    {"instrument": "ROBINS-I", "domains": [
        {"domain": "Confounding", "judgment": "serious", "note": "No comparison group: expectation, placebo and natural change cannot be separated."},
        {"domain": "Measurement of outcomes", "judgment": "serious", "note": "Open label; self-rated and clinician-rated scales without blinding."},
        {"domain": "Selection of the reported result", "judgment": "moderate", "note": "Registered, but many outcomes with raw p-values."}],
     "overall": "serious", "reasoning": "A small open-label single-arm pilot: good for describing safety events in 12 people, weak for any effect."},
    [{"finding": "No serious adverse events; 10 of 12 had adverse events on each session day (anxiety, nausea, headache, blood pressure rises); two had severe anxiety; one later reported a month of worse motor function and thoughts about future medically assisted dying.", "page": "PMC HTML", "locator": "Results > Safety and tolerability outcomes, 1st and 2nd paragraphs; Table 2"},
     {"finding": "MDS-UPDRS Parts I–III improved at one week and one month; Part IV not significant; two of five CANTAB tasks improved at both time points and a third at one month only; reversal learning improved.", "page": "PMC HTML", "locator": "Results > Safety and tolerability outcomes, 3rd paragraph; Table 3"},
     {"finding": "MADRS −9.3 and HAM-A −3.8 at three months; HAM-A not significant at one month.", "page": "PMC HTML", "locator": "Results > Preliminary efficacy outcomes, 1st paragraph"}],
    BR)

cards["psilocybin/sc_kato_2025"] = card(
    "kato_2025", "psilocybin", "preclinical-animal",
    "Laboratory study: psilocin in human lung and skin fibroblasts cultured to replicative senescence (technical replicates), and psilocybin by gavage monthly for ten months in 58 aged female C57BL/6J mice (30 treated, 28 vehicle), survival to ten months.",
    "Whether, in one laboratory, psilocin delayed senescence of cultured human fibroblasts and more psilocybin-treated old female mice were alive at ten months.",
    "Anything about human lifespan or health, male mice, maximal lifespan, causes of death, or long-term safety.",
    {"n_total": 58, "n_by_group": {"psilocybin": 30, "vehicle": 28}, "recruitment": "Purchased aged mice (The Jackson Laboratory) and commercial cell lines.",
     "selection_effects": "One strain and one sex of mice; commercial cell lines."},
    {"measurement": "Psilocin in culture medium; psilocybin by oral gavage.", "dose_frequency_duration_route": "Monthly for ten months in mice (study conditions).", "purity_known": True, "polysubstance": "Not applicable."},
    {"controls": "Vehicle-treated cells; saline-treated mice, randomly allocated.", "unmeasured_premorbid": "Not applicable."},
    {"instruments": "Population doublings, β-gal, western blots, oxidative stress, telomere length; Kaplan–Meier survival.", "operationalization": "Cell lifespan to replicative senescence; mouse survival at ten months.", "n_outcomes_tested": None,
     "multiplicity_correction": "None reported.", "assessor_blinding": "Not blinded."},
    {"effect_sizes": "Cell lifespan +29%, +57%, +51%; mouse survival 24/30 against 14/28, log-rank p = 0.014.", "preregistration": "none"},
    {"results_show": "Delayed senescence in cultured cells and higher ten-month survival in treated old female mice in one unblinded experiment.",
     "claimed": "Abstract: psilocybin may be a potent geroprotective agent; Discussion: it may be a disruptive pharmacotherapy for healthy ageing.", "gap_assessment": "substantial"},
    {"funder": "Emory School of Medicine I3 Award, Georgia CTSA NIH award, Emory Woodruff Health Sciences Center; VA and other grants to individual authors.", "declared_conflicts": "No competing-interests statement in the PMC text read."},
    "Blinded, adequately powered lifespan studies in both sexes and more than one strain, with causes of death and cancer outcomes, followed by studies in people.",
    {"instrument": "SYRCLE", "domains": [
        {"domain": "Random allocation", "judgment": "low", "note": "Randomly allocated with balanced body weights."},
        {"domain": "Blinding of caregivers and investigators", "judgment": "high", "note": "Not blinded."},
        {"domain": "Blinding of outcome assessment", "judgment": "high", "note": "Not blinded; fur change not measured."},
        {"domain": "Selective outcome reporting", "judgment": "unclear", "note": "No protocol cited."}],
     "overall": "high", "reasoning": "One unblinded experiment; survival is a hard outcome but the causes of death are not given."},
    [{"finding": "Psilocin extended cellular lifespan 29% and 57% in lung fibroblasts and 51% in skin fibroblasts; telomere length preserved.", "page": "PMC HTML", "locator": "Introduction (unheaded text), 2nd paragraph"},
     {"finding": "Ten-month survival 24/30 (80%) psilocybin against 14/28 (50%) vehicle, p = 0.014.", "page": "PMC HTML", "locator": "Introduction (unheaded text), 3rd paragraph; Fig. 2 legend"}],
    KA)

cards["general/sc_walsh_2023"] = card(
    "walsh_2023", "general", "narrative-review",
    "Analysis by emergency physicians of the language of the 2009 ACEP white paper on 'excited delirium', with a narrative review of cited evidence on the label's racial disparity and recommendations.",
    "What the 2009 report's criteria say, the authors' reading of them, and the positions and figures they cite.",
    "Any measured effect of the report's language, a count of deaths, or first-hand figures (all cited second-hand).",
    {"n_total": None, "recruitment": "Not applicable; sources chosen by the authors, no search described.", "selection_effects": "Author-selected literature."},
    {"measurement": "Not applicable.", "polysubstance": "Not applicable."},
    {"controls": "Not applicable.", "unmeasured_premorbid": "Not applicable."},
    {"instruments": "Not applicable.", "operationalization": "Textual analysis of diagnostic criteria.", "n_outcomes_tested": 0, "multiplicity_correction": "Not applicable."},
    {"effect_sizes": "Cited: 63% of custody deaths given the label were Black; 56% Black against 35% White cases in one city; NSDUH 2020 lifetime powder cocaine 9.6% against 18.6%, methamphetamine 2.3% against 7.3%.", "preregistration": "none"},
    {"results_show": "Three of the report's criteria use stereotyped terms; cited studies show the label given more often to Black people.",
     "claimed": "That the language may encourage biased diagnosis and treatment, and that emergency medicine should avoid the concept; the authors allow that future evidence could support a distinct label.", "gap_assessment": "minor"},
    {"funder": "None declared.", "declared_conflicts": "None declared."},
    "Studies testing whether the criteria change clinicians' judgments by a patient's race, and complete counts of encounters and deaths by label and race.",
    {"instrument": "none-applicable", "domains": [
        {"domain": "Systematic search and explicit selection", "judgment": "high", "note": "No search described."},
        {"domain": "Separation of evidence from argument", "judgment": "some-concerns", "note": "Argument clearly labelled as the authors'."}],
     "overall": "high", "reasoning": "An analysis and position paper: usable for the authors' reading and as second-hand figures."},
    [{"finding": "Apart from the National Association of Medical Examiners, no leading medical organization has adopted the diagnosis; AMA and APA opposed it.", "page": "PMC HTML", "locator": "Introduction > A Continuing Lack of Clarity, 1st paragraph"},
     {"finding": "Criteria of superhuman strength, imperviousness to pain and hyperaggression argued to echo racial stereotypes.", "page": "PMC HTML", "locator": "Introduction > Racialized Criteria for Diagnosis, 1st paragraph"},
     {"finding": "Cited NSDUH 2020: lifetime powder cocaine 9.6% Black against 18.6% White adults; methamphetamine 2.3% against 7.3%; crack 4.4% against 4.1%.", "page": "PMC HTML", "locator": "Introduction > Excited Delirium Is a Health Equity Issue, 5th paragraph"}],
    WA)

cards["general/sc_fritz_2024"] = card(
    "fritz_2024", "general", "cross-sectional",
    "Research letter: cross-sectional review of 32 publicly available US statewide EMS treatment protocols (searched August 2023 and March 2024) for the term 'excited delirium', by date of last update; Fisher exact tests.",
    "How many publicly available US statewide ambulance protocols used the term, and whether recently updated ones used it less.",
    "Use in local or regional protocols, in practice by crews, or any effect on patients.",
    {"n_total": 32, "recruitment": "Internet searches for statewide protocols; found for 32 of 50 states and DC.", "selection_effects": "Only publicly available statewide protocols; 19 states without one."},
    {"measurement": "Term in a protocol's title or discussion, not when cited as historical or undesirable.", "polysubstance": "Not applicable."},
    {"controls": "Protocols updated before against after set dates.", "unmeasured_premorbid": "Not applicable."},
    {"instruments": "Document review.", "operationalization": "Presence of the term.", "n_outcomes_tested": 1, "multiplicity_correction": "Not applicable."},
    {"effect_sizes": "21 of 32 (65.6%) in 2021–2023; 43.8% in 2024; 12/13 against 9/18 (P = .02); 9/12 against 5/20 (P = .01).", "preregistration": "unknown"},
    {"results_show": "The term persisted in almost half of statewide protocols in 2024, less often in recently revised ones.",
     "claimed": "That the term has not been fully extinguished from prehospital use; states may consider alternative terminology.", "gap_assessment": "none"},
    {"funder": "Not stated in the PMC text read.", "declared_conflicts": "Not stated in the PMC text read."},
    "A complete census of state, regional and local protocols and of crews' documentation over time.",
    {"instrument": "ROBINS-E", "domains": [
        {"domain": "Selection of participants", "judgment": "some-concerns", "note": "Only publicly available statewide protocols."},
        {"domain": "Measurement of the exposure", "judgment": "low", "note": "Explicit rule for counting the term."}],
     "overall": "some-concerns", "reasoning": "A simple, transparent count of documents; limited by what was publicly available."},
    [{"finding": "Statewide protocols for 32 states; 21 (65.6%) used the term in 2021–2023; 43.8% still in 2024.", "page": "PMC HTML", "locator": "Results, 1st paragraph"},
     {"finding": "12 of 13 updated by 2021 against 9 of 18 later (P = .02); in 2024, 9 of 12 against 5 of 20 (P = .01).", "page": "PMC HTML", "locator": "Results, 2nd paragraph"}],
    FR)

# ---------------------------------------------------------------- plain lines and myth-or-fact cards
simple = {"claims": {
    "cl_psi_parkinsons_pilot": {
        "q": "Is a magic mushroom trip too risky for people with Parkinson's?",
        "topic": "Myths and facts", "myth_section": "m-psychedelics", "pages": ["psilocybin"],
        "short": "Not in one small clinic trial: 12 people with Parkinson's and depression or anxiety had two psilocybin sessions, and none had serious side effects or worse Parkinson's.",
        "but": "Twelve carefully screened people, no comparison group, a clinic with therapists: anxiety, nausea and blood-pressure rises during sessions were common, and two had severe anxiety.",
        "how": [
            "Parkinson's ratings did not get worse: movement and other symptoms and some thinking tasks improved, and depression scores were still lower three months later.",
            "Ten of the 12 had side effects, mostly during sessions: anxiety, nausea, headache and blood-pressure rises that settled by themselves, none needing treatment.",
            "Two had severe anxiety in a session; one later reported a month of worse movement (the ratings did not show it) and thoughts of seeking assisted dying in the future.",
            "People with dementia, serious heart disease, past psychosis or mania, or on many common medicines were kept out; with no comparison group, hope may explain some gains.",
        ],
        "how_src": [["bradley_2025"], ["bradley_2025"], ["bradley_2025"], ["bradley_2025"]],
        "rate": "One open-label pilot of 12 screened people with no comparison group, in a research clinic with a therapist and a night's stay; it shows what happened to them, not how safe it is for others.",
    },
    "cl_psi_lifespan_mice": {
        "q": "Could magic mushrooms help you live longer?",
        "topic": "Myths and facts", "myth_section": "m-psychedelics", "pages": ["psilocybin"],
        "short": "One lab study found longer survival in mice, not people: 24 of 30 old female mice given psilocybin were alive ten months later, against 14 of 28 given salt water.",
        "but": "Mice and cells in dishes, one laboratory, only female mice, ten months: no person was studied, and the authors say effects on cancer need testing.",
        "how": [
            "In dishes, psilocin, what the body turns psilocybin into, kept human lung and skin cells dividing longer before they wore out: 29% to 57% longer.",
            "Treated cells showed fewer signs of ageing and less oxidative stress, and kept longer telomeres, the chromosome end caps that shorten with age.",
            "Treated mice also seemed to have better fur, but this was not measured, and the researchers knew which mice got the drug.",
            "The authors think psilocybin may slow ageing, but say delaying cell ageing could bear on cancer, so long-term use needs testing in animals first.",
        ],
        "how_src": [["kato_2025"], ["kato_2025"], ["kato_2025"], ["kato_2025"]],
        "rate": "One laboratory study in cells and 58 female mice of one strain, followed for ten months and not blinded; findings in dishes and mice often fail in people, and no person was studied.",
    },
    "cl_gen_deaths_excited_delirium": {
        "q": "Is 'excited delirium' a real medical condition?",
        "topic": "Myths and facts", "myth_section": "m-policy", "pages": ["general", "cocaine", "methamphetamine"],
        "short": "Not as an agreed diagnosis: major US medical bodies have rejected it, yet in 2024 almost half of 32 US state ambulance protocols still used it.",
        "but": "Severe agitation is real and risky for the person and for staff; what is disputed is this label, its criteria and what actually causes the deaths.",
        "how": [
            "Apart from US medical examiners, no leading medical body adopted it; US psychiatrists' and doctors' associations opposed it. In 2024, 43.8% of 32 state ambulance protocols still used it.",
            "Emergency doctors argue its 2009 signs, like 'superhuman' strength and feeling no pain, echo racial stereotypes; studies they cite found it given more often to Black people.",
            "Drug use does not explain that gap, they argue: in a 2020 US survey, 9.6% of Black and 18.6% of White adults had ever used powder cocaine; for meth, 2.3% and 7.3%.",
            "Reviews find no validated criteria. In 168 published cases, cocaine was noted in 55 of 104 deaths and force of any kind, sedation included, in 94; such reports cannot show what caused them.",
        ],
        "how_src": [["walsh_2023", "fritz_2024"], ["walsh_2023"], ["walsh_2023"], ["goncalves-dias_2026", "strommer_2020"]],
        "rate": "An analysis of one report's wording, a count of ambulance protocols, and two reviews of case reports picked for publication; none counts all encounters, so what causes these deaths stays unproven.",
    },
},
    "tf": {
        "psilocybin": [
            {"claim": "cl_psi_parkinsons_pilot",
             "statement": "In a small clinic trial, people with Parkinson's given psilocybin with therapy had no serious side effects and no worsening of Parkinson's.",
             "answer": True,
             "why": "That was true for all 12 carefully screened people, with no comparison group. Anxiety, nausea and blood-pressure rises during sessions were common."},
            {"claim": "cl_psi_parkinsons_pilot",
             "statement": "In a small trial of psilocybin for people with Parkinson's, the sessions passed without anxiety or raised blood pressure.",
             "answer": False,
             "why": "Anxiety, nausea and blood-pressure rises were the commonest side effects, and two of 12 had severe anxiety. They settled without medical treatment."},
            {"claim": "cl_psi_lifespan_mice",
             "statement": "In one lab study, old female mice given psilocybin were more often alive ten months later than mice given salt water.",
             "answer": True,
             "why": "24 of 30 were alive, against 14 of 28. It was one laboratory, only female mice, and no people were studied."},
            {"claim": "cl_psi_lifespan_mice",
             "statement": "A 2025 study showed that psilocybin helps people live longer.",
             "answer": False,
             "why": "It studied human cells in dishes and old female mice, not people. More psilocybin-treated mice were alive ten months later."},
        ],
        "general": [
            {"claim": "cl_gen_deaths_excited_delirium",
             "statement": "Apart from US medical examiners, no leading US medical body has adopted 'excited delirium' as a diagnosis.",
             "answer": True,
             "why": "The US psychiatrists' and doctors' associations opposed it, and reviews find no validated criteria or specific autopsy sign."},
            {"claim": "cl_gen_deaths_excited_delirium",
             "statement": "By 2024, every US state ambulance protocol had dropped the term 'excited delirium'.",
             "answer": False,
             "why": "Almost half of the 32 statewide protocols found online still used it in 2024, fewer among those revised in 2023 or 2024."},
        ],
        "cocaine": [
            {"claim": "cl_gen_deaths_excited_delirium",
             "statement": "Black adults in the US are more likely than White adults to have ever used powder cocaine.",
             "answer": False,
             "why": "In a 2020 US survey cited by emergency doctors, 9.6% of Black and 18.6% of White adults had. Yet studies they cite found 'excited delirium' given more often to Black people."},
            {"claim": "cl_gen_deaths_excited_delirium",
             "statement": "Cocaine was noted in about half of the deaths among published cases labelled 'excited delirium' or 'agitated delirium'.",
             "answer": True,
             "why": "It was noted in 55 of 104 deaths, and force in 94. These were reports picked for publication, so they cannot show what caused the deaths."},
        ],
        "methamphetamine": [
            {"claim": "cl_gen_deaths_excited_delirium",
             "statement": "Black adults in the US are more likely than White adults to have ever used meth.",
             "answer": False,
             "why": "In a 2020 US survey cited by emergency doctors, 2.3% of Black and 7.3% of White adults had. Yet studies they cite found 'excited delirium' given more often to Black people."},
            {"claim": "cl_gen_deaths_excited_delirium",
             "statement": "'Excited delirium' is an agreed medical diagnosis for people on meth or cocaine who become extremely agitated.",
             "answer": False,
             "why": "Major US medical bodies have rejected it, and reviews find no validated criteria. Almost half of 32 US state ambulance protocols still used it in 2024."},
        ],
    }}


def dump(rel, obj):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


dump("data/claims/_incoming/v65_w1654.json", [br_claim, ka_claim])
dump("data/claims/_incoming/patch_v65_w1654.json", [ed_patch])
for k, c in cards.items():
    dump(f"data/study-cards/_incoming/{k}.json", c)
dump("data/verification/v65/h36/w1654_simple.json", simple)
print("written")
