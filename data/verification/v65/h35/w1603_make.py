#!/usr/bin/env python3
"""Writer 1603, batch h35: builds v65_w1603.json, w1603_simple.json and two slim cards (kerrgaffney_2025, doss_2025)."""
# NOTE: first draft only, superseded by w1603_fix.py after checker 1613; do not re-run (it would overwrite checked anchors).
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[4]
D = "2026-12-18"
W = "AI reader 1603 (v65 writer)"
LB = W + ", from the PMC full text"


def A(ref, loc, locate, ext, role="supports", src=None):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": ext, "role": role, "anchor_status": "ai-located", "located_by": LB, "located_on": D,
            "source_read": src}


def G(start, rob, inc, ind, imp, pub, cert, reason):
    z = lambda n, t: {"levels": n, "note": t}
    return {"starting_level": start, "domains": {"risk_of_bias": z(*rob), "inconsistency": z(*inc), "indirectness": z(*ind),
            "imprecision": z(*imp), "publication_bias": z(*pub),
            "large_effect": {"levels": 0}, "dose_response": {"levels": 0}, "plausible_confounding": {"levels": 0}},
            "certainty": cert, "reasoning": reason}


def C(cid, sub, sec, st, pop, exp, comp, out, rel, mag, ev, grade, plain, who, status):
    return {"id": cid, "substance": sub, "section": sec, "statement": st, "population": pop, "exposure": exp,
            "comparator": comp, "outcome": out, "relation": rel, "magnitude": mag, "evidence": ev, "grade": grade,
            "status": status, "version": "0.1.0",
            "changelog": [{"version": "0.1.0", "date": D, "change": f"New answer drafted from the PMC full text of {who} by the v65 writer (batch h35)."}],
            "plain": plain, "verification": {"status": "draft", "drafted_by": W, "drafted_on": D}}


