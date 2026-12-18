#!/usr/bin/env python3
"""Writer 1656, batch h36: builds the new claims (nitrous oxide and blood clots; methamphetamine heart failure after
stopping), the patch to cl_mdma_lasting_depression (jones_2022c), slim cards and plain lines.
Run: python3 -I data/verification/v65/h36/w1656_make.py"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
TXT = pathlib.Path("/home/claude/v65-scratch/h36/text")
D = "2026-12-18"
N = 1656
W = f"AI reader {N} (v65 writer)"
SRC = {
    "doukhi_2025": "PMC HTML full text, PMC11870820 (all sections and Table 1; figures are not in the text; no funding or competing-interest statement in the text read)",
    "valladares_2025": "PMC HTML full text, PMC12640767 (all sections, Tables 1 and 2 and the disclosures; figures are not in the text)",
    "bhatia_2021": "PMC HTML full text, PMC8842989 (all sections and notes; Tables 1 to 6, the figures and the online supplement are not in the text)",
    "jones_2022c": "PMC HTML full text, PMC9551032 (all sections and Tables 1 to 3; the supplementary table is not in the text)",
}
bad = []


def A(ref, locator, locate, extracted, role="supports"):
    t = (TXT / ref / "pmc.txt").read_text(encoding="utf-8")
    if locate not in t:
        bad.append((ref, locate))
    n = len(locate.split())
    if not 6 <= n <= 15:
        bad.append((ref, f"{n} words: {locate}"))
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": W + ", from the PMC HTML full text", "located_on": D, "source_read": SRC[ref]}


def G(start, rob, inc, ind, imp, pub, certainty, reasoning):
    z = lambda n, note=None: ({"levels": n, "note": note} if note else {"levels": n})
    return {"starting_level": start, "domains": {
        "risk_of_bias": z(*rob), "inconsistency": z(*inc), "indirectness": z(*ind), "imprecision": z(*imp),
        "publication_bias": z(*pub), "large_effect": z(0), "dose_response": z(0), "plausible_confounding": z(0)},
        "certainty": certainty, "reasoning": reasoning}


def C(id, sub, sec, statement, plain, pop, exp, comp, out, rel, mag, ev, grade, status, change):
    return {"id": id, "substance": sub, "section": sec, "statement": statement, "plain": plain, "population": pop,
            "exposure": exp, "comparator": comp, "outcome": out, "relation": rel, "magnitude": mag, "evidence": ev,
            "grade": grade, "status": status, "version": "0.1.0",
            "changelog": [{"version": "0.1.0", "date": D, "change": change}],
            "verification": {"status": "draft", "drafted_by": W, "drafted_on": D}}


# ---------------------------------------------------------------- Myth 1: nitrous oxide and blood clots
ev_n2o = [
    A("doukhi_2025", "Methods > Case Reports, 1st paragraph",
      "French reference center for rare cerebrovascular diseases, Lariboisiere, Paris, France",
      "Two patients admitted in September 2021 and November 2023, followed at the French reference center for rare "
      "cerebrovascular diseases (Lariboisiere, Paris) until August 2024; both did not oppose publication."),
    A("doukhi_2025", "Methods > Literature Search, 1st paragraph",
      "We performed a comprehensive search of the PubMed database, up to August 2024",
      "Literature search of PubMed up to August 2024, limited to English-language articles of the past 5 years; "
      "observational studies, case reports and case series included, plus sources cited in them; review articles excluded.",
      "qualifies"),
    A("doukhi_2025", "Results > Case Presentations > Case 1, 1st and 2nd paragraphs",
      "Laboratory findings showed elevated homocysteine plasma levels at 97.1 µmol/L",
      "Case 1: a 26-year-old man with no remarkable medical history came to the emergency department with a severe headache; "
      "imaging showed venous thrombosis of the left transverse sinus, sigmoid sinus and jugular vein; homocysteine 97.1 µmol/L "
      "(reference under 15) with normal vitamin B9 and B12; thrombophilia testing negative. He had had his second COVID-19 "
      "vaccine dose 12 days before, smoked and drank alcohol frequently."),
    A("doukhi_2025", "Results > Case Presentations > Case 1, 3rd and 4th paragraphs",
      "He had stopped the dabigatran therapy on his own in February 2022",
      "At 1-month follow-up he said he used nitrous oxide regularly, at high doses during social events, and had stopped after "
      "the clot; he had had episodes of passing tingling in the arms while using it. Lost to follow-up, he was readmitted in "
      "August 2022 with a new thrombosis in the left transverse sinus: he had stopped his blood thinner (dabigatran) on his own "
      "in February 2022 and kept using nitrous oxide two to three times per week; homocysteine was still raised, 76.7 µmol/L."),
    A("doukhi_2025", "Results > Case Presentations > Case 2, 1st, 2nd and 4th paragraphs",
      "the patient admitted chronic use of N2O, though the quantity of use was not specified",
      "Case 2: a 21-year-old man with a history of migraine had an intense headache for 1 week; imaging showed a clot in the "
      "left transverse sinus, sigmoid sinus and internal jugular vein; homocysteine 34.3 µmol/L, B9 and B12 normal; "
      "anti-phosphatidylethanolamine antibodies persistently positive; heterozygous for the MTHFR C677T variant. He later admitted "
      "chronic nitrous oxide use, quantity not specified; no recurrence to the last follow-up in August 2024."),
    A("doukhi_2025", "Results > Literature Review, 1st paragraph; Table 1",
      "Patients were mainly young adults, with a median age of 21 years",
      "The review found 10 other cases of cerebral venous thrombosis associated with nitrous oxide use (12 with the two "
      "local cases); patients were mainly young adults, median age 21 years (16 to early 30 years), with a relatively balanced "
      "gender distribution; most reported chronic use over months to years, with no case after a first-time single exposure; "
      "several reported daily or frequent use of large amounts."),
    A("doukhi_2025", "Results > Literature Review, 2nd paragraph",
      "Hyperhomocysteinemia was reported in nine out of twelve cases with a median homocysteine level",
      "Most presented with headaches; seizures in four cases; a few also had nerve damage from nitrous oxide (myeloneuropathy); "
      "damage to brain tissue (bleeding into infarcts or ischaemic lesions) in half of the cases; raised homocysteine in nine "
      "of twelve, median 65 µmol/L (range 26 to 134), five of them with normal vitamin B12; all received blood thinners and B12."),
    A("doukhi_2025", "Results > Literature Review, 2nd paragraph",
      "Additional CVT risk factors were identified in seven of twelve cases, including pregnancy",
      "Additional risk factors for this kind of clot were found in seven of twelve cases: pregnancy, oral contraceptive use, "
      "COVID-19 vaccination, a heterozygous F2 G20210A mutation and antiphospholipid antibodies (Case 2); Table 1 also lists "
      "COVID-19 six weeks before in one case.", "qualifies"),
    A("doukhi_2025", "Results > Literature Review, 3rd paragraph; Table 1, row 'Outcome'",
      "The outcome was generally favorable, with most patients experiencing significant recovery",
      "The outcome was generally favourable, with most patients recovering significantly; recurrence was documented only in "
      "Case 1, potentially associated with resumed nitrous oxide use. Table 1 lists one case (De Valck et al., 2021) with "
      "chronic intracranial hypertension, short-term memory issues and fatigue at 9 months."),
    A("doukhi_2025", "Introduction, 2nd paragraph",
      "the prevalence of thrombotic events was estimated to be 5%",
      "Second-hand: in a study of medical records of people who used nitrous oxide at a large academic medical centre "
      "(Caris et al., 2023, as cited), the prevalence of thrombotic events was estimated at 5%.", "qualifies"),
    A("doukhi_2025", "Discussion, 2nd paragraph",
      "Concurrently, the accumulation of homocysteine results in hyperhomocysteinemia.",
      "Nitrous oxide inactivates vitamin B12 by oxidising its cobalt ion; active B12 is needed by methionine synthase to turn "
      "homocysteine into methionine, so homocysteine accumulates."),
    A("doukhi_2025", "Discussion, 3rd and 4th paragraphs",
      "this resulting hyperhomocysteinemia may contribute as a risk factor, although its role remains controversial",
      "Raised homocysteine may contribute as a risk factor for these clots, although its role remains controversial; randomised "
      "trials have not shown a clear benefit of homocysteine-lowering therapy on first or recurrent venous thrombosis; not all "
      "people with nitrous oxide-related clots have raised homocysteine, other risk factors may act as confounding factors, and "
      "not everyone with nerve damage and raised homocysteine after nitrous oxide develops such a clot.", "qualifies"),
    A("doukhi_2025", "Discussion, 1st paragraph",
      "illustrate a rare but emerging association between recreational N2O use and CVT",
      "The authors describe the two cases and the review as illustrating a rare but emerging association between recreational "
      "nitrous oxide use and cerebral venous thrombosis.", "qualifies"),
    A("valladares_2025", "Case presentation, 1st paragraph",
      "A 31-year-old male with a past medical history of PE one year prior",
      "A 31-year-old man with a pulmonary embolism one year earlier (treated with apixaban for three months) and nitrous oxide "
      "use disorder came to the emergency department with shortness of breath and right calf pain for four days; he reported "
      "ongoing recreational nitrous oxide use."),
    A("valladares_2025", "Case presentation, 3rd paragraph",
      "clot burden extending into both the right and left main pulmonary arteries",
      "CT angiography showed a saddle pulmonary embolism with clot extending into both the right and left main pulmonary "
      "arteries; ultrasound confirmed acute deep vein thrombosis in the right femoral and popliteal veins."),
    A("valladares_2025", "Case presentation, 6th paragraph; Table 1",
      "a markedly elevated homocysteine level of 134 µmol/L (reference range: 5-15 µmol/L)",
      "Protein C and protein S activity normal and no factor V Leiden mutation; homocysteine 134 µmol/L (reference 5-15) and "
      "vitamin B12 low at 142 pg/mL (reference 200-900); folate 5.8 ng/mL (Table 1)."),
    A("valladares_2025", "Case presentation, 5th and 7th paragraphs",
      "He required two days of close monitoring in the ICU",
      "He was admitted to intensive care on intravenous heparin and needed two days of close monitoring there; he remained "
      "stable, needed no advanced interventions and was discharged on apixaban and vitamin B12, with counselling on stopping "
      "nitrous oxide."),
    A("valladares_2025", "Introduction, 4th paragraph",
      "outpatient testing after his previous hospitalization excluded genetic causes",
      "The authors write that his prior pulmonary embolism and ongoing nitrous oxide use raised concern for a raised-homocysteine "
      "state, and that outpatient testing after his previous hospitalisation excluded genetic causes, supporting functional "
      "vitamin B12 deficiency from nitrous oxide as the likely mechanism.", "qualifies"),
    A("valladares_2025", "Introduction, 3rd paragraph",
      "Available evidence is largely limited to isolated case reports and small case series",
      "The exact mechanisms by which nitrous oxide exposure precipitates these events remain unclear; available evidence is "
      "largely limited to isolated case reports and small case series, with no clinical trials to establish a robust causal "
      "relationship.", "qualifies"),
    A("valladares_2025", "Conclusions, 1st paragraph",
      "Although this report describes a single case and has limited generalizability",
      "The authors note that the report describes a single case and has limited generalizability.", "qualifies"),
]

st_n2o = (
    "Nitrous oxide (laughing gas) has been linked to blood clots in the veins in published reports of single cases; these show "
    "that such clots can occur in people who use it, not how often, and they cannot show that the gas caused them. At a French "
    "reference centre for rare cerebrovascular diseases in Paris (Doukhi et al., 2025; Brain and Behavior; two cases and a "
    "narrative review of English-language PubMed reports from the past 5 years, searched to August 2024; no funding or "
    "competing-interest statement in the text read), two young men, aged 26 and 21, came to hospital with severe headache and "
    "had a clot in the veins that drain the brain (cerebral venous thrombosis). Both had raised homocysteine (97.1 and 34.3 "
    "µmol/L; reference under 15) with normal vitamin B12 in the blood, and both said only later that they used nitrous oxide "
    "regularly. The first had also had a COVID-19 vaccine 12 days before; the second had antiphospholipid antibodies, a known "
    "clotting risk. The first, who had stopped using after his clot, stopped his blood thinner on his own, went back to "
    "nitrous oxide and had a new clot in the same place in August 2022; the second had no recurrence to August 2024. With 10 "
    "published cases, the 12 people were mainly young adults (median age 21, 16 to early 30s); most reported regular use over "
    "months to years and none followed a single first-time use; 9 of 12 had raised homocysteine (median 65 µmol/L, range 26 to "
    "134), five of them with normal B12; 7 of 12 had another known risk factor for such clots (pregnancy, the contraceptive "
    "pill, a clotting gene variant, a COVID-19 vaccine, antiphospholipid antibodies); half had damage to the brain tissue, such "
    "as bleeding or strokes, and four had seizures. All were given blood thinners and B12; most recovered well, but one still "
    "had raised pressure in the head, memory problems and fatigue at 9 months. The authors cite, second-hand, an academic "
    "centre's records in which 5% of people who used nitrous oxide had a clotting event. In a case report in Cureus "
    "(Valladares et al., 2025; no funding), a 31-year-old man with nitrous oxide use disorder, who had had a lung clot a year "
    "before, came with breathlessness and calf pain during ongoing use: he had a large clot across both main lung arteries "
    "(saddle pulmonary embolism) and a clot in a leg vein; homocysteine was 134 µmol/L (reference 5 to 15) and B12 low (142 "
    "pg/mL; reference 200 to 900), and tests for inherited clotting disorders were normal. He spent two days in intensive care "
    "and went home stable on a blood thinner and B12. The mechanism both papers propose: nitrous oxide inactivates vitamin B12, "
    "homocysteine builds up, and raised homocysteine may make blood clot more easily; Doukhi et al. say its role remains "
    "controversial, that trials lowering homocysteine did not clearly reduce venous clots, and that not everyone with such a "
    "clot has raised homocysteine. Limits: single cases reported because something went wrong, with no count of people "
    "exposed and no comparison group; other risk factors in more than half of the brain-vein cases; Valladares et al. say the "
    "evidence is largely isolated case reports and small series, with no trials to establish cause, and that theirs is one case "
    "of limited generalizability. Doukhi et al. call the link rare but emerging. Certainty: very low. Status: replicated."
)
pl_n2o = (
    "Can laughing gas cause blood clots? Doctors have reported clots in people who use it. A Paris hospital described two "
    "young men who got a clot in the veins of the brain while using nitrous oxide regularly, and found 10 more such cases in "
    "published reports: mostly people around 21, mostly using it often for months or years. One of the two men had a second "
    "clot after he went back to the gas and stopped his blood thinner. Another report describes a 31-year-old man, who had had "
    "a lung clot before, with a large clot in his lungs and one in his leg while he kept using it; he needed two days of "
    "intensive care. Most had high levels of homocysteine, a substance that builds up when the gas knocks out vitamin B12 and "
    "that may make blood clot more easily, but its role is not settled. More than half of the brain-vein cases had other "
    "reasons to clot too. These are single cases: they show it can happen, not how often, and they cannot prove the gas was "
    "the cause."
)
cl_n2o = C(
    "cl_n2o_blood_clots", "nitrous-oxide", 6, st_n2o, pl_n2o,
    "Two men aged 26 and 21 treated at a Paris reference centre for rare cerebrovascular diseases, 10 published cases of "
    "cerebral venous thrombosis after nitrous oxide use, and one 31-year-old man with saddle pulmonary embolism",
    "Regular recreational nitrous oxide use, by the person's own account (amounts often unstated)",
    "None (case reports and a narrative review of case reports)",
    "Cerebral venous thrombosis, pulmonary embolism and deep vein thrombosis; homocysteine and vitamin B12; recovery and recurrence",
    "describes",
    "Cerebral venous thrombosis: 12 cases (2 local, 10 published), median age 21; raised homocysteine in 9 of 12 (median 65 "
    "µmol/L, range 26-134), 5 of them with normal B12; other clotting risk factors in 7 of 12; brain tissue damage in half; "
    "seizures in 4; one recurrence after resumed use; one with lasting raised intracranial pressure, memory problems and "
    "fatigue at 9 months. Pulmonary embolism: one saddle embolism with leg-vein clot, homocysteine 134 µmol/L, B12 142 pg/mL. "
    "Second-hand: thrombotic events in 5% of people who used nitrous oxide in one academic centre's records.",
    ev_n2o,
    G("low", (1, "Single cases, reported because something went wrong; use self-reported and often disclosed late; other "
                 "clotting risk factors in 7 of 12 brain-vein cases and an earlier clot in the lung-clot case."),
      (0, "The reports point the same way."),
      (1, "The question is whether the gas causes clots in people who use it; case reports give no count of people exposed "
          "and no comparison group."),
      (0, "Not an estimate; described cases."),
      (0, "Not assessable; case reports favour striking events."),
      "very-low",
      "Case reports start low; down one for risk of bias and one for indirectness gives very low, the lowest level. They show "
      "that clots have occurred in young people using nitrous oxide, not how often or that the gas caused them. Two "
      "independent reports, from different teams, in the same direction: replicated."),
    "replicated",
    f"New answer (v65 h36, {W}): blood clots reported with nitrous oxide use (Doukhi 2025, Valladares 2025).")

# ---------------------------------------------------------------- Myth 3: methamphetamine heart failure after stopping
ev_meth = [
    A("bhatia_2021", "Methods > Study design, 1st paragraph",
      "We performed a retrospective cohort study at the University of California, San Diego Medical Center",
      "Retrospective cohort study from the electronic medical records of the University of California, San Diego Medical "
      "Center: adults with heart failure seen from 1 January 2005 to 30 June 2016; 100 people with diagnosis codes for both "
      "heart failure and methamphetamine use and at least two echocardiograms were randomly selected as a sample of "
      "convenience, with 100 contemporaneous controls with heart failure and no methamphetamine code."),
    A("bhatia_2021", "Methods > Study design, 2nd paragraph",
      "Methamphetamine use was confirmed by urine toxicology results positive for methamphetamine",
      "After chart review, methamphetamine use was confirmed by a positive urine test at the time of the first echocardiogram, "
      "and methamphetamine-associated heart failure required a physician's diagnosis and no other identified cause."),
    A("bhatia_2021", "Methods > Data collection, 1st paragraph",
      "defined as a negative test nearest to the conclusion of the initial 12-month follow-up period",
      "Echocardiograms collected at baseline, 6 and 12 months; urine tests every 6 months up to 24 months; stopping "
      "(cessation) defined as a negative urine test nearest the end of the first 12 months; clinical outcomes (emergency "
      "visits, admissions, heart failure admissions, deaths) collected from months 12 to 24."),
    A("bhatia_2021", "Results > Study population, 1st paragraph",
      "Among the METHrEF patients, 14 demonstrated continued methamphetamine use, while 14 demonstrated methamphetamine cessation",
      "Final sample: 51 people with heart failure with reduced ejection fraction (28 with methamphetamine use, 23 controls) and "
      "60 with preserved ejection fraction (28 with methamphetamine use, 32 controls); in the reduced group 14 continued and 14 "
      "stopped at 1 year; in the preserved group 15 continued and 13 stopped."),
    A("bhatia_2021", "Results > Heart failure with reduced ejection fraction, 1st paragraph",
      "Patients with METHrEF were on average younger (51±9 vs 60±13 years",
      "People with methamphetamine-associated reduced ejection fraction were younger than controls (mean 51 against 60 years) "
      "and more often men (82.1% against 52.2%), and had lower ejection fraction (30.2% against 36.0%, p=0.036); heart failure "
      "prescriptions did not differ significantly between the groups."),
    A("bhatia_2021", "Results > Heart failure with reduced ejection fraction, 2nd paragraph",
      "methamphetamine cessation was associated with improvement in EF in absolute terms",
      "At 1 year, stopping was associated with an absolute rise in ejection fraction of 10.6% (SD 13.1, p=0.009), similar to "
      "controls (10.8%, SD 12.6, p<0.001); those who kept using showed no change. An improvement of at least 10% was seen in "
      "78.6% of those who stopped (printed 'n=18'), 73.9% (17) of controls and 14.3% (2) of those who kept using (p<0.01). "
      "Editors' note: 78.6% of the 14 who stopped is 11, not 18."),
    A("bhatia_2021", "Abstract, Results",
      "fewer heart failure admissions per year compared with continued use",
      "Stopping was associated with fewer heart failure admissions per year than continued use: median 0.0 (IQR 0.0-1.0) "
      "against median 2.0 (IQR 1.0-3.0), p=0.039."),
    A("bhatia_2021", "Results > Heart failure with reduced ejection fraction, 3rd paragraph",
      "remained significant after multivariable adjustment for potential confounding variables",
      "From months 12 to 24, those who kept using had similar emergency visit rates, more hospital admissions and significantly "
      "more heart failure admissions than those who stopped; the higher heart failure admission risk remained significant "
      "after multivariable adjustment; no deaths were observed; urine results at 24 months were available for 19 of 28, and "
      "three (37.5%) in the group who stopped had a positive urine test at some point between 1 and 2 years."),
    A("bhatia_2021", "Discussion, 1st paragraph",
      "significant residual risk of clinical HF remains",
      "Emergency visits, hospital admissions and heart failure admissions remained more common in those who stopped than in "
      "controls; the authors suggest that while heart scan measures may be reversed to a degree, significant residual risk of "
      "clinical heart failure remains; adherence to prescribed medicines was not certain.", "qualifies"),
    A("bhatia_2021", "Results > Heart failure with preserved ejection fraction, 3rd paragraph",
      "Among those with continued methamphetamine use, 26.7% developed HFrEF",
      "In preserved ejection fraction, no other significant changes in heart scan measures; 26.7% of those who kept using "
      "developed reduced ejection fraction, against 7.7% of those who stopped and 12.5% of controls (p=0.316).", "qualifies"),
    A("bhatia_2021", "Results > Heart failure with preserved ejection fraction, 4th paragraph",
      "There were no significant differences in ED visits per year, hospital admissions per year",
      "In preserved ejection fraction, no significant differences in emergency visits, admissions or heart failure admissions "
      "between those who kept using and those who stopped in unadjusted analyses; after adjustment, model 1 showed more of "
      "each with continued use, and model 2 only more hospital admissions; one death in each of the three groups (p=0.796).",
      "qualifies"),
    A("bhatia_2021", "Discussion, 4th paragraph",
      "It was conducted as a retrospective chart review, which is subject to inherent biases",
      "Limits named by the authors: retrospective chart review; heart failure not always a new diagnosis; unequal time from "
      "stopping to the last scan; urine tests may not represent long-term use; a high rate of recurrent use, likely biasing "
      "results towards the null; medicine use not confirmed; exploratory adjusted models limited by the small sample; people "
      "who died or were lost to follow-up not included; many people with methamphetamine use likely enrolled during emergency "
      "visits or hospital stays.", "qualifies"),
    A("bhatia_2021", "Discussion, 5th paragraph",
      "HF, and suggesting that METHrEF may be reversible",
      "The authors conclude that people with methamphetamine-associated reduced ejection fraction who stop had significant "
      "improvement in heart function and fewer heart failure admissions, suggesting that this form may be reversible.",
      "qualifies"),
]
st_meth = (
    "Heart failure linked to methamphetamine is not always permanent: in one US records study, people whose weak heart pumping "
    "was linked to methamphetamine and who stopped using it improved about as much over a year as people with heart failure "
    "from other causes, while those who kept using did not improve. At the University of California, San Diego Medical Center "
    "(Bhatia et al., 2021; Heart; a retrospective cohort from the medical records of adults with heart failure seen from 2005 "
    "to 2016; partly funded by the US National Institutes of Health; no competing interests declared), 28 people had "
    "methamphetamine-associated heart failure with reduced ejection fraction (the share of blood the heart's main chamber "
    "pumps out with each beat, below 50%; methamphetamine confirmed by a positive urine test at the first heart scan; mean age "
    "51, 82.1% men), compared with 23 people with the same kind of heart failure and no methamphetamine use. Although younger "
    "(51 against 60), the methamphetamine group had weaker pumping at the start (ejection fraction 30.2% against 36.0%). "
    "Stopping was judged by a negative urine test nearest the end of the first year: 14 had stopped and 14 kept using. Over "
    "that year, ejection fraction rose by 10.6 points on average (SD 13.1, p=0.009) in those who stopped, similar to the "
    "controls' 10.8 (SD 12.6), while those who kept using showed no change; a rise of at least 10 points was seen in 78.6% of "
    "those who stopped, 73.9% of controls and 14.3% (2) of those who kept using (p<0.01). In the following year, those who "
    "kept using had more heart failure admissions per year (median 2.0, IQR 1.0 to 3.0, against 0.0, IQR 0.0 to 1.0; "
    "p=0.039), a difference that held after adjustment for other factors in an exploratory analysis; no deaths were seen. The "
    "harm did not vanish: emergency visits and hospital admissions stayed more common in those who stopped than in the "
    "controls, which the authors read as significant remaining risk. In 28 people with methamphetamine-associated heart "
    "failure with preserved ejection fraction (a heart that still pumps normally; 13 stopped, 15 kept using), stopping brought "
    "no significant improvement in heart scans, and no difference in hospital visits in the main analysis (in adjusted "
    "models, those who kept using had more admissions); 26.7% of those who kept using developed reduced ejection fraction, "
    "against 7.7% of those who stopped and 12.5% of controls, not a significant difference (p=0.316); there was one death in "
    "each group. Limits named by the authors: a retrospective chart review in one health system; who stopped was not random "
    "and was judged from urine tests that may not reflect long-term use, and three (37.5%) of those who stopped had a "
    "positive test in the second year; only people with repeated heart scans were included, so those who died or were lost "
    "to follow-up were left out; medicine use could not be confirmed; the small numbers limit the adjusted analyses. The paper "
    "prints 'n=18' beside the 78.6% of those who stopped (editors' calculation: 78.6% of 14 is 11). The authors conclude that "
    "this form of heart failure may be reversible. Certainty: very low. Status: single study."
)
pl_meth = (
    "Is heart damage from meth permanent? Not always, in one small study. US hospital records showed 28 people whose weak "
    "heart pumping was linked to meth. Over a year, the 14 who stopped, judged by urine tests, improved their pumping by about "
    "11 points on average, about as much as people whose heart failure had other causes, and in the next year they needed "
    "fewer hospital stays for heart failure; the 14 who kept using did not improve. But the harm is real: even those who "
    "stopped still went to emergency and hospital more often than people with other heart failure, and in 28 people whose "
    "heart still pumped normally but was failing, stopping brought no clear improvement. Who stopped was not random, some "
    "used again, and the study looked back at records from one health system, so it cannot prove that stopping caused the "
    "recovery."
)
cl_meth = C(
    "cl_meth_heart_failure_recovery", "methamphetamine", 9, st_meth, pl_meth,
    "Adults with heart failure and urine-confirmed methamphetamine use at the University of California, San Diego Medical "
    "Center, 2005-2016 (28 with reduced and 28 with preserved ejection fraction), and contemporaneous heart failure controls "
    "without methamphetamine use (23 and 32)",
    "Stopping methamphetamine, judged by a negative urine test nearest the end of the first year, against continued use",
    "Continued methamphetamine use; heart failure controls without methamphetamine use",
    "Change in ejection fraction over 12 months; emergency visits, admissions and heart failure admissions in months 12-24; deaths",
    "is-associated-with",
    "Reduced ejection fraction: change at 1 year +10.6% points (SD 13.1, p=0.009) after stopping, +10.8 (SD 12.6) in "
    "controls, no change with continued use; rise of at least 10 points in 78.6% stopped, 73.9% controls, 14.3% continued "
    "(p<0.01); heart failure admissions per year in months 12-24, median 0.0 (IQR 0.0-1.0) stopped against 2.0 (1.0-3.0) "
    "continued (p=0.039). Preserved ejection fraction: no significant improvement; reduced ejection fraction developed in "
    "26.7% continued, 7.7% stopped, 12.5% controls (p=0.316).",
    ev_meth,
    G("low", (1, "Retrospective records; who stopped was not random and was judged from urine tests, with relapse in the "
                 "second year; only people with repeated scans included; medicine use not confirmed."),
      (0, "One study."),
      (0, "The people and outcomes match the question."),
      (1, "14 people in each reduced-ejection-fraction group; wide standard deviations."),
      (0, "Not assessable."),
      "very-low",
      "Observational evidence starts low; down one for risk of bias and one for imprecision gives very low. It shows that "
      "recovery of pumping after stopping happened in this group, not that stopping caused it. One study: single-study."),
    "single-study",
    f"New answer (v65 h36, {W}): heart failure with methamphetamine use and after stopping (Bhatia 2021).")

# ---------------------------------------------------------------- Myth 2: patch to cl_mdma_lasting_depression
ev_j = [
    A("jones_2022c", "Method, 1st paragraph",
      "a yearly survey that collects data on mental health outcomes and substance use patterns",
      "Data from the National Survey on Drug Use and Health (NSDUH), 2008-2019, a yearly survey of a nationally "
      "representative sample of the United States population (total unweighted N = 484,732)."),
    A("jones_2022c", "Method > Independent variables/covariates, 1st paragraph",
      "we controlled for the following factors: sex (male or female), age",
      "Lifetime use (yes/no) of MDMA and of psilocybin; models controlled for sex, age, education, self-reported risky "
      "behaviour, household income, marital status, survey year and lifetime use of other psychedelics, other illegal "
      "substances and commonly misused legal or medicinal substances (including marijuana)."),
    A("jones_2022c", "Method > Dependent variables > Past month psychological distress, 1st paragraph",
      "individuals who scored 13 or greater (out of 24) were coded positively",
      "Past-month serious psychological distress: a score of 13 or more out of 24 on the six K6 items (nervous, hopeless, "
      "restless, so sad nothing could cheer you up, everything an effort, worthless)."),
    A("jones_2022c", "Method > Dependent variables > Past year suicidal thinking and planning, 1st paragraph",
      "our prior work did not find any protective associations between psychedelic use and suicide attempts",
      "Past-year suicidal ideation (seriously thought about trying to kill yourself) and past-year suicide planning; the "
      "survey's past-year suicide attempt item was not analysed because the team's prior work found no protective "
      "associations between psychedelic use and suicide attempts.", "qualifies"),
    A("jones_2022c", "Results > Associations between MDMA use and psilocybin use and psychological distress and suicidality, "
      "stratified by race and ethnicity, 1st paragraph; Table 3, rows 'White'",
      "For White participants, lifetime MDMA use conferred lowered odds of all three outcomes",
      "White adults, lifetime MDMA use, adjusted odds ratio (95% CI): past-month psychological distress 0.89 (0.82, 0.96), "
      "past-year suicidal ideation 0.85 (0.78, 0.93), past-year suicidal planning 0.82 (0.70, 0.96); lifetime psilocybin use: "
      "distress 0.80 (0.75, 0.87), suicidal ideation 0.90 (0.82, 0.98), planning 0.90 (0.76, 1.07)."),
    A("jones_2022c", "Results > Associations between MDMA use and psilocybin use and psychological distress and suicidality, "
      "stratified by race and ethnicity, 1st paragraph; Table 3, rows 'Black', 'Indigenous', 'Asian', 'Multiracial', 'Hispanic'",
      "For Black, Indigenous, and Multiracial participants, MDMA and psilocybin use were not associated",
      "Hispanic adults: MDMA went with lower odds of past-year suicidal ideation only (0.81; 0.65, 0.99), psilocybin with lower "
      "odds of past-month distress (0.61; 0.48, 0.79). Asian adults: only psilocybin went with lower odds of distress (0.34; "
      "0.18, 0.64). Black, Indigenous and Multiracial adults: MDMA and psilocybin not associated with lower odds of any outcome "
      "(for example Black adults, MDMA: distress 1.12 (0.91, 1.38), suicidal ideation 1.07 (0.87, 1.32), planning 1.13 (0.79, "
      "1.60)); in Table 3 no confidence interval for MDMA in these groups or Asian adults excludes 1.", "qualifies"),
    A("jones_2022c", "Discussion > Limitations, 2nd paragraph",
      "the reported associations are correlational and we cannot assume causality",
      "The associations are correlational: the authors cannot infer that MDMA or psilocybin decrease distress and suicidality "
      "in White participants, nor that they fail to do so in Black, Indigenous and Multiracial participants; street MDMA is "
      "impure and varies widely; lifetime yes/no use gives no clear order in time; frequency, dose, purity and context of use "
      "were not assessed.", "qualifies"),
    A("jones_2022c", "Discussion > Limitations, 3rd paragraph",
      "underreporting is another limitation to this study, particularly for racial and ethnic minorities",
      "Under-reporting of illegal drug use is a limitation, particularly for racial and ethnic minorities, who face heightened "
      "risk of legal repercussions; it may have lowered the power to detect associations in these groups.", "qualifies"),
    A("jones_2022c", "Discussion > Potential mechanisms > Pre-drug and third-variable factors, 1st paragraph",
      "It is plausible that third variable factors and pre-drug differences explain the differing associations",
      "Third-variable factors and pre-drug differences (such as greater openness or spirituality, or sociodemographic "
      "differences such as socioeconomic status and education) may explain the associations and why protective associations "
      "were found only for White participants.", "qualifies"),
]

OLD_FIRST = "Whether ecstasy causes lasting depression is not shown by the two studies read here."
NEW_FIRST = ("Whether ecstasy causes lasting depression is not shown by the three studies read here, and the largest, a US "
             "national survey, found that White adults who had ever used MDMA had slightly lower, not higher, odds of recent "
             "serious distress and of suicidal thoughts and plans.")
OLD_BOTH = "Both studies rest on what people said about their mood and their drug use."
NEW_BOTH = (
    "In the National Survey on Drug Use and Health, 2008 to 2019 (Jones & Nock, 2022; Scientific Reports; funded by the "
    "Source Research Foundation; 484,732 adults in a yearly survey of a nationally representative US sample), weighted models "
    "adjusted for sex, age, education, income, marital status, risk-taking, survey year and lifetime use of many other drugs "
    "found that, among White adults, having ever used MDMA went with slightly lower odds of serious psychological distress in "
    "the past month (13 or more of 24 on the K6 questionnaire; adjusted odds ratio 0.89, 95% CI 0.82 to 0.96), of seriously "
    "thinking about suicide in the past year (0.85, 0.78 to 0.93) and of making a suicide plan in the past year (0.82, 0.70 "
    "to 0.96); having ever used psilocybin went with lower odds of distress (0.80, 0.75 to 0.87) and of suicidal thinking "
    "(0.90, 0.82 to 0.98). The links differed by race and ethnicity: among Hispanic adults MDMA went with lower odds of "
    "suicidal thinking only (0.81, 0.65 to 0.99), and among Black, Indigenous, Asian and Multiracial adults MDMA went with "
    "neither lower nor significantly higher odds of any of the three (for example, Black adults: distress 1.12, 0.91 to "
    "1.38); psilocybin went with lower odds of distress among Hispanic (0.61) and Asian (0.34) adults only. Suicide attempts "
    "were not analysed, because the team's earlier work on the same survey had found no protective link with them. The "
    "authors stress that the links are correlational and cannot show that MDMA lowers distress in some groups or fails to in "
    "others: use was asked as ever or never and the outcomes covered the past month or year, so the order of events is "
    "unknown; street MDMA is impure; how much, how often and in what setting people used was not asked; drug use may be "
    "under-reported, more so by minority groups facing greater legal risk, which may have hidden links in those groups; and "
    "earlier differences between people who choose to use (such as openness, income or education) may explain the "
    "findings. All three studies rest on what people said about their mood and their drug use.")

pl_mdma = (
    "Does ecstasy leave people depressed or suicidal? Not in the largest study read here. In a US national survey of 484,732 "
    "adults, White adults who had ever used MDMA had slightly lower, not higher, odds of serious distress in the past month and "
    "of suicidal thoughts or plans in the past year, after other drug use and background were taken into account. In Black, "
    "Indigenous, Asian and Multiracial adults there was no clear link either way, and in Hispanic adults only lower odds of "
    "suicidal thoughts. The survey asked people once and cannot show that MDMA caused any of this: people who choose to use it "
    "may differ to begin with. In a small Cambridge study, people who used ecstasy scored a little higher on a depression "
    "questionnaire than people who used no drugs, but not significantly higher than people who used other drugs and never "
    "ecstasy; people who had stopped scored highest, but they had also used more of other drugs. In another survey, more than "
    "a third of people who use ecstasy regularly said it makes them depressed in the long run. Studies that look at people "
    "only once cannot tell which came first, the ecstasy or the mood."
)

patch = [{
    "claim": "cl_mdma_lasting_depression",
    "expect": {"version": "0.2.2"},
    "replace": [["statement", OLD_FIRST, NEW_FIRST], ["statement", OLD_BOTH, NEW_BOTH]],
    "set": {
        "plain": pl_mdma,
        "population": "Adults in Cambridge, UK, recruited by advertisement and without diagnosed psychiatric disorders "
                      "(current and former ecstasy use, other illegal drug use without ecstasy, little or no illegal drug "
                      "use); 430 people in London and Manchester using ecstasy at least every two months, aged 17 to 36; and "
                      "484,732 US adults in the National Survey on Drug Use and Health, 2008-2019, analysed by race and "
                      "ethnicity",
        "exposure": "Repeated ecstasy use (at least 30 occasions in Cambridge; regular use for at least a year in the London "
                    "and Manchester survey), by self-report; tablet contents not tested; in the US survey, ever having used "
                    "MDMA (and, separately, psilocybin), yes or no",
        "comparator": "People who used other illegal drugs but never ecstasy, and people with little or no illegal drug use "
                      "(Cambridge); within the London and Manchester survey, people who did and did not report long-term "
                      "depression; in the US survey, adults of the same racial or ethnic group who had never used MDMA, "
                      "adjusted for other drug use and background",
        "outcome": "Beck Depression Inventory score at least 3 weeks after last use, or at least a year after stopping; "
                   "self-attributed long-term depression; past-month serious psychological distress (K6) and past-year "
                   "suicidal thinking and planning (US survey)",
        "magnitude": "Beck Depression Inventory, mean (SD): current ecstasy use 7.9 (6.5), n=30; other illegal drugs, never "
                     "ecstasy 6.0 (5.4), n=30; little or no illegal drug use 3.8 (2.8), n=30; stopped at least a year 12.6 "
                     "(9.5), n=20. Overall F(3,106)=5.88, P<0.001; current use against other drugs P=0.74, against little "
                     "drug use P<0.05; stopped against little drug use P<0.01, against other drugs P=0.09. Within current "
                     "use, score and frequency of use r=0.43, P=0.02. Survey: 'I get depressed' chosen as a long-term effect "
                     "by 37.4% of 398. US survey (NSDUH 2008-2019, n=484,732), lifetime MDMA use, adjusted odds ratio (95% "
                     "CI), White adults: past-month serious distress 0.89 (0.82-0.96), past-year suicidal ideation 0.85 "
                     "(0.78-0.93), suicide planning 0.82 (0.70-0.96); Hispanic adults: suicidal ideation 0.81 (0.65-0.99); "
                     "Black, Indigenous, Asian and Multiracial adults: no significant association for MDMA.",
        "grade.domains.risk_of_bias.note": "Cross-sectional comparisons of self-selected groups; the current-use group was "
            "picked from 73 to match the controls; depression and drug use are self-reported; the survey's depression item "
            "is self-attributed and its sample excludes people who stopped; the US survey asks lifetime use and recent "
            "outcomes once, so the order of events is unknown, and under-reporting may differ by group.",
        "grade.domains.inconsistency.note": "The studies measure different things (questionnaire scores, self-attributed "
            "depression, recent distress and suicidal thinking) and are not counted against each other; the US survey's "
            "links differ by racial and ethnic group.",
        "grade.domains.indirectness.note": "People with diagnosed psychiatric disorders were excluded in Cambridge, so "
            "clinical depression is outside the study; the London and Manchester survey records what people put down to "
            "ecstasy, not measured depression; the US survey measures distress and suicidal thinking, not depression, "
            "against lifetime use.",
        "grade.domains.imprecision.levels": 0,
        "grade.domains.imprecision.note": "The Cambridge groups are small (20 to 30, no confidence intervals), but the US "
            "survey's estimates for White adults are precise; not downgraded further.",
        "grade.reasoning": "Observational evidence starts low; risk of bias and indirectness each -1 give very low. "
            "Insufficient evidence: scores were higher than in people using no drugs but not than in people using other "
            "drugs, the largest survey found slightly lower odds of distress and suicidal thinking in White adults and no "
            "clear link in most other groups, and none of these designs can show which came first. Status mixed because the "
            "studies point different ways.",
    },
    "evidence_add": ev_j,
    "bump": "minor",
    "change": f"Patch (v65 h36, {W}): Jones & Nock (2022), US national survey, added; lead, plain, population, exposure, "
              "comparator, outcome, magnitude and grading notes updated (imprecision no longer downgraded; certainty "
              "unchanged).",
}]

# ---------------------------------------------------------------- slim cards
def card(ref, sub, design, detail, can, cannot, sample, exposure, comparison, outcomes, analysis, gap, funding, settle, rob,
         kf):
    return {"id": "sc_" + ref, "substance": sub, "reference": ref, "design": design, "design_detail": detail,
            "can_establish": can, "cannot_establish": cannot, "sample": sample, "exposure": exposure,
            "comparison": comparison, "outcomes": outcomes, "analysis": analysis, "interpretation_gap": gap,
            "replication": {"status": "not-attempted"}, "funding": funding, "what_would_settle_it": settle,
            "risk_of_bias": rob,
            "key_findings": [{"finding": f, "page": "PMC HTML", "locator": l} for f, l in kf],
            "verification": {"status": "first-pass", "first_pass_by": W, "first_pass_on": D, "source_read": SRC[ref]}}


cards = {
    "nitrous-oxide/sc_doukhi_2025.json": card(
        "doukhi_2025", "nitrous-oxide", "case-series",
        "Two cases of cerebral venous thrombosis with nitrous oxide use at a Paris reference centre, with a narrative review "
        "of 10 published cases (PubMed, English, past 5 years, to August 2024).",
        "That brain-vein clots have occurred in young people using nitrous oxide, and what those cases had in common.",
        "How often clots occur in people who use nitrous oxide, or that the gas caused them.",
        {"n_total": 12, "recruitment": "Two local patients (2021, 2023) and 10 published case reports.",
         "selection_effects": "Cases reported because a clot occurred; narrative search of one database."},
        {"measurement": "Self-reported nitrous oxide use, often disclosed weeks later; amounts often unstated.",
         "polysubstance": "Alcohol, smoking and cannabis noted in the local cases."},
        {"controls": "None.", "unmeasured_premorbid": "Other clotting risk factors in 7 of 12."},
        {"instruments": "Brain imaging, blood tests (homocysteine, B12, thrombophilia).",
         "operationalization": "Cerebral venous thrombosis on CT or MRI.", "n_outcomes_tested": 1,
         "multiplicity_correction": "Not applicable."},
        {"effect_sizes": "Raised homocysteine in 9 of 12; one recurrence after resumed use.", "preregistration": "none"},
        {"results_show": "Clots in 12 young people who used nitrous oxide, most with raised homocysteine.",
         "claimed": "An emerging association; clinicians should consider nitrous oxide as a potential cause.",
         "gap_assessment": "minor"},
        {"funder": "Not stated in the text read.", "declared_conflicts": "Not stated in the text read."},
        "Cohort or case-control studies counting clots in people who do and do not use nitrous oxide.",
        {"instrument": "none-applicable", "domains": [
            {"domain": "Case selection", "judgment": "high", "note": "Reported cases only; narrative search."},
            {"domain": "Confounding", "judgment": "high", "note": "Other clotting risks in 7 of 12."}],
         "overall": "high", "reasoning": "Case series with no comparison group."},
        [("Case 1: 26-year-old man, CVT, homocysteine 97.1, recurrence after resumed use and stopping anticoagulant.",
          "Results > Case Presentations > Case 1"),
         ("Case 2: 21-year-old man, CVT, homocysteine 34.3, antiphospholipid antibodies.", "Results > Case Presentations > Case 2"),
         ("12 cases: median age 21; chronic use; raised homocysteine 9 of 12; other risk factors 7 of 12.",
          "Results > Literature Review, 1st and 2nd paragraphs"),
         ("Homocysteine's role controversial; homocysteine-lowering trials no clear benefit.", "Discussion, 3rd paragraph")]),
    "nitrous-oxide/sc_valladares_2025.json": card(
        "valladares_2025", "nitrous-oxide", "case-report",
        "One case of saddle pulmonary embolism and leg-vein thrombosis in a 31-year-old man with nitrous oxide use disorder, "
        "with a table of 8 published cases of pulmonary embolism.",
        "That a large lung clot occurred in a young man using nitrous oxide with raised homocysteine and low B12.",
        "How often this happens, or that nitrous oxide caused it.",
        {"n_total": 1, "recruitment": "One patient seen in hospital.", "selection_effects": "Reported because of the clot."},
        {"measurement": "Self-reported ongoing use; amounts not given.", "polysubstance": "Not reported."},
        {"controls": "None.", "unmeasured_premorbid": "A pulmonary embolism one year earlier."},
        {"instruments": "CT angiography, ultrasound, blood tests.", "operationalization": "Saddle pulmonary embolism and DVT.",
         "n_outcomes_tested": 1, "multiplicity_correction": "Not applicable."},
        {"effect_sizes": "Homocysteine 134 µmol/L; B12 142 pg/mL.", "preregistration": "none"},
        {"results_show": "One case of severe clotting during nitrous oxide use with raised homocysteine.",
         "claimed": "Title: embolism secondary to nitrous oxide use; text: likely mechanism, limited generalizability.",
         "gap_assessment": "minor"},
        {"funder": "No financial support declared.", "declared_conflicts": "None declared."},
        "Controlled studies of clotting in people who use nitrous oxide.",
        {"instrument": "none-applicable", "domains": [
            {"domain": "Confounding", "judgment": "high", "note": "Earlier clot a year before."}],
         "overall": "high", "reasoning": "A single case."},
        [("31-year-old man, earlier PE, saddle PE and DVT during ongoing use.", "Case presentation, 1st and 3rd paragraphs"),
         ("Homocysteine 134, B12 142; inherited clotting tests normal.", "Case presentation, 6th paragraph"),
         ("Evidence limited to case reports; no trials to establish cause.", "Introduction, 3rd paragraph")]),
    "methamphetamine/sc_bhatia_2021.json": card(
        "bhatia_2021", "methamphetamine", "retrospective-cohort",
        "Records of adults with heart failure at UC San Diego, 2005-2016: methamphetamine-associated heart failure with reduced "
        "or preserved ejection fraction, by stopping or continued use (urine tests), against controls.",
        "Whether heart function and admissions differed between people who stopped and kept using methamphetamine in this group.",
        "That stopping caused the improvement; how common recovery is in general.",
        {"n_total": 111, "recruitment": "Random convenience sample from a heart failure database, confirmed by chart review.",
         "selection_effects": "Only people with at least two heart scans; deaths and losses to follow-up excluded."},
        {"measurement": "Urine toxicology at baseline and every 6 months; stopping = negative test nearest 12 months.",
         "polysubstance": "Other substance use more common in the methamphetamine groups."},
        {"controls": "Contemporaneous heart failure patients without methamphetamine codes.",
         "unmeasured_premorbid": "Why people stopped; medicine adherence."},
        {"instruments": "Echocardiography; medical records.", "operationalization": "Ejection fraction change; admissions per year.",
         "n_outcomes_tested": 10, "multiplicity_correction": "Bonferroni for admission comparisons."},
        {"effect_sizes": "EF +10.6 points after stopping vs no change with continued use; HF admissions median 0 vs 2 per year.",
         "preregistration": "none"},
        {"results_show": "Better heart function and fewer heart failure admissions in those who stopped (reduced EF only).",
         "claimed": "Supports a causal relationship and suggests this form may be reversible.", "gap_assessment": "minor"},
        {"funder": "US National Institutes of Health (CTSA grant UL1TR001442), partly.", "declared_conflicts": "None declared."},
        "Prospective studies following people with methamphetamine-associated heart failure, with verified use over time.",
        {"instrument": "ROBINS-E", "domains": [
            {"domain": "Confounding", "judgment": "high", "note": "Who stopped was not random; small adjusted models."},
            {"domain": "Measurement of the exposure", "judgment": "some-concerns", "note": "Urine tests; relapse in year 2."},
            {"domain": "Missing data", "judgment": "some-concerns", "note": "Deaths and losses excluded by design."}],
         "overall": "high", "reasoning": "Retrospective records, small groups, non-random stopping."},
        [("Reduced EF: stopping +10.6 (SD 13.1) points, similar to controls; continued use no change.",
          "Results > Heart failure with reduced ejection fraction, 2nd paragraph"),
         ("HF admissions per year median 0.0 vs 2.0 (p=0.039).", "Abstract, Results"),
         ("Residual risk: admissions more common after stopping than in controls.", "Discussion, 1st paragraph"),
         ("Preserved EF: no significant improvement; 26.7% vs 7.7% vs 12.5% developed reduced EF (p=0.316).",
          "Results > Heart failure with preserved ejection fraction, 3rd paragraph"),
         ("Limitations: retrospective, urine tests, relapse, selection on serial scans.", "Discussion, 4th paragraph")]),
    "mdma/sc_jones_2022c.json": card(
        "jones_2022c", "mdma", "cross-sectional",
        "Survey-weighted logistic regression on the US National Survey on Drug Use and Health 2008-2019 (N=484,732), lifetime "
        "MDMA and psilocybin use and recent distress and suicidality, by race and ethnicity.",
        "Adjusted associations between lifetime MDMA or psilocybin use and recent distress and suicidal thinking, by group.",
        "Cause or the order of events; effects of how much or how often people used.",
        {"n_total": 484732, "recruitment": "Nationally representative yearly household survey.",
         "selection_effects": "People in institutions not covered; under-reporting of illegal drug use."},
        {"measurement": "Self-reported lifetime use, yes or no.", "polysubstance": "Lifetime use of many other drugs adjusted for."},
        {"controls": "Adults of the same group who never used MDMA or psilocybin.",
         "unmeasured_premorbid": "Personality, mental health before use."},
        {"instruments": "K6 distress scale; suicidal ideation and planning items.",
         "operationalization": "K6 13 or more of 24; past-year ideation and planning.", "n_outcomes_tested": 3,
         "multiplicity_correction": "Race grouping reduced to limit interaction tests; no formal correction."},
        {"effect_sizes": "White adults, MDMA: aOR 0.89 distress, 0.85 ideation, 0.82 planning.", "preregistration": "none"},
        {"results_show": "Lower odds of distress and suicidality with lifetime MDMA or psilocybin use in White adults; few or "
                         "no such links in other groups.",
         "claimed": "Race and ethnicity moderate the associations; 'conferred lowered odds' wording.",
         "gap_assessment": "minor"},
        {"funder": "Source Research Foundation.", "declared_conflicts": "Not stated in the text read."},
        "Prospective studies or trials with diverse samples measuring mood before and after use.",
        {"instrument": "ROBINS-E", "domains": [
            {"domain": "Confounding", "judgment": "high", "note": "Pre-drug differences not measured."},
            {"domain": "Measurement of the exposure", "judgment": "some-concerns", "note": "Lifetime self-report; under-reporting."}],
         "overall": "high", "reasoning": "Cross-sectional self-report; order of events unknown."},
        [("White adults, MDMA: aOR 0.89, 0.85, 0.82.", "Table 3, rows 'White'"),
         ("Black, Indigenous, Multiracial: no lower odds; Hispanic MDMA ideation 0.81.", "Results, Table 3"),
         ("Correlational; no causal inference; MDMA impure; no temporal order.", "Discussion > Limitations, 2nd paragraph")]),
}

# ---------------------------------------------------------------- plain lines and myth-or-fact cards
simple = {"claims": {
    "cl_n2o_blood_clots": {
        "q": "Can laughing gas cause blood clots?", "topic": "Myths and facts", "myth_section": "m-everyday",
        "pages": ["nitrous-oxide"],
        "short": "It has been linked to them. Doctors have reported clots in brain veins in 12 mostly young people who used it "
                 "regularly, and a large lung clot in another man.",
        "but": "Single cases can't show how often this happens or prove the gas caused it; more than half of the brain-vein "
               "cases had other reasons to clot.",
        "how": [
            "Most of the 12 had used the gas often for months or years; none got a clot after a single first try.",
            "9 of the 12 had high homocysteine, which builds up when the gas knocks out vitamin B12; whether it causes clots "
            "is not settled.",
            "One man had a second brain-vein clot after he went back to the gas and stopped his blood thinner.",
            "A 31-year-old man using the gas, who had had a lung clot before, had a large clot across both lung arteries and "
            "spent two days in intensive care.",
        ],
        "how_src": [["doukhi_2025"], ["doukhi_2025"], ["doukhi_2025"], ["valladares_2025"]],
        "rate": "Only reports of single cases, written up because something went wrong. They show it can happen, but not how "
                "often, and other clotting risks were often present.",
    },
    "cl_mdma_lasting_depression": {
        "q": "Does MDMA cause 'Suicide Tuesday' or lasting depression?", "topic": "Myths and facts",
        "myth_section": "m-stimulants", "pages": ["mdma", "psilocybin"],
        "short": "Not shown. In a US survey of 484,732 adults, White adults who had ever used MDMA had slightly lower odds of "
                 "recent serious distress and suicidal thoughts.",
        "but": "A survey asked once can't show cause: people who choose MDMA may differ to begin with, and in most other groups "
               "there was no clear link.",
        "how": [
            "In Black, Indigenous, Asian and Multiracial adults, MDMA went with neither clearly lower nor higher odds; in "
            "Hispanic adults, only lower odds of suicidal thoughts.",
            "In the same survey, White adults who had ever used psilocybin had lower odds of recent serious distress.",
            "In Cambridge, 30 people who use ecstasy did not score significantly higher on a depression questionnaire than "
            "30 who used other drugs but never ecstasy.",
            "In a survey of 430 people who use ecstasy regularly, 37% said it makes them depressed in the long run.",
        ],
        "how_src": [["jones_2022c"], ["jones_2022c"], ["roiser_2004"], ["verheyden_2003"]],
        "rate": "Three studies that each asked people once and relied on what they said. The big survey cannot show cause or "
                "tell which came first, and the other two are small or self-selected.",
    },
    "cl_meth_heart_failure_recovery": {
        "q": "Is the heart damage from meth permanent?", "topic": "Myths and facts", "myth_section": "m-stimulants",
        "pages": ["methamphetamine"],
        "short": "Not always. In a small US records study, 14 people with meth-linked weak hearts who stopped improved about "
                 "as much as people with other heart failure.",
        "but": "Who stopped was not random, and even those who stopped still ended up in hospital more often than people with "
               "other heart failure.",
        "how": [
            "Over a year, pumping strength rose about 11 points in those who stopped and did not change in the 14 who kept "
            "using.",
            "In the next year, those who kept using had a median of 2 heart failure hospital stays a year, against 0 for "
            "those who stopped.",
            "In 28 people whose failing heart still pumped normally, stopping brought no clear improvement.",
            "The records came from one San Diego hospital system, and some who stopped used again in the second year.",
        ],
        "how_src": [["bhatia_2021"], ["bhatia_2021"], ["bhatia_2021"], ["bhatia_2021"]],
        "rate": "One small study looking back at records. Who stopped was not random, urine tests can miss use, and people "
                "who died or dropped out were not included.",
    },
}, "tf": {
    "nitrous-oxide": [
        {"claim": "cl_n2o_blood_clots",
         "statement": "Doctors have reported blood clots in the veins of the brain in young people who used laughing gas "
                      "regularly.",
         "answer": True,
         "why": "A Paris team described 2 such cases and found 10 more in published reports. Single cases cannot show how "
                "often it happens or prove the gas caused it."},
        {"claim": "cl_n2o_blood_clots",
         "statement": "In published cases of brain-vein clots linked to laughing gas, most people had used it only once.",
         "answer": False,
         "why": "Most of the 12 reported regular use over months or years, and none followed a single first try."},
    ],
    "mdma": [
        {"claim": "cl_mdma_lasting_depression",
         "statement": "In a big US survey, White adults who had ever used MDMA had higher odds of recent suicidal thoughts "
                      "than those who never had.",
         "answer": False,
         "why": "Their odds were slightly lower, after other drug use and background were counted. A survey that asks once "
                "cannot show that MDMA caused this."},
        {"claim": "cl_mdma_lasting_depression",
         "statement": "In a Cambridge study, people who use ecstasy scored significantly higher on a depression "
                      "questionnaire than matched people who used other drugs.",
         "answer": False,
         "why": "The gap with people who used other drugs but never ecstasy was not significant (7.9 against 6.0). They did "
                "score higher than people who used few or no illegal drugs."},
    ],
    "psilocybin": [
        {"claim": "cl_mdma_lasting_depression",
         "statement": "In a big US survey, White adults who had ever used psilocybin had lower odds of serious distress in "
                      "the past month.",
         "answer": True,
         "why": "Their odds were about a fifth lower, after other drug use and background were counted. The survey asked "
                "once, so it cannot show psilocybin caused this."},
        {"claim": "cl_mdma_lasting_depression",
         "statement": "In a big US survey, adults of every racial and ethnic group who had used psilocybin or MDMA had lower "
                      "odds of distress.",
         "answer": False,
         "why": "In Black, Indigenous and Multiracial adults, neither drug went with lower odds of distress or suicidal "
                "thoughts."},
    ],
    "methamphetamine": [
        {"claim": "cl_meth_heart_failure_recovery",
         "statement": "In one US study, people whose weak heart pumping was linked to meth often improved after they stopped "
                      "using.",
         "answer": True,
         "why": "Over a year, pumping rose about 11 points in those who stopped, about as much as in people with other heart "
                "failure. Those who kept using did not improve."},
        {"claim": "cl_meth_heart_failure_recovery",
         "statement": "In a US study of meth-linked heart failure, people who stopped using needed hospital care no more "
                      "often than people with other heart failure.",
         "answer": False,
         "why": "Their emergency visits and hospital stays stayed more common, as the authors report. They read this as "
                "lasting risk."},
    ],
}}

if bad:
    for b in bad:
        print("LOCATE MISS", b)
    sys.exit(1)

out = ROOT / "data" / "claims" / "_incoming"
json.dump([cl_n2o, cl_meth], open(out / f"v65_w{N}.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
json.dump(patch, open(out / f"patch_v65_w{N}.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
for rel, c in cards.items():
    p = ROOT / "data" / "study-cards" / "_incoming" / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    json.dump(c, open(p, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
json.dump(simple, open(ROOT / "data" / "verification" / "v65" / "h36" / f"w{N}_simple.json", "w", encoding="utf-8"),
          indent=1, ensure_ascii=False)
print("written")