# ---------------- Myth 1: ketamine treatment and the bladder (kerrgaffney_2025) ----------------
KS = "PMC full text PMC12572349 (open access; all sections and Table 1; figures and supplement not in the text)"
k = "kerrgaffney_2025"
ev1 = [
 A(k, "Abstract, 1st paragraph; Methods > Information sources and search strategy, 1st paragraph",
   "Twenty-seven studies were included, mostly in depressive disorders (N = 24)",
   "Systematic review (protocol preregistered on PROSPERO) of trials and observational studies giving adults ketamine to treat a psychiatric disorder that reported urinary, bladder or kidney symptoms; PubMed, Web of Science and PsycInfo searched up to 4th April 2024. Twenty-seven studies were included, 24 of them in depressive disorders.", src=KS),
 A(k, "Results > Study characteristics, 1st paragraph",
   "Fifteen studies were RCTs, five of which included a crossover component",
   "Of the 27 studies, 20 were in unipolar or bipolar treatment-resistant depression, 2 in chronic PTSD and 1 in treatment-refractory generalised and/or social anxiety. Fifteen were randomised controlled trials; the rest were retrospective cohort studies or chart reviews (7) or one-arm open-label trials (5). Mean age ranged from 32.0 to 70.6 years.", src=KS),
 A(k, "Discussion, 1st paragraph",
   "Urological symptoms were reported in 0%–24.5% of patients receiving ketamine treatment",
   "Across the 27 studies, urinary or bladder symptoms were reported in 0%–24.5% of patients receiving ketamine treatment, generally of mild to moderate severity. The most common were frequent urination (11 studies), painful urination (7 studies), and passing more urine, difficulty urinating and cystitis or urinary infection (3 studies each). Continuous measures (urine tests and symptom questionnaires) did not show significant changes from baseline to follow-up.", src=KS),
 A(k, "Discussion, 2nd paragraph",
   "rates of urological symptoms were equal to or lower than those reported",
   "In most randomised trials, rates of urinary symptoms with ketamine were equal to or lower than in the active or inactive control conditions (8 trials named). In three intranasal esketamine trials rates were slightly higher with esketamine than with placebo, and in one trial urination side effects appeared more frequent with flexible-dose racemic ketamine than with fixed-dose ketamine or midazolam. The authors write that these differences were not significant but that a possible link between a higher dose and more such side effects cannot be ruled out.", src=KS),
 A(k, "Results > Synthesis of results > Depressive disorders > Racemic ketamine, 3rd paragraph",
   "Groups did not significantly differ in urological AEs: 4 (12.5%) patients",
   "In a randomised trial of ketamine under the skin against midazolam over 4 weeks (Loo et al., 2023), urination side effects (frequency, pain, discomfort) were reported by 4 (12.5%) in the fixed-dose ketamine arm, 6 (17.1%) in the fixed-dose midazolam arm, 13 (24.5%) in the flexible-dose ketamine arm and 9 (17.0%) in the flexible-dose midazolam arm; the groups did not significantly differ.", src=KS),
 A(k, "Results > Synthesis of results > Depressive disorders > Esketamine, 1st paragraph",
   "136 (17.0%) patients reported treatment-emergent adverse events (TEAEs) related to renal or urinary disorders",
   "In a large long-term open-label esketamine nasal spray trial (n = 802; Wajs et al., 2020), 136 (17.0%) reported treatment-emergent side effects related to kidney or urinary disorders; four patients had six serious ones, none judged related to esketamine; most urinary symptoms were mild to moderate and resolved within 2 weeks; one patient stopped because of urinary incontinence; 14 (1.7%) had several bladder pain/cystitis scores above 18 (the threshold for cystitis). In a second long-term open-label trial (n = 1148; Zaki et al., 2023), 13.3% developed urinary tract infections, 2.7% painful urination, 2.4% frequent urination, 1.3% urgency, 1.3% kidney stones, 1.0% blood in the urine and 1.0% incontinence; no comparison group in either. In two shorter randomised esketamine trials: frequent urination in 6 (5.2%) on one esketamine arm and 2 (1.7%) on the other against 1 (0.9%) on placebo, all with an antidepressant (Fedgchin et al., 2019); urinary tract infection in 6 (8.3%) older patients on esketamine against 1 (1.5%) on placebo over 4 weeks (Ochs-Ross et al., 2020).", src=KS),
 A(k, "Results > Synthesis of results > Depressive disorders > Esketamine, 2nd paragraph",
   "No significant changes in urinary erythrocytes, leukocytes, free haemoglobin or protein concentration",
   "Two retrospective studies measured urine markers throughout treatment (up to 47 doses) with esketamine under the skin or into a vein, in patients with depression, bipolar disorder or schizoaffective disorder: no significant changes in red or white blood cells, free haemoglobin or protein in the urine compared to baseline.", src=KS),
 A(k, "Discussion, 3rd paragraph",
   "Median duration of follow-up of urological symptoms included in this review was 4 weeks",
   "Most studies did not assess urinary symptoms over the long term; median follow-up was 4 weeks, a time in which symptoms are unlikely to develop in people starting treatment, the authors write. Five studies looked at treatment longer than 6 months (all retrospective or one-arm open-label, in treatment-resistant depression) and reported urinary symptoms or side effects in 0%–17% of patients, most often urinary tract infections. The authors conclude there is insufficient evidence on whether long-term treatment is linked with serious urinary symptoms, particularly beyond 6 months.", role="qualifies", src=KS),
 A(k, "Discussion, 5th paragraph; Results > Study characteristics, 3rd paragraph",
   "11 did not specify any systematic assessment of urological symptoms, reporting AE data only",
   "Only 27 studies reported any urinary assessment, which the authors read as a lack of systematic assessment in ketamine studies. Of the included studies, 11 did not specify any systematic assessment, reporting side effect data only (the Results count 14 that did not specify the assessment used); only two did laboratory urine analyses. The authors write that the included studies likely do not give the full picture.", role="qualifies", src=KS),
 A(k, "Discussion > Limitations, 1st and 2nd paragraphs",
   "Only 15% of included studies were rated as low risk of bias.",
   "Only 15% of included studies were rated low risk of bias. Many were unblinded and relied on self-report; ketamine itself may mask symptoms, and symptoms may appear only after significant damage has occurred, so self-report may miss early signs. Many studies had no control group, and some included only people who had already responded to ketamine, leaving out people who may have dropped out because of side effects.", role="qualifies", src=KS),
 A(k, "Results > Risk of bias, 1st paragraph",
   "Of the non-randomised studies (n = 12), 10 (83.3%) were rated as serious risk",
   "Of 15 randomised studies, 1 was rated high risk of bias, 10 some concerns and 4 low. Of 12 non-randomised studies, 10 (83.3%) were rated serious risk of bias and 2 moderate.", role="qualifies", src=KS),
 A(k, "Discussion, 4th paragraph",
   "Patients may be taking ketamine for long periods of time without adequate safety monitoring",
   "Many patients, especially in the United States, now receive ketamine outside clinical trial protocols, including at home through telemedicine platforms; esketamine nasal spray is dispensed under an FDA monitoring programme, other ketamine products are not. The authors write that such patients may take ketamine for long periods without adequate safety monitoring and call for better guidelines, tracking of urinary symptoms and education in early signs of ketamine-induced urinary damage.", role="qualifies", src=KS),
 A(k, "Introduction, 4th and 5th paragraphs",
   "around one-quarter of ketamine users reporting lower urinary tract symptoms",
   "Second-hand, from studies the review cites: ketamine-induced urinary damage is associated with chronic recreational use, with around one-quarter of people using ketamine reporting lower urinary tract symptoms; severe cases can lead to chronic kidney failure; in most early cases stopping leads to recovery; risk rises with larger amounts per session and more frequent use, though symptoms are also reported by a small share of people who use it less often; severe urinary symptoms have also been documented in patients prescribed ketamine for pain.", role="qualifies", src=KS),
 A(k, "Supplemental Material, conflicts of interest note",
   "paid articles for Janssen, and has received assistance for attendance at conferences",
   "One author owns shares in AstraZeneca and GSK; one has paid advisory roles with Clerkenwell Health, Beckley PsyTech and Delica Therapeutics and paid articles for Janssen; one has received grants and fees from many companies including Janssen. Funding came from the German Research Foundation and the UK National Institute for Health Research.", role="qualifies", src=KS),
]
st1 = ("In people given ketamine by clinicians to treat a psychiatric disorder, mostly treatment-resistant depression, the bladder damage known from heavy use of street ketamine has not shown up in the studies so far, but those studies were short and seldom looked carefully. A systematic review (Kerr-Gaffney et al., 2025, Journal of Psychopharmacology; protocol preregistered; searches to April 2024) found 27 studies that reported urinary, bladder or kidney findings: 24 in depressive disorders, 2 in chronic PTSD and 1 in anxiety; 15 randomised trials and 12 retrospective studies or one-arm open-label trials. By the review's account (the figures below are the review's reading of these studies, second-hand), urinary symptoms were reported in 0 to 24.5 in 100 patients, generally mild or moderate, most often needing to urinate frequently; urine tests and symptom questionnaires did not change significantly from before to after treatment; and in most randomised trials such symptoms were as common or less common with ketamine as with a dummy treatment or an active comparison drug. In one trial the highest rate, 24.5 in 100 in a flexible-dose ketamine arm, stood against 17.0 in 100 with midazolam, a difference that was not significant. In three esketamine nasal spray trials rates were slightly higher than with placebo (in one, frequent urination in 6 of the patients on one esketamine arm, 5.2 in 100, against 0.9 in 100 on placebo; in another, urinary infections in 8.3 in 100 older patients on esketamine against 1.5 in 100), and the authors say a link between more ketamine and more such symptoms cannot be ruled out. Harms were reported: in an open-label trial of 802 people on esketamine for up to a year, 17.0 in 100 had kidney or urinary side effects, mostly mild to moderate and gone within 2 weeks; one person stopped because of incontinence and 14 (1.7 in 100) had repeated scores above the threshold for cystitis; in another long open-label trial of 1,148 people, 13.3 in 100 had urinary infections and 2.7 in 100 painful urination, with no comparison group in either. Limits, by the authors' account: only 15 in 100 of the studies were at low risk of bias; median follow-up of urinary symptoms was 4 weeks, too short for damage to appear, and only five studies covered more than 6 months (symptoms in 0 to 17 in 100, most often urinary infections), so whether long-term treatment is linked with serious bladder problems cannot yet be said; 11 studies did not ask about urinary symptoms systematically and only two tested urine in the laboratory; ketamine may mask pain, so self-report may miss early damage; many studies had no comparison group, and some admitted only people who had already done well on ketamine. Studies that never looked for urinary problems could not be included. The authors note that many people now take ketamine at home, outside trials, possibly for long periods without monitoring. The heavy street use behind the known bladder damage is a different exposure, described in another answer. Several authors declare payments or shares from drug companies, including Janssen. Certainty: very low. Status: replicated.")
pl1 = ("Ketamine given as a medicine for depression has not shown the bladder damage seen with heavy street use, at least in the studies so far. A review found 27 studies of ketamine treatment, mostly for depression, that reported anything about the bladder or urine. Urine problems turned up in between 0 and about 25 in 100 patients, mostly mild, and in most of the trials that had a comparison they were no more common with ketamine than with a dummy treatment or another drug. Urine tests and questionnaires showed no clear change. But these studies give a thin picture. Most followed people for only about 4 weeks, too short for damage to show, and only five looked past 6 months. Many never asked about bladder problems directly, and ketamine can dull pain, which may hide early signs. In two long studies of the nasal spray, 13 to 17 in 100 people had urine problems or infections, mostly mild and short-lived, and one person stopped because of leaking urine. Only 15 in 100 of the studies were well designed. The authors worry about people taking ketamine at home for long periods without checks.")
mag1 = ("Kerr-Gaffney et al. (2025), 27 studies (15 RCTs, 12 non-randomised), second-hand: urinary symptoms 0%–24.5% of patients, mostly mild to moderate; continuous urine and questionnaire measures no significant change from baseline. RCTs: rates mostly equal to or lower than control; Loo 2023, 12.5% and 24.5% on ketamine arms against 17.1% and 17.0% on midazolam, not significant; esketamine trials slightly higher than placebo (Fedgchin 5.2% and 1.7% against 0.9%; Ochs-Ross UTI 8.3% against 1.5%). Long-term open-label esketamine, no control: Wajs (n = 802) kidney or urinary side effects 17.0%, 14 (1.7%) repeated BPIC-SS above 18, 1 stopped for incontinence; Zaki (n = 1148) UTI 13.3%, dysuria 2.7%. Five studies over 6 months: 0%–17%. Median follow-up 4 weeks; 15% of studies low risk of bias.")
cl1 = C("cl_ket_treatment_bladder", "ketamine", 12, st1,
  "Adults given ketamine or esketamine by clinicians for a psychiatric disorder in 27 trials and observational studies: 24 in depressive disorders (20 in treatment-resistant depression), 2 in chronic PTSD, 1 in treatment-refractory anxiety; mean ages 32.0 to 70.6 years",
  "Ketamine (racemic, esketamine) as a treatment under clinical care, by vein, nose, mouth or under the skin, once to repeatedly over up to 243 weeks; median follow-up of urinary symptoms 4 weeks",
  "In the randomised trials: placebo, midazolam or another ketamine arm; in 12 studies no comparison; and before treatment (baseline) for continuous measures",
  "Urinary, bladder or kidney side effects reported, bladder symptom questionnaires and laboratory urine markers",
  "does-not-detectably-change", mag1, ev1,
  G("low",
    (1, "By the review's own ratings only 15% of the 27 studies were at low risk of bias (4 of 15 randomised trials; 10 of 12 non-randomised studies at serious risk); many unblinded, self-reported, without a comparison group, and some admitted only people who had already responded to ketamine; 11 studies did not assess urinary symptoms systematically and ketamine may mask pain."),
    (0, "Low rates across most studies; three esketamine trials and one flexible-dose arm slightly higher, not significant by the authors' account; noted in the answer."),
    (1, "The question concerns repeated, long-term treatment; median follow-up was 4 weeks and only five uncontrolled studies looked past 6 months. Almost all studies were in depression."),
    (0, "Rates are reported per study, not pooled; small trials, but the answer states no pooled estimate."),
    (0, "Studies that never looked for urinary problems could not be included; this is noted as missing data, not counted twice."),
    "very-low",
    "A review mixing randomised trials with observational and single-arm studies, whose findings on rates rest mostly on single-arm and short data, starts low; rated down for risk of bias and for indirectness (short follow-up for a harm that takes time), it is very low, the floor. The answer says only that the known bladder damage has not shown up in these short, often loosely monitored studies, not that long-term treatment is safe for the bladder."),
  pl1, "Kerr-Gaffney, Tröger, Caulfield, Rucker and Young (2025)", "replicated")

# ---------------- Myth 2: ayahuasca and memory (doss_2025) ----------------
DS = "PMC full text PMC11967096 (open access; all sections, Tables 1 and 2; figures and supplement not in the text)"
d = "doss_2025"
ev2 = [
 A(d, "Abstract, Aims and Methods",
   "observational study of 24 Santo Daime members with >500 lifetime ayahuasca uses on average",
   "Observational study of 24 members of the Santo Daime church (a religious group that drinks ayahuasca in ceremonies) with more than 500 lifetime ayahuasca uses on average; they did a false memory task at baseline and again after drinking an amount of their church's ayahuasca that they chose themselves.", src=DS),
 A(d, "Methods > Participants, 1st paragraph",
   "20 of the 24 participants had participated in a ceremony in the 3 weeks",
   "24 Santo Daime members (14 men); excluded: pregnancy, recent use of drugs that interact with MAO-A inhibitors, another psychedelic in the past 3 months, other psychoactive drugs in the past 7 days and alcohol in the past 24 h (urine and breath tests). 20 of the 24 had taken part in a ceremony in the 3 weeks before testing. Mean membership 14.2 years; ethics approval from the Academic Hospital and Maastricht University's committee.", src=DS),
 A(d, "Methods > Study design and drug, 1st paragraph",
   "Participants completed measures while sober (baseline) and 24 h later under the acute effects",
   "Within-subject, fixed-order design: everyone was tested sober first (baseline) and 24 h later under the acute effects of a self-selected amount of ayahuasca, drunk in a ceremony with other members tested in the study (six per ceremony). The church prepared one batch; the researchers were not involved in making or giving it.", src=DS),
 A(d, "Methods > False memory task, 1st to 3rd paragraphs",
   "The memory task consisted of three phases: encoding, misinformation, and retrieval.",
   "The task began about 160 min after drinking. Participants looked at three black-and-white drawn scenes for 40 s each (different scenes in each session), then read short accounts said to come from former participants that named objects that were in the scenes and objects that were not (misinformation), then answered 72 yes-or-no questions on whether they had seen each object, with a confidence rating. Practice was given before the baseline session.", src=DS),
 A(d, "Methods > Data analysis, 1st paragraph",
   "We predicted that ayahuasca would impair (true) memory for stimuli that were presented",
   "The preregistered hypotheses predicted that ayahuasca would impair true memory and increase false alarms, especially for suggested objects. False alarms were not increased for any of the three kinds of lures. Repeated-measures t-tests compared the sessions.", src=DS),
 A(d, "Results > Memory performance, 1st paragraph; Table 2, rows 'Hit rate', 'Accuracy' (all confidence responses) and 'Hit Rate', 'Accuracy' (high-confidence responses)",
   "pre-encoding ayahuasca administration (further referred to as pre-encoding ayahuasca) surprisingly enhanced memory",
   "Under ayahuasca, against the sober baseline: hit rate (objects correctly recognised) 0.66 to 0.72 (d = 0.50, p = 0.023); memory accuracy (hits minus false alarms to unrelated objects) 0.60 to 0.67 (d = 0.47, p = 0.031); high-confidence hit rate 0.44 to 0.54 (d = 0.68, p = 0.003); high-confidence accuracy 0.42 to 0.53 (d = 0.80; p < 0.001 in the text, 0.001 in Table 2). A near-significant reduction in high-confidence false alarms to unrelated objects (p = 0.081), near floor. Ayahuasca did not affect other measures, including measures of memory distortion.", src=DS),
 A(d, "Results > Memory performance, 1st paragraph; Table 2, rows 'Sug. FA Rate', 'Rel. FA Rate', 'Unrel. FA Rate', 'Suggestion' (all confidence responses)",
   "Pre-encoding ayahuasca did not impact other measures, including measures of memory distortion",
   "False alarms, baseline against ayahuasca: to suggested objects never shown 0.39 against 0.33 (p = 0.272); to related objects 0.27 against 0.27 (p = 1.000); to unrelated objects 0.06 against 0.05 (p = 0.780); effect of suggestion 0.12 against 0.07 (p = 0.344). None significant.", src=DS),
 A(d, "Results > DPSD and meta-d′ modeling, 1st and 2nd paragraphs; Table 2, rows 'Recollection', 'Familiarity'",
   "recollection estimates were enhanced by ayahuasca",
   "In a model of the confidence ratings (dual process signal detection), the recollection estimate (memory for specific detail) rose from 0.29 to 0.49 (difference 0.20, 95% CI 0.08 to 0.34); the familiarity estimate did not change (1.27 against 1.20) but was rather high in both sessions compared with past work. There was no evidence that ayahuasca changed metamemory (how well people judged their own memory), however estimated.", src=DS),
 A(d, "Introduction, 3rd and 5th paragraphs",
   "However, pre-encoding psilocybin administration impairs memory (Barrett et al., 2018)",
   "Second-hand, from studies the paper cites: psilocybin and MDMA taken before learning impaired memory on recollection-based tasks; MDMA given before learning increased some false alarms; alcohol, ketamine and THC before learning impair recollection.", role="qualifies", src=DS),
 A(d, "Discussion, 1st paragraph",
   "Also contrary to expectations, pre-encoding ayahuasca did not increase susceptibility to false memory formation",
   "The authors call the memory enhancement surprising and contrary to expectations; ayahuasca did not increase false memory through suggestion or relatedness, and there was no evidence that it increased false memories for unrelated objects; this held without correcting for multiple comparisons across the three types of false alarms.", src=DS),
 A(d, "Discussion, 4th paragraph",
   "lacked a placebo condition and control group of infrequent users",
   "Limits named by the authors: observational design without a placebo condition or a control group of people who rarely drink ayahuasca; because ayahuasca always came after the baseline session, the enhancement could be due to practice effects, some of which were likely present, though the authors argue they are unlikely to account for it entirely (practice version first, different scenes, false memory and metamemory did not improve). Some evidence suggests episodic memory may be more susceptible to practice effects than executive functioning. Given inflated optimism in psychedelic research, controlled trials are needed to validate this possible enhancement.", role="qualifies", src=DS),
 A(d, "Discussion, 5th paragraph",
   "but note that the findings here cannot generalize to inexperienced populations",
   "Ayahuasca was active during learning, storing and remembering, with little delay between learning and the test. The findings cannot generalise to inexperienced people, and the sample was relatively homogeneous; whether inexperienced people are also not more prone to memory distortion under ayahuasca still needs study.", role="qualifies", src=DS),
 A(d, "Discussion, 2nd paragraph",
   "there may be diminishing returns or even memory impairments with higher doses",
   "Exploratory correlations (to be read with caution) showed plasma harmine negatively correlated with improvements in high-confidence hit rates, so there may be diminishing returns or even memory impairments with more β-carbolines, the authors write. Why recollection was enhanced remains unclear.", role="qualifies", src=DS),
 A(d, "Supplemental Material, conflicts of interest and funding notes",
   "M.K.D. is an advisor to VCENNA",
   "The first author is an advisor to VCENNA, which had no role in the study; the other authors declare no conflicts. Funded by the Dutch Research Council (NWO), which had no further role.", role="qualifies", src=DS),
]
st2 = ("In 24 members of the Santo Daime church, a religion that drinks ayahuasca in ceremonies, who had taken it more than 500 times on average, memory for pictures was better, not worse, under ayahuasca than when sober the day before, and they were not more easily misled into false memories (Doss et al., 2025, Journal of Psychopharmacology; Maastricht University; preregistered hypotheses; funded by the Dutch Research Council; the first author advises a company that had no role). Everyone did a memory task sober and, 24 hours later, about 160 minutes after drinking an amount of their church's ayahuasca they chose themselves in a ceremony: they looked at drawn scenes, read accounts that slipped in objects that were not there, and then said which objects they had seen. Against the authors' own prediction that ayahuasca would impair memory, people recognised more of the objects they had seen (72 in 100 against 66 in 100) and were more accurate (67 against 60, after allowing for wrong 'yes' answers), most clearly in answers given with high confidence (accuracy 53 against 42); a model of their confidence ratings showed more memory for specific detail. Wrong 'yes' answers to objects that were only suggested (33 against 39 in 100), related to the scene (27 against 27) or unrelated (5 against 6) were not significantly different, and people's sense of how good their memory was did not change. The authors call the result surprising, as earlier studies they cite found psilocybin and MDMA taken before learning impaired this kind of memory. Limits, by the authors' account: an observational study with no placebo and no comparison group of people who rarely drink ayahuasca; ayahuasca always came second, so practice may explain part of the gain (the authors argue it cannot explain all of it); a small, homogeneous group of very experienced members, so the finding cannot be carried over to people new to ayahuasca; memory was tested over minutes, with ayahuasca acting during both learning and recall, so it says nothing about lasting memory or long-term effects; and in exploratory correlations, higher blood levels of harmine (one of the brew's other ingredients) went with smaller gains, so more may not help and might even impair. The authors call for controlled trials, warning of inflated optimism in psychedelic research. Certainty: very low. Status: single-study.")
pl2 = ("Many people think psychedelics scramble memory. In one small study by Dutch researchers, the opposite happened. Twenty-four members of the Santo Daime church, who drink ayahuasca in ceremonies and had done so more than 500 times on average, did a memory test sober and again the next day during a ceremony. They looked at drawings, read stories that slipped in objects that were not there, and then said which objects they had seen. On ayahuasca they recognised more of the real objects (72 in 100 against 66 in 100) and were more accurate, and they were not more easily fooled by the made-up objects. The researchers had expected the reverse, because earlier studies found that psilocybin and MDMA can make it harder to store memories. But there was no dummy drink and no comparison group, and the ayahuasca test always came second, so practice may explain part of the gain. The people tested were very experienced, so this says nothing about people new to it; memory was tested only over minutes, not over days or years.")
mag2 = ("Doss et al. (2025), 24 experienced Santo Daime members, sober baseline against ayahuasca 24 h later (fixed order): hit rate 0.66 against 0.72 (d = 0.50, p = 0.023); accuracy 0.60 against 0.67 (d = 0.47, p = 0.031); high-confidence hit rate 0.44 against 0.54 (d = 0.68, p = 0.003); high-confidence accuracy 0.42 against 0.53 (d = 0.80, p ≤ 0.001); DPSD recollection 0.29 against 0.49 (95% CI of difference 0.08 to 0.34). False alarms: suggested 0.39 against 0.33 (p = 0.272), related 0.27 against 0.27, unrelated 0.06 against 0.05 (p = 0.780); familiarity and metamemory unchanged.")
cl2 = C("cl_aya_memory", "dmt-ayahuasca", 5, st2,
  "24 members of the Santo Daime church (14 men) with more than 500 lifetime ayahuasca uses on average, without recent use of other psychedelics, other psychoactive drugs or alcohol; studied by Maastricht University researchers",
  "A self-selected amount of the church's ayahuasca, drunk in a ceremony; memory task started about 160 minutes later, with ayahuasca acting during learning, misinformation and recall",
  "The same people tested sober 24 hours earlier (fixed order; no placebo, no group of people who rarely drink ayahuasca)",
  "Recognition of objects from drawn scenes (hits, accuracy, high-confidence responses), false alarms to suggested, related and unrelated objects, model estimates of recollection and familiarity, and metamemory",
  "is-associated-with", mag2, ev2,
  G("low",
    (1, "No placebo and no comparison group; fixed order, so practice effects cannot be ruled out (the authors argue they cannot explain it all); open, ceremonial setting with self-chosen amounts; secondary measures not corrected for multiple comparisons."),
    (0, "One study."),
    (0, "Rated as worded: memory over minutes in very experienced members of one church; the answer says it does not carry over to people new to ayahuasca, other psychedelics or lasting memory."),
    (1, "24 people; moderate to large effects with wide intervals."),
    (0, "Not assessable from one study."),
    "very-low",
    "A within-person observational comparison starts low; rated down for the missing placebo and fixed order and for the small sample, it is very low, the floor. The answer says only that in this group memory was better, not worse, and false memories were not more common, under ayahuasca."),
  pl2, "Doss, Kloft, Mason, Mallaroni, Reckweg, van Oorsouw, Tse, Otgaar and Ramaekers (2025)", "single-study")

json.dump([cl1, cl2], open(R / "data/claims/_incoming/v65_w1603.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------------- Lines and myth-or-fact cards ----------------
simple = {"claims": {
 "cl_ket_treatment_bladder": {
  "q": "Does ketamine treatment for depression wreck your bladder like street ketamine?",
  "topic": "Myths and facts", "myth_section": "m-everyday", "pages": ["ketamine"],
  "short": "Not so far: in 27 studies of ketamine as a treatment, urine problems were mostly mild and, in most trials, no more common than with a dummy or another drug.",
  "but": "Most studies lasted only about 4 weeks and many never asked about the bladder directly, so long-term treatment is barely studied.",
  "how": [
   "Across the studies, between 0 and about 25 in 100 patients reported urine problems, mostly mild or moderate; urine tests showed no clear change.",
   "In three nasal spray trials, urine problems were slightly more common than with a dummy spray.",
   "In two long nasal spray studies, 13 to 17 in 100 people had urine problems or infections, mostly mild; one person stopped because of leaking urine.",
   "Ketamine can dull pain, which may hide early bladder damage, and only 15 in 100 of the studies were well designed."
  ],
  "how_src": [["kerrgaffney_2025"], ["kerrgaffney_2025"], ["kerrgaffney_2025"], ["kerrgaffney_2025"]],
  "rate": "One careful review of 27 studies, but most were short, often without a comparison group, and many did not check the bladder properly. It cannot show that years of treatment are safe for the bladder."
 },
 "cl_aya_memory": {
  "q": "Do psychedelics like ayahuasca scramble your memory?",
  "topic": "Myths and facts", "myth_section": "m-psychedelics", "pages": ["dmt-ayahuasca"],
  "short": "Not in one small study: 24 church members with hundreds of ayahuasca ceremonies recognised things they had seen better on ayahuasca than sober, without more false memories.",
  "but": "There was no dummy drink, and the ayahuasca test always came second, so practice may explain part of it; people new to ayahuasca were not tested.",
  "how": [
   "On ayahuasca they recognised 72 in 100 of the objects they had seen, against 66 in 100 when sober the day before.",
   "Objects slipped into made-up stories were not wrongly 'remembered' more often on ayahuasca.",
   "The researchers had predicted the reverse, as earlier studies found psilocybin and MDMA can make it harder to store memories.",
   "Memory was tested only over minutes, in very experienced drinkers, so it says nothing about lasting memory or people new to it."
  ],
  "how_src": [["doss_2025"], ["doss_2025"], ["doss_2025"], ["doss_2025"]],
  "rate": "One small study without a dummy drink or a comparison group, in 24 very experienced people tested in a fixed order. It shows what happened in them, not in everyone."
 }},
 "tf": {
  "ketamine": [
   {"claim": "cl_ket_treatment_bladder", "statement": "In most trials of ketamine as a depression treatment, urine problems were no more common than with a dummy treatment or comparison drug.",
    "answer": True, "why": "A review of 27 studies found such problems were mostly mild. But most studies lasted only weeks."},
   {"claim": "cl_ket_treatment_bladder", "statement": "Research has shown that years of ketamine treatment for depression cannot harm the bladder.",
    "answer": False, "why": "Only five studies looked past six months, and the review's authors say the evidence is not enough to tell. Many studies never asked about the bladder directly."}
  ],
  "dmt-ayahuasca": [
   {"claim": "cl_aya_memory", "statement": "In one small study, longtime ayahuasca drinkers recognised things they had seen better on ayahuasca than when sober.",
    "answer": True, "why": "24 church members got more right on ayahuasca than in their sober test the day before. There was no dummy drink, and practice may explain part of it."},
   {"claim": "cl_aya_memory", "statement": "In one small study, ayahuasca made longtime drinkers 'remember' many more things they never saw.",
    "answer": False, "why": "In 24 very experienced drinkers, wrong 'memories' of things never shown were no more common on ayahuasca than sober. People new to ayahuasca were not tested."}
  ]
 }}
json.dump(simple, open(R / "data/verification/v65/h35/w1603_simple.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------------- Slim cards ----------------
def card(ref, sub, design, ddet, can, cannot, n, recr, sel, meas, poly, ctrl, prem, instr, oper, nout, mult, eff, cov, prereg,
         shows, claimed, gap, rep, tl, funder, coi, settle, rob, kf, src, issues):
    return {"id": "sc_" + ref, "substance": sub, "reference": ref, "design": design, "design_detail": ddet,
            "can_establish": can, "cannot_establish": cannot,
            "sample": {"n_total": n, "recruitment": recr, "selection_effects": sel},
            "exposure": {"measurement": meas, "polysubstance": poly},
            "comparison": {"controls": ctrl, "unmeasured_premorbid": prem},
            "outcomes": {"instruments": instr, "operationalization": oper, "n_outcomes_tested": nout, "multiplicity_correction": mult},
            "analysis": {"effect_sizes": eff, "covariates": cov, "preregistration": prereg},
            "interpretation_gap": {"results_show": shows, "claimed": claimed, "gap_assessment": gap},
            "replication": {"status": rep, "timeline": tl},
            "funding": {"funder": funder, "declared_conflicts": coi},
            "what_would_settle_it": settle, "risk_of_bias": rob, "reporting_issues": issues, "key_findings": kf,
            "verification": {"status": "first-pass", "first_pass_by": W, "first_pass_on": D, "source_read": src}}

P = "PMC HTML"
c1 = card(k, "ketamine", "systematic-review",
  "Systematic review (PRISMA, PROSPERO CRD42024529999) of 27 RCTs, open-label and observational studies of ketamine for psychiatric disorders reporting urinary outcomes; narrative synthesis, no meta-analysis.",
  "What the published treatment studies report about urinary side effects, and how they looked for them.",
  "Long-term bladder risk of treatment; rates in unmonitored or at-home use; effects of street ketamine.",
  27, "PubMed, Web of Science and PsycInfo to 4 April 2024, plus reference lists (Information sources).",
  "Only studies that reported any urinary assessment; median follow-up 4 weeks; some studies enrolled prior responders only.",
  "Ketamine given under clinical or trial care; routes and schedules as in each study.", "Not applicable.",
  "Placebo or midazolam in randomised trials; none in 12 studies.", "Not applicable.",
  "Side-effect reports, PRISE, SAFTEE, BPIC-SS, KSET, urine laboratory markers.", "Share of patients with urinary symptoms; change in continuous measures.",
  1, "Not applicable (narrative).",
  "Urinary symptoms 0%–24.5%; rates mostly equal to or lower than control in RCTs; long-term studies 0%–17%.",
  "None (narrative synthesis).", "registered",
  "Low, mostly mild urinary symptom rates in short, often loosely monitored studies.",
  "Treatment does not appear linked to elevated risk, based on limited data; long-term studies needed.", "minor",
  "n/a", [{"year": 2018, "event": "Short et al. review: only five studies reported urinary side effects."}],
  "German Research Foundation (DFG); UK NIHR.", "Authors declare shares in AstraZeneca and GSK and fees from companies including Janssen.",
  "Long-term controlled studies with systematic bladder questionnaires and urine markers before and during treatment.",
  {"instrument": "AMSTAR 2", "domains": [
     {"domain": "Protocol registered", "judgment": "yes", "note": "PROSPERO; one stated change."},
     {"domain": "Risk of bias of included studies assessed", "judgment": "yes", "note": "RoB 2 and ROBINS-I, two raters."},
     {"domain": "List of excluded studies", "judgment": "no", "note": "Not in the PMC text (flow diagram only)."},
     {"domain": "Meta-analysis", "judgment": "no-meta-analysis", "note": "Narrative synthesis."}],
   "overall": "low-confidence", "reasoning": "Sound searching and appraisal, but the included studies are mostly short and at serious risk of bias, and many did not assess urinary symptoms systematically."},
  [{"finding": "Urinary symptoms in 0%–24.5% of patients, mostly mild to moderate; continuous measures no significant change.", "page": P, "locator": "Discussion, 1st paragraph"},
   {"finding": "In most RCTs rates equal to or lower than control; three esketamine trials slightly higher; not significant.", "page": P, "locator": "Discussion, 2nd paragraph"},
   {"finding": "Median follow-up 4 weeks; five studies past 6 months, 0%–17%; insufficient evidence for long-term treatment.", "page": P, "locator": "Discussion, 3rd paragraph"},
   {"finding": "Long open-label esketamine trials: 17.0% kidney or urinary side effects (n = 802); UTIs 13.3% (n = 1148).", "page": P, "locator": "Results > Synthesis of results > Depressive disorders > Esketamine, 1st paragraph"},
   {"finding": "Only 15% of studies low risk of bias; self-report may miss early damage.", "page": P, "locator": "Discussion > Limitations, 1st paragraph"}],
  KS,
  [{"issue": "The Results count 14 studies that did not specify the urinary assessment used; the Discussion says 11 did not specify any systematic assessment.", "page": P},
   {"issue": "Some percentages are rounded oddly (3 of 18 printed 16.6%; 2 of 15 printed 13.4%).", "page": P}])

c2 = card(d, "dmt-ayahuasca", "human-laboratory",
  "Observational within-subject study, fixed order: sober baseline, then 24 h later a self-chosen amount of church ayahuasca in a ceremony; false memory task with misinformation; preregistered hypotheses.",
  "How memory and false memory changed under ayahuasca against sober in these experienced members.",
  "Effects in people new to ayahuasca, of other psychedelics, on lasting memory; separation of drug from practice effects.",
  24, "Members of the Santo Daime church (Participants).",
  "Very experienced, homogeneous group; self-selected amounts in a ceremony.",
  "Self-selected volume; alkaloids measured in one sample of the batch.", "Other psychoactive drugs and alcohol excluded by urine and breath tests.",
  "Same people sober 24 h earlier; no placebo, no group of people who rarely drink it.", "Practice effects from fixed order.",
  "Cued recognition with confidence ratings; DPSD and meta-d′ models.", "Hit rates, false alarm rates, accuracy, recollection, familiarity, metamemory.",
  20, "None across false alarm types; exploratory correlations flagged.",
  "Hit rate 0.66 to 0.72 (d = 0.50); high-confidence accuracy 0.42 to 0.53 (d = 0.80); false alarms unchanged.",
  "None (within-person t-tests).", "registered",
  "Better recognition and no more false memories under ayahuasca than sober, in a fixed-order design.",
  "Ayahuasca enhanced recollection without increasing false memory in experienced drinkers; controlled trials needed.", "minor",
  "not-attempted", [{"year": 2025, "event": "First study of ayahuasca on this task; contrasts with cited psilocybin and MDMA studies."}],
  "Dutch Research Council (NWO).", "First author advises VCENNA (no role); others none.",
  "A placebo-controlled, counterbalanced trial in experienced and inexperienced people, with delayed memory tests.",
  {"instrument": "editors-qualitative", "domains": [
     {"domain": "Comparison", "judgment": "high", "note": "No placebo; fixed order allows practice effects."},
     {"domain": "Selection", "judgment": "some-concerns", "note": "Very experienced church members only."}],
   "overall": "high", "reasoning": "A fixed-order, unblinded within-person comparison cannot separate the drink from practice and setting."},
  [{"finding": "Hit rate, accuracy and high-confidence measures higher under ayahuasca than sober.", "page": P, "locator": "Results > Memory performance, 1st paragraph; Table 2"},
   {"finding": "False alarms to suggested, related and unrelated objects not significantly different.", "page": P, "locator": "Table 2"},
   {"finding": "No placebo or control group; practice effects possible; not for people new to ayahuasca.", "page": P, "locator": "Discussion, 4th and 5th paragraphs"}],
  DS,
  [{"issue": "Participants paragraph gives mean age 55.2 (SD 10.2) and 563 ceremonies; Table 1 gives 37.91 (SD 10.31) and 566.73; no age is used here.", "page": P},
   {"issue": "High-confidence accuracy p < 0.001 in the text, 0.001 in Table 2; Table 2's note defines Rel. FA Rate as p(yes|sug. lure).", "page": P}])

for c, sub in ((c1, "ketamine"), (c2, "dmt-ayahuasca")):
    p = R / "data/study-cards/_incoming" / sub / (c["id"] + ".json")
    p.parent.mkdir(parents=True, exist_ok=True)
    json.dump(c, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("written")
