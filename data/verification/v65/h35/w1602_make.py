#!/usr/bin/env python3
"""Writer 1602, batch h35: builds the claims, slim cards and plain lines for myths 1 (bot_2026, zhang_2021),
4 (friedman_2026) and 10 (weaver_2023). Run: python3 -I data/verification/v65/h35/w1602_make.py"""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
TXT = pathlib.Path("/home/claude/v65-scratch/h35/text")
D = "2026-12-18"
W = "AI reader 1602 (v65 writer)"
SRC = {
    "bot_2026": "PMC HTML full text, PMC13327237 (all sections and Tables 1 and 2; figures and supporting information not in the text)",
    "zhang_2021": "PMC HTML full text, PMC8226545 (all sections; Tables 1 to 4 and the figure are not in the text)",
    "friedman_2026": "PMC HTML full text, PMC13486926 (journal version; all sections; Figures 1 to 3 are not in the text)",
    "weaver_2023": "PMC HTML full text, PMC10684356 (all sections, the Box and notes; the figure timeline is not in the text)",
}
bad = []


def A(ref, locator, locate, extracted, role="supports"):
    t = (TXT / ref / "pmc.txt").read_text(encoding="utf-8")
    if locate not in t:
        bad.append((ref, locate))
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": W + ", from the PMC HTML full text",
            "located_on": D, "source_read": SRC[ref]}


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


# ---------------------------------------------------------------- myth 1: benzodiazepines and zolpidem waking people
ev1 = [
    A("bot_2026", "Results > Characteristics of Included Studies, 1st paragraph; Table 1",
      "contained 19 case series reporting on a range between three and 10 cases",
      "53 studies published from 1983 to 2023: 19 case series of three to 10 cases, 9 retrospective chart reviews or cohort studies, 24 prospective open-label trials or prospective cohorts, and one randomized trial. The median study had 3.5 cases (range three to 232), so most were small case series; most were rated level 4 of the Oxford (OCEBM) levels of evidence and a few 2b, the highest."),
    A("bot_2026", "Introduction, 1st and 2nd paragraphs",
      "can lead to severe and potentially fatal complications such as dehydration, malnutrition",
      "Catatonia is a complex and sometimes life-threatening syndrome tied to psychiatric and bodily disorders, with symptoms of movement, speech, behaviour, emotion and autonomic (body-regulating) functions, rated on the Bush Francis Catatonia Rating Scale (BFCRS). If not adequately treated it can lead to severe and potentially fatal complications such as dehydration, malnutrition, kidney damage from muscle breakdown (rhabdomyolysis), and lung and heart problems. Current guidelines treat benzodiazepines, alongside electroconvulsive therapy (ECT), as a first-line treatment."),
    A("bot_2026", "Methods > Search Strategy, 3rd paragraph; Results > Characteristics of Included Studies, 2nd paragraph",
      "in nine (17%) studies diazepam was used, in four (8%) studies clonazepam",
      "Most studies used lorazepam. In 16 studies (30%) another drug was used, alongside or instead of lorazepam: diazepam in nine (17%), clonazepam in four (8%), zolpidem in two (4%) and oxazepam in one (2%). Zolpidem and zopiclone are not formally benzodiazepines but were included because they bind the same GABA-A receptor and have comparable calming (central nervous system depressant) effects. Treatment ran from a single dose to several weeks; most studies did not exceed 1 week."),
    A("bot_2026", "Results > Overall Effect, 1st paragraph; Methods > Search Strategy, 5th paragraph; Abstract",
      "We found an overall average response of 77% and average remission of 53%",
      "Averaged across all included studies without weighting by study size: response 77%, remission 53% (the abstract gives 55% remission; the Results figure is used here). Where a study gave no definition, remission meant total resolution of symptoms or no longer meeting criteria for catatonia (BFCRS below 3), and response meant any partial response or reduction of symptoms."),
    A("bot_2026", "Results > Meta-Analysis, 1st and 2nd paragraphs; Table 2; Abstract",
      "The mean difference in BFCRS scores before and after intervention was −11.50 points",
      "The targeted meta-analysis used 20 (sub)studies or single cases that reported BFCRS scores before and after treatment (1 to 37 people each); pooled over studies of three or more cases with a known SD, the BFCRS score fell by 11.50 points (95% CI −14.11 to −8.89), a Cohen's d of about 3, which the authors call a very large effect; a fall means fewer catatonic symptoms. The abstract gives −11.88 points and d = −3.15."),
    A("bot_2026", "Results > Meta-Analysis, 3rd paragraph",
      "The asymmetry indicates a possible publication bias and also shows the high heterogeneity.",
      "Results varied widely between studies (I² = 86.85%, p < 0.001), and an asymmetric funnel plot points to possible publication bias (fewer published studies with small or no improvement).",
      "qualifies"),
    A("bot_2026", "Discussion > Optimal Dosing Regimen and Optimal Route of Administration Remain Unclear, 3rd paragraph; Table 1, row 'Ungvari et al. (1999)'",
      "There was no significant effect of the benzodiazepine treatment on catatonia symptoms",
      "The only randomized controlled trial (Ungvari et al., 1999; 18 people in Table 1), a double-blind crossover study of long-lasting catatonia comparing 6 weeks of lorazepam with 6 weeks of placebo, found no significant effect on catatonia symptoms; the authors suggest the amount given may have been too low or that long-lasting catatonia may respond less.",
      "contradicts"),
    A("bot_2026", "Discussion > Lorazepam Is Effective in Treating Catatonia, 1st paragraph; Discussion > Strengths and Limitations, 1st, 3rd and 4th paragraphs",
      "due to lack of RCT's we could not determine whether the large effect size",
      "All studies lack control groups, so the findings describe change within the treated group only, and a placebo effect cannot be ruled out. The pooled response and remission rates are unweighted and must be read with caution; definitions of response varied. Only English and Dutch studies were included. People with the most severe catatonia may have been left out through early referral to ECT or, rarely, death, which may overestimate benefit; studies reporting on patients who died of catatonia were included.",
      "qualifies"),
    A("bot_2026", "Discussion > Future Research, 2nd paragraph; Results > Duration of Treatment, 1st paragraph",
      "do not, or do not sufficiently, respond to the first‐line treatment with benzodiazepines",
      "In the included studies 23%–45% of people with catatonia did not respond, or did not respond sufficiently, to benzodiazepines; non-responders often received ECT, described as successful in most studies.",
      "qualifies"),
    A("zhang_2021", "2. Materials and Methods, 1st paragraph; 1. Introduction, 1st paragraph",
      "A negative response indicated a patient became drowsier or fell asleep following the administration",
      "Records of 146 people admitted to one specialised rehabilitation programme for disorders of consciousness (coma, unresponsive wakefulness or vegetative state, minimally conscious state) after severe brain injury, from 1 January 2014 to 31 October 2018. A trial of zolpidem or lorazepam was positive when the person became more aroused and/or showed significant functional improvements across two consecutive therapy sessions, so that the team gave the medicine daily; equivocal meant no arousal or functional gain but no drowsiness; negative meant the person became drowsier or fell asleep. Almost all trials were open-label (a blinded series in 3 patients)."),
    A("zhang_2021", "3. Results > 3.1, 1st paragraph",
      "The overall positive rate was 11.6% (11/95), among which the positive rate",
      "146 people: 11 haemorrhagic stroke, 87 traumatic brain injury, 48 anoxic brain injury (oxygen starvation). All stroke patients given a trial were non-responders (0/3 zolpidem, 0/4 lorazepam) and were excluded from further analysis. Of the other 135, 95 received at least one trial (68 one medicine, 27 both) and 40 neither. Positive: 11.6% (11/95) overall; zolpidem 6.3% (5/79), lorazepam 14.0% (6/43), p > 0.05. No adverse effects or events were reported."),
    A("zhang_2021", "3. Results > 3.1, 2nd paragraph; Abstract",
      "among ABI patients, the positive rate of the lorazepam trial was significantly higher",
      "After traumatic brain injury: zolpidem 10.2% (5/49) against lorazepam 6.9% (2/29), not significantly different (p > 0.05). After anoxic brain injury: lorazepam 28.6% (4/14) against zolpidem 0% (0/30), p = 0.007. Responders were in general younger than non-responders; none of the 27 who had both medicines responded to both."),
    A("zhang_2021", "3. Results > 3.2, 1st paragraph",
      "these medications were discontinued eventually, most commonly because the patients had improved",
      "In at least 81.8% of the responders (9/11) the medicine was eventually stopped, most commonly because they had improved to a level that no longer needed it; 4 of the 11 had already emerged from a disorder of consciousness by the time they responded. Responders tended to emerge more often than non-responders (9/11, 81.8% against 39/84, 46.4%, p = 0.051).",
      "qualifies"),
    A("zhang_2021", "4. Discussion, 4th paragraph",
      "Among the responders, many of them were suspected of having catatonic features.",
      "Many lorazepam responders after anoxic injury were suspected of having catatonic features; catatonia can look like a disorder of consciousness (mutism, immobility, posturing), and it is unclear how the two interplay.",
      "qualifies"),
    A("zhang_2021", "4. Discussion > 4.2. Limitations, 1st paragraph",
      "The results may potentially be confounded by practice preferences in the single facility",
      "The authors' limits: a retrospective chart review in an uncontrolled setting at a single facility; mostly open-label trials judged from the care team's narrative descriptions, with no consistent objective measure of the size of response; the medicine chosen by physicians' impression of the patient; other illnesses and medication changes; and natural recovery and therapy gains; these may over- or underestimate the effects. The wanted response is rare.",
      "qualifies"),
    A("zhang_2021", "1. Introduction, 1st paragraph",
      "paradoxical disinhibition/excitation to benzodiazepines is well documented in various healthy subjects",
      "Cited background (second-hand): earlier prospective studies found 6.7% (1/15), 4.8% (4/83) and 3.3% (2/60) of people with disorders of consciousness improving in diagnostic category after zolpidem; and paradoxical disinhibition or excitation after benzodiazepines (talkativeness, restlessness, aggressive behaviour) is well documented in healthy people and in people with substance use and psychiatric disorders."),
]

st1 = ("Medicines of the benzodiazepine family, and the related sleeping pill zolpidem, do not only sedate: in two kinds of hospital patients some people came out of catatonia or became more alert on them, but the evidence is mostly uncontrolled. "
       "Catatonia: a systematic review and meta-analysis (Bot et al., 2026; Acta Psychiatrica Scandinavica; funded by the Dutch Brain Foundation) of 53 studies published from 1983 to 2023 (19 case series of three to 10 people, 9 retrospective chart reviews or cohort studies, 24 prospective open-label trials or cohorts and one randomized trial; median 3.5 cases per study) of people with catatonia, a sometimes life-threatening syndrome of disturbed movement, speech, behaviour, emotion and bodily functions that, untreated, can lead to fatal complications such as dehydration, malnutrition and kidney damage, treated mostly with lorazepam (another drug in 16 studies: diazepam in 9, clonazepam in 4, zolpidem in 2, oxazepam in 1), found that on average 77% of people responded and 53% were free of catatonia (55% in the abstract), averaged across studies without weighting by size; most treatment lasted no more than a week. "
       "In the 20 (sub)studies and single cases with rating-scale scores before and after, the Bush Francis Catatonia Rating Scale fell by 11.50 points (95% CI −14.11 to −8.89; Cohen's d about 3, a very large change within the treated groups; −11.88 and d = −3.15 in the abstract), and no clear link was found between how much was given and how much people improved. "
       "Limits, as the authors give them: no study had a control group, so a placebo effect cannot be ruled out; results varied widely between studies (I² = 86.85%) and an asymmetric funnel plot suggests possible publication bias; response definitions varied and the averages are unweighted; only English and Dutch studies were read; people with the most severe catatonia may have gone early to electroconvulsive therapy (ECT) or, rarely, died, which may overestimate the benefit. The only randomized trial (Ungvari et al., 1999; 18 people with long-lasting catatonia; lorazepam against placebo, 6 weeks each, double-blind crossover) found no significant effect. Between 23% and 45% of people did not respond, or not enough, and non-responders often received ECT. "
       "Brain injury: in the records of 146 people admitted from 2014 to 2018 to one US rehabilitation programme for disorders of consciousness (coma, vegetative or minimally conscious state) after traumatic brain injury (87), brain injury from lack of oxygen (anoxic, 48) or a bleeding stroke (11) (Zhang et al., 2021; Brain Sciences), a trial of zolpidem or lorazepam counted as positive when the person became more aroused and/or clearly more able across two therapy sessions, enough for the team to give it daily; negative meant they became drowsier or fell asleep. No stroke patient given a trial responded (0 of 3 zolpidem, 0 of 4 lorazepam). Of the other 135, 95 had at least one trial and 11 (11.6%) responded: 5 of 79 (6.3%) given zolpidem and 6 of 43 (14.0%) given lorazepam (difference not significant). After traumatic injury 5 of 49 (10.2%) responded to zolpidem and 2 of 29 (6.9%) to lorazepam (not significant); after anoxic injury 4 of 14 (28.6%) responded to lorazepam and none of 30 to zolpidem (p = 0.007). No adverse effects or events were reported. In at least 9 of the 11 responders the medicine was later stopped, most often because they no longer needed it; 4 of the 11 had already emerged from the disorder of consciousness when they responded. Many lorazepam responders were suspected of having catatonic features. Limits, as the authors give them: one facility's records; mostly open-label trials judged from the team's descriptions without a consistent objective measure; the medicine chosen by the physicians' impression; natural recovery and therapy may play a part; these may over- or underestimate the effects, and the response is rare. "
       "The brain-injury paper also cites, second-hand, that unexpected excitement or loss of inhibition after benzodiazepines (talkativeness, restlessness, aggression) is well documented. Both are hospital treatments under specialist care; neither paper studied these medicines outside hospital. Certainty: very low. Status: replicated.")

plain1 = ("Do calming pills like Valium (diazepam) and Ambien (zolpidem) only ever knock people out? Not always. In catatonia, a sometimes life-threatening condition in which a person may stop moving or speaking, a 2026 review of 53 mostly small studies found that on average about 3 in 4 people improved on medicines of this family, mostly lorazepam, and about half were free of catatonia; treatment mostly lasted a week or less. "
          "In one US rehabilitation unit for people left in a low state of consciousness by brain injury, 11 of 95 people given a trial of zolpidem or lorazepam became clearly more alert or able, enough for the team to keep giving it; most did not respond, and some just became drowsy or fell asleep. "
          "These were hospital treatments watched by specialists. Almost none of the studies had a comparison group, so how much came from the medicine, and how much from natural recovery or expectations, cannot be told; the one controlled trial in catatonia, in people who had had it a long time, found no clear effect.")

g1 = G("low",
       (1, "Almost all the evidence is uncontrolled before-and-after change (case series, open-label studies, one unit's records); responses were judged mostly unblinded, and possible publication bias is noted."),
       (1, "Results varied widely between catatonia studies (I² 86.85%), and the only randomized trial found no significant effect in long-lasting catatonia."),
       (0, "Both papers study the question's 'waking' effect directly, in hospital patients with catatonia or disorders of consciousness; the answer says so and makes no claim about other settings."),
       (0, "The direction is clear in the catatonia review; the brain-injury counts are small (11 responders) and given as counts."),
       (0, "Suspected publication bias in the catatonia review is counted under risk of bias."),
       "very-low",
       "Observational before-and-after evidence starts low; down one for risk of bias (no control groups, unblinded judgements) and one for inconsistency (wide variation, the only randomized trial negative), which leaves very low, the lowest level. Two independent sources (a review of 53 studies and one centre's records) point the same way: replicated.")

c1 = C("cl_benzo_catatonia_awakening", "benzodiazepines", 12, st1, plain1,
       "People with catatonia from psychiatric or bodily illness treated in 53 mostly small, uncontrolled studies published 1983-2023 (Bot et al., 2026); and 146 people with disorders of consciousness after traumatic or anoxic brain injury or bleeding stroke in one US inpatient rehabilitation programme, 2014-2018, 95 of whom (strokes excluded) had a medicine trial (Zhang et al., 2021)",
       "Benzodiazepines, mostly lorazepam (also diazepam, clonazepam, oxazepam), and zolpidem, given in hospital",
       "None in all but one catatonia study (before against after treatment); the one randomized crossover trial against placebo; in the brain-injury records, people without a positive response",
       "Catatonia response and remission and rating-scale change (BFCRS); in disorders of consciousness, a clear rise in arousal or function judged by the care team",
       "is-associated-with",
       "Catatonia (Bot 2026): unweighted average response 77%, remission 53% (55% in the abstract); pooled BFCRS change −11.50 points (95% CI −14.11 to −8.89), Cohen's d about 3 (abstract −11.88, d −3.15); I² 86.85%; 23%-45% not or not sufficiently responding; the one randomized trial (18 people) no significant effect. Disorders of consciousness (Zhang 2021): 11 of 95 positive (11.6%); zolpidem 5/79 (6.3%), lorazepam 6/43 (14.0%); traumatic injury zolpidem 5/49 (10.2%), lorazepam 2/29 (6.9%); anoxic injury lorazepam 4/14 (28.6%), zolpidem 0/30 (p = 0.007); stroke 0/7 trials.",
       ev1, g1, "replicated",
       "New answer (v65 h35, AI reader 1602): benzodiazepines and zolpidem bringing some people out of catatonia and low states of consciousness (Bot 2026; Zhang 2021).")

# ---------------------------------------------------------------- myth 4: US overdose deaths fell in 2024
ev2 = [
    A("friedman_2026", "METHODS, 1st and 2nd paragraphs",
      "representing all registered overdose deaths in the USA, were obtained for the 1999–2024 period",
      "National death data on all registered US overdose deaths, 1999 to 2024, from the CDC WONDER platform, by underlying cause of death (unintentional, suicide, homicide and undetermined intent), with the substances involved taken from the multiple-cause codes: prescription opioids, heroin, synthetic opioids (called fentanyl here), cocaine, psychostimulants (called methamphetamine here) and xylazine. For each substance, deaths that also involved fentanyl could be taken out."),
    A("friedman_2026", "METHODS, 3rd paragraph",
      "The analysis was not pre‐registered, and the results should therefore be considered exploratory.",
      "Deaths recorded for 2024 were provisional and may slightly over- or underestimate the final records; 2023 and earlier were final. All rates are crude, per 100 000 population. The analysis was not pre-registered and the authors call the results exploratory.",
      "qualifies"),
    A("friedman_2026", "RESULTS, 3rd and 4th paragraphs; Abstract",
      "overdose death rates fell to 23.7 per 100 000 in 2024, representing a 24.4% reduction",
      "Across all groups the overdose death rate fell to 23.7 per 100 000 in 2024, 24.4% lower than in 2023, after many years of increases (Abstract). Non-Hispanic Black and African Americans had the largest decrease of any group, by 14.94 per 100 000 to 35.99 (29.3%), still 1.51 times the national average. Non-Hispanic American Indian and Alaska Native people had the highest rate, 50.8 per 100 000 (2.15 times the national average), an above-average absolute fall of 12.78 per 100 000 but a below-average relative fall of 20.1%. Non-Hispanic White people: 24.8 per 100 000 (1.04 times the national average), down 23.9%."),
    A("friedman_2026", "RESULTS, 2nd paragraph",
      "has been largely driven by declines in deaths involving illicit fentanyl",
      "The overall fall in 2023-2024 was largely driven by fewer deaths involving illicit fentanyl: fentanyl-involved deaths without stimulants fell from 31 193 in 2023 to 19 673 in 2024, and with stimulants from 41 583 to 28 062. Deaths involving stimulants without fentanyl grew from 18 142 to 18 907, from 17.3% of all overdose deaths in 2023 to 23.8% in 2024."),
    A("friedman_2026", "RESULTS, 1st paragraph",
      "Overdose death rates involving fentanyl with stimulants declined for the first time in 2024",
      "Death rates involving prescription opioids and heroin, without fentanyl, began to fall in 2017 and 2016 (waves 1 and 2); illicit fentanyl without stimulants in 2022 (wave 3); fentanyl with stimulants for the first time in 2024 (wave 4). Deaths involving methamphetamine and cocaine without fentanyl kept increasing between 2023 and 2024. Xylazine-involved deaths held steady but were a growing share of fentanyl-involved deaths: 8.3% in 2023 and 12.6% in 2024."),
    A("friedman_2026", "RESULTS, 5th paragraph",
      "with this disparity rising to 3.13 times the national average by 2024",
      "In 2024, cocaine-involved deaths without fentanyl among non-Hispanic Black and African Americans were 3.13 times the national average rate; methamphetamine-involved deaths without fentanyl among non-Hispanic American Indian and Alaska Native people 3.24 times; xylazine-involved deaths among Black and African Americans 1.66 times. Fentanyl deaths with and without stimulants continued to affect these two groups disproportionately.",
      "qualifies"),
    A("friedman_2026", "DISCUSSION, 4th to 7th paragraphs",
      "Further research is needed to assess the relative contributions of these factors.",
      "Why deaths fell was not tested. The authors call the fall likely multi-factorial and list possible drivers from other research: simulation models suggesting a smaller at-risk population as perhaps the single most important driver, a sudden drop in the supply or purity of illicit fentanyl (a 'fentanyl drought'), the receding of the COVID-19 pandemic's effects, the scale-up of naloxone, and a shift from injecting to smoking opioids; part of the pattern may reflect regression to the mean. Further research is needed to weigh these factors.",
      "qualifies"),
    A("friedman_2026", "CONCLUSION, 1st paragraph; DISCUSSION, 2nd paragraph",
      "Despite recent progress, US overdose death rates remain a global outlier",
      "US overdose death rates remain a global outlier: about 80 000 deaths in 2024; at Western Europe's rate, the authors estimate (citing another paper) about 9000 would have died. Other stimulant harms, such as substance-induced psychosis, have also risen (cited).",
      "qualifies"),
    A("friedman_2026", "DISCUSSION > Limitations, 1st paragraph",
      "The race/ethnicity categorizations used here have limitations, especially for American Indian and Alaska",
      "Limits: 2024 records are provisional and may change; race and ethnicity categories have limitations, especially for American Indian and Alaska Native people, which may mask how large the inequalities are; a change in race classification between 2017 and 2018 may break continuity; multiracial people were excluded from 2018.",
      "qualifies"),
]

st2 = ("US overdose deaths are no longer climbing: in national death records of all registered overdose deaths from 1999 to 2024 (CDC WONDER; Friedman et al., 2026; Addiction; funded by the US CDC and the National Institute on Drug Abuse), the overdose death rate fell to 23.7 per 100,000 in 2024, 24.4% lower than in 2023, after many years of increases. "
       "The fall was driven mainly by fewer deaths involving illicitly made fentanyl: deaths involving fentanyl without stimulants fell from 31,193 in 2023 to 19,673 in 2024, and those involving fentanyl with stimulants such as cocaine or methamphetamine, the crisis's 'fourth wave', from 41,583 to 28,062, their first fall. Deaths involving prescription opioids and heroin without fentanyl had been falling since 2017 and 2016, and those involving fentanyl without stimulants since 2022. "
       "Not everything fell: deaths involving stimulants without fentanyl rose from 18,142 to 18,907, from 17.3% to 23.8% of all overdose deaths, with deaths involving cocaine and methamphetamine without fentanyl both still increasing; deaths involving the veterinary sedative xylazine held steady but were found in a growing share of fentanyl-involved deaths (8.3% in 2023, 12.6% in 2024). About 80,000 people died of overdoses in 2024, and the authors call US rates a global outlier. "
       "Non-Hispanic Black and African Americans had the largest fall of any group (by 29.3%, to 36.0 per 100,000) but still died at 1.51 times the national rate; non-Hispanic American Indian and Alaska Native people had the highest rate (50.8 per 100,000, 2.15 times the national rate) and a below-average relative fall (20.1%); non-Hispanic White people were near the average (24.8; down 23.9%). Deaths involving cocaine without fentanyl among Black Americans were 3.13 times the national rate, and those involving methamphetamine without fentanyl among American Indian and Alaska Native people 3.24 times. "
       "Limits: one year of decline; why deaths fell was not tested, and the authors list possible reasons from other research (a smaller at-risk population, a drop in fentanyl supply or purity, the end of the pandemic's effects, more naloxone, a shift from injecting to smoking, and in part regression to the mean); the 2024 figures are provisional; the analysis was not planned in advance and is called exploratory; race on death records has limits, especially for American Indian and Alaska Native people, and multiracial people were left out from 2018; rates are crude, not age-adjusted. Certainty: low. Status: single study.")

plain2 = ("Are overdose deaths in the US still climbing every year? No. After many years of increases, US national death records show the overdose death rate fell 24.4% from 2023 to 2024, mostly because fewer deaths involved illegally made fentanyl. Deaths from fentanyl taken together with stimulants such as cocaine or methamphetamine fell for the first time. "
          "The crisis is not over: about 80,000 people died in 2024, deaths involving stimulants without fentanyl kept rising, and the animal sedative xylazine was found in a growing share of fentanyl deaths. Black Americans' death rate fell the most but stayed one and a half times the national rate, and American Indian and Alaska Native people had the highest rate, more than twice the national rate. "
          "The study did not test why deaths fell, the 2024 figures are still provisional, and one year's fall cannot say what comes next.")

g2 = G("low",
       (0, "A count of all registered US overdose deaths; 2024 figures are provisional and race coding has known limits, both stated."),
       (0, "One data source; the abstract and results agree."),
       (0, "Answers the question directly for the US, 2023 to 2024."),
       (0, "Counts and rates of the whole population, not sample estimates."),
       (0, "Not applicable to a national count."),
       "low",
       "Descriptive national death counts start low and are not rated down: they cover every registered death, and their limits (provisional 2024 data, race coding) are stated. Rated describes: trends, not causes. One study: single-study.")

c2 = C("cl_fent_deaths_fall_2024", "fentanyl-and-analogues", 10, st2, plain2,
       "All registered US overdose deaths, 1999-2024 (CDC WONDER national death records; 2024 provisional)",
       "Year (2024 against 2023), substances involved and race and ethnicity",
       "2023 and earlier years",
       "Overdose deaths and crude death rates per 100,000",
       "describes",
       "National rate 23.7 per 100,000 in 2024, down 24.4% from 2023. Fentanyl without stimulants 31,193 to 19,673 deaths; fentanyl with stimulants 41,583 to 28,062; stimulants without fentanyl 18,142 to 18,907 (17.3% to 23.8% of overdose deaths); xylazine in 8.3% to 12.6% of fentanyl-involved deaths. Black and African Americans 35.99 per 100,000 (−29.3%; 1.51 times national); American Indian and Alaska Native 50.8 (−20.1%; 2.15 times); White 24.8 (−23.9%; 1.04 times). About 80,000 deaths in 2024.",
       ev2, g2, "single-study",
       "New answer (v65 h35, AI reader 1602): the 2024 fall in US overdose deaths, by substance and race and ethnicity (Friedman 2026).")

# ---------------------------------------------------------------- myth 10: fatal occupational asthma in a cannabis worker
ev3 = [
    A("weaver_2023", "Abstract",
      "Respiratory tract or skin symptoms were reported by four of 10 coworkers with similar",
      "A CDC report (MMWR) of an Occupational Safety and Health Administration (OSHA) inspection with a worksite exposure assessment, coworker and next-of-kin interviews and medical record reviews, with the Massachusetts Department of Public Health: a worker at a Massachusetts cannabis cultivation and processing facility had worsening work-associated breathing symptoms that ended in a fatal asthma attack in January 2022; four of 10 coworkers with similar duties reported breathing or skin symptoms."),
    A("weaver_2023", "Case Report, 1st paragraph",
      "although her daughter had no previous history of asthma, allergies, or skin rash",
      "A woman aged 27 began work on May 20, 2021, at an indoor cannabis cultivation and processing facility, as a cycle counter throughout the facility, including where cannabis was ground. Her mother later reported that she had no previous history of asthma, allergies or skin rash, but developed a work-related runny nose, cough and shortness of breath after 3-4 months of employment; wheezing was noted at an examination during COVID-19 testing in late July."),
    A("weaver_2023", "Case Report, 2nd paragraph",
      "the vacuum had no high-efficiency particulate air (HEPA) filter, and visible dust escaped",
      "From October 1 she worked in flower production, grinding cannabis flowers and making prerolls, with more dust exposure: grinder dust went to a shop vacuum without a high-efficiency particulate air (HEPA) filter, and visible dust escaped; ground product was also handled openly. Coworkers said her cough increased, particularly when the grinder was on. She wore her own N95 respirator and company-required long sleeves and gloves, and her workstation was moved outside the grinder room."),
    A("weaver_2023", "Case Report, 3rd and 4th paragraphs",
      "On January 4, 2022, the employee told a coworker that her shortness of breath",
      "On November 9 she was taken from work to an emergency department with acute breathlessness and given asthma treatment; she said she did not have asthma but might be allergic to something at work. On January 4, 2022, after two weeks of worsening breathlessness, she had a severe asthma attack at work while filling prerolls, despite her reliever inhaler; she died on January 7, 2022. No autopsy was performed."),
    A("weaver_2023", "Public Health Investigation, 1st paragraph",
      "The pulmonologist excluded asthma and implicated cigarette and marijuana smoking",
      "Records showed a lung evaluation in 2016 for chronic cough: the lung specialist excluded asthma and put the cough down to cigarette and marijuana smoking, gastroesophageal reflux disease and rhinitis. Her primary care physician had not seen her since 2015.",
      "qualifies"),
    A("weaver_2023", "Public Health Investigation, 2nd paragraph",
      "OSHA interviewed one former and nine current flower production coworkers of the employee",
      "After the grinder was connected to a new HEPA-filtered vacuum, OSHA's 8-hour air samples found respirable dust of 0.012 mg/m3 for the grinder operator (limit 5 mg/m3) and endotoxin of 27 EU/m3 (Dutch recommendation 90 or less). Of one former and nine current flower production coworkers interviewed in February-April 2022, four reported work-related breathing or skin symptoms."),
    A("weaver_2023", "Discussion, 1st paragraph",
      "Airborne respirable dust and endotoxin levels below occupational exposure limits do not exclude",
      "In the authors' view, her lack of a history of asthma and the timing of her symptoms with work are consistent with occupational asthma (new-onset asthma caused at work); dust and endotoxin levels below exposure limits do not exclude enough airborne allergen to trigger asthma and other allergic symptoms."),
    A("weaver_2023", "Discussion, 5th paragraph",
      "latency from first exposure was longer because of personal cannabis use",
      "Occupational asthma usually appears months to years after first exposure; the authors note her symptoms came soon after she started work, but that her first exposure to cannabis was earlier because of personal cannabis use, and that cross-sensitivity with other plant allergens may have predisposed her.",
      "qualifies"),
    A("weaver_2023", "Discussion > Limitations, 1st paragraph",
      "this finding was not evaluated by skin testing or specific immunoglobulin E tests",
      "Limits: her course is consistent with fatal asthma triggered by cannabis allergy, but this was not tested by skin or specific IgE tests; airborne cannabis allergen could not be measured; investigators could not speak with her, so details came from records and interviews with coworkers and family.",
      "qualifies"),
    A("weaver_2023", "Discussion, 2nd and 3rd paragraphs",
      "13 of 31 employees had symptoms suggestive of asthma",
      "Cited studies (second-hand): enhanced surveillance in Washington State found seven asthma cases among employees of indoor cannabis production facilities; at one Washington facility 13 of 31 employees had symptoms suggestive of asthma, and of 10 with occupational allergy symptoms, five had skin tests consistent with cannabis sensitisation."),
    A("weaver_2023", "Discussion > Implications for Public Health Practice, 1st paragraph",
      "important to recognize that work in cannabis production is a risk for occupational allergies",
      "The authors conclude that work in cannabis production is a risk for occupational allergies, call for research into how common they are, and list protective measures (exposure control, training, protective equipment, medical monitoring)."),
]

st3 = ("A job in the legal cannabis industry can carry a serious health risk from cannabis dust, as one fatal case shows. A CDC report (Weaver et al., 2023; MMWR) of an Occupational Safety and Health Administration (OSHA) inspection, with the Massachusetts Department of Public Health, describes a woman aged 27 who began work in May 2021 at an indoor cannabis cultivation and processing facility in Massachusetts, at first counting products throughout the facility, including where cannabis was ground. "
       "Her mother reported that she had no previous history of asthma, allergies or skin rash, but after 3 to 4 months at work she developed a runny nose, cough and shortness of breath at work. From October 2021 she ground cannabis flowers and filled prerolls; dust escaped from a grinder vacuum without a HEPA filter, and coworkers said her cough worsened when the grinder ran, although she wore her own N95 respirator. She was taken to an emergency department in November with breathlessness, and in January 2022 she died after a severe asthma attack at work. "
       "Investigators judged her course consistent with occupational asthma, likely triggered by cannabis allergy. Four of 10 flower production coworkers interviewed reported work-related breathing or skin symptoms. Air samples taken after a filtered vacuum was fitted showed dust and bacterial toxin (endotoxin) levels below occupational limits, which, the authors say, does not rule out enough cannabis allergen in the air to trigger asthma. Cited studies (second-hand) found seven asthma cases among indoor cannabis workers in Washington State and symptoms suggesting asthma in 13 of 31 employees at one facility there. "
       "Limits, as the authors give them: the cannabis allergy was not confirmed by skin or blood (IgE) tests; cannabis allergen in the air could not be measured; she could not be interviewed, so details come from records, coworkers and family. A 2016 lung evaluation for a long-lasting cough had ruled out asthma and put the cough down to cigarette and cannabis smoking, reflux and rhinitis, and the authors note that her personal cannabis use meant her first exposure to cannabis came before the job. This is one death at one workplace; it shows that handling cannabis at work can cause occupational asthma, not how often, and it is not a finding about using cannabis. Certainty: very low. Status: single study.")

plain3 = ("Is a job in the legal weed industry harmless? Not always. A US government report describes a 27-year-old woman with no known asthma who started work at an indoor cannabis growing and processing facility in Massachusetts in 2021. After 3 to 4 months she had a runny nose, cough and breathlessness at work, which grew worse when she moved to grinding cannabis flowers and filling prerolls, where dust escaped from the grinder's vacuum. In January 2022 she died after a severe asthma attack at work. "
          "Investigators judged it to be asthma caused by her work, likely an allergy to cannabis dust, though allergy tests were never done. Four of 10 coworkers doing similar work reported breathing or skin symptoms. "
          "This is one death at one workplace: it shows the risk is real, not how common it is, and it is about handling cannabis at work, not about using it.")

g3 = G("low",
       (1, "A single case pieced together after death from records and interviews; the cannabis allergy was not confirmed by tests and allergen levels could not be measured."),
       (0, "One case; cited reports from Washington State point the same way."),
       (1, "The question is about cannabis industry jobs in general; the evidence is one worker at one Massachusetts facility."),
       (0, "Not an estimate; a single described case."),
       (0, "Not applicable."),
       "very-low",
       "A case report starts low; down one for risk of bias and one for indirectness leaves very low, the lowest level. It shows that fatal occupational asthma can happen in cannabis production, not how often. One case: single-study.")

c3 = C("cl_can_worker_fatal_asthma", "cannabis", 9, st3, plain3,
       "One 27-year-old worker at an indoor cannabis cultivation and processing facility in Massachusetts, 2021-2022, and 10 of her flower production coworkers",
       "Work exposure to cannabis dust (grinding flowers, filling prerolls, working near ground product)",
       "None (a case report); her health before the job, from records and her mother's account",
       "Work-related breathing symptoms, occupational asthma and death",
       "describes",
       "One death (January 2022) from an asthma attack at work, judged consistent with occupational asthma from cannabis allergy (not confirmed by tests); 4 of 10 coworkers with work-related breathing or skin symptoms; after a HEPA vacuum was fitted, respirable dust 0.012 mg/m3 (limit 5) and endotoxin 27 EU/m3 (recommendation 90 or less). Second-hand: 7 asthma cases in Washington State cannabis facilities; 13 of 31 employees at one facility with symptoms suggesting asthma.",
       ev3, g3, "single-study",
       "New answer (v65 h35, AI reader 1602): a cannabis production worker's fatal occupational asthma (Weaver 2023).")

if bad:
    for b in bad: print("LOCATE MISSING:", b)
    sys.exit(1)

json.dump([c1, c2, c3], open(ROOT / "data/claims/_incoming/v65_w1602.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- plain lines and myth-or-fact cards
S = {"claims": {
    "cl_benzo_catatonia_awakening": {
        "q": "Do pills like Valium and Ambien only ever knock people out?",
        "topic": "Myths and facts", "myth_section": "m-stories", "pages": ["benzodiazepines"],
        "short": "Not always. In hospital, about 3 in 4 people with catatonia, who may stop moving or speaking, improved on them, mostly in small uncontrolled studies.",
        "but": "Almost no study had a comparison group, and the one controlled trial, in long-lasting catatonia, found no clear effect.",
        "how": [
            "A 2026 review of 53 studies, mostly small case series using lorazepam, found on average 77% of people responded and 53% were free of catatonia; treatment mostly lasted a week or less.",
            "Catatonia can be life-threatening if untreated; 23% to 45% of people in the studies did not respond enough, and many were then given electroconvulsive therapy (ECT).",
            "In one US brain-injury rehabilitation unit, 11 of 95 people in a low state of consciousness given zolpidem or lorazepam became clearly more alert or able; others showed no change or became drowsy or fell asleep.",
            "After brain injury from lack of oxygen, 4 of 14 responded to lorazepam and none of 30 to zolpidem; no stroke patient given a trial responded.",
        ],
        "how_src": [["bot_2026"], ["bot_2026"], ["zhang_2021"], ["zhang_2021"]],
        "rate": "Mostly small studies with no comparison group, plus one unit's records, so natural recovery or expectations cannot be ruled out; the only controlled trial found no clear effect.",
    },
    "cl_fent_deaths_fall_2024": {
        "q": "Are overdose deaths in the US still climbing every year?",
        "topic": "Myths and facts", "myth_section": "m-opioids",
        "pages": ["fentanyl-and-analogues", "heroin", "prescription-opioids", "cocaine", "methamphetamine", "general"],
        "short": "No. US national death records show the overdose death rate fell 24.4% from 2023 to 2024, mostly because fewer deaths involved illegally made fentanyl.",
        "but": "One year's fall, with 2024 figures still provisional: about 80,000 people still died, and deaths involving stimulants without fentanyl kept rising.",
        "how": [
            "Deaths involving fentanyl without stimulants fell from 31,193 to 19,673, and with stimulants from 41,583 to 28,062, their first fall.",
            "Deaths involving cocaine or methamphetamine without fentanyl rose from 18,142 to 18,907, from 17.3% to 23.8% of overdose deaths; xylazine was in 12.6% of fentanyl deaths, up from 8.3%.",
            "Black Americans' rate fell most, by 29.3%, but stayed 1.51 times the national rate; American Indian and Alaska Native people had the highest rate, 2.15 times the national rate.",
            "The study did not test why: the authors list possible reasons, such as fewer people at risk, less fentanyl for sale, more naloxone and a shift from injecting to smoking.",
        ],
        "how_src": [["friedman_2026"], ["friedman_2026"], ["friedman_2026"], ["friedman_2026"]],
        "rate": "A count of every registered US overdose death, but the 2024 figures are provisional, the analysis was not planned in advance, race on death records has limits, and one year's fall cannot show what comes next.",
    },
    "cl_can_worker_fatal_asthma": {
        "q": "Is working in the legal weed industry a harmless job?",
        "topic": "Myths and facts", "myth_section": "m-cannabis", "pages": ["cannabis"],
        "short": "Not always: a 27-year-old Massachusetts cannabis worker with no known asthma developed asthma that investigators linked to her work, and died after an attack at work.",
        "but": "One death at one workplace; her cannabis allergy was never confirmed by tests, and it says nothing about using cannabis.",
        "how": [
            "She ground cannabis flowers and filled prerolls; dust escaped from a grinder vacuum without a fine (HEPA) filter, and coworkers said her cough worsened when the grinder ran.",
            "4 of 10 flower production coworkers interviewed reported breathing or skin symptoms at work.",
            "Dust and bacterial toxin levels measured after a filtered vacuum was fitted were below work limits; the investigators say that does not rule out enough cannabis allergen to trigger asthma.",
            "Earlier reports the authors cite found asthma symptoms among indoor cannabis workers in Washington State, 13 of 31 at one facility.",
        ],
        "how_src": [["weaver_2023"], ["weaver_2023"], ["weaver_2023"], ["weaver_2023"]],
        "rate": "One worker's case, pieced together from records and interviews; allergy tests were not done and cannabis allergen in the air could not be measured, so it shows what can happen, not how often.",
    },
}, "tf": {
    "benzodiazepines": [
        {"claim": "cl_benzo_catatonia_awakening",
         "statement": "In hospital studies of catatonia, most people improved when given a benzodiazepine, usually lorazepam.",
         "answer": True,
         "why": "A 2026 review of 53 mostly small studies found about 3 in 4 responded. Almost none had a comparison group, and the one controlled trial found no clear effect."},
        {"claim": "cl_benzo_catatonia_awakening",
         "statement": "In a US brain-injury unit, most people in a low state of consciousness given zolpidem or lorazepam became more alert.",
         "answer": False,
         "why": "Only 11 of 95 clearly improved. Others showed no change, or became drowsy or fell asleep."},
    ],
    "fentanyl-and-analogues": [
        {"claim": "cl_fent_deaths_fall_2024",
         "statement": "US overdose deaths involving illegally made fentanyl fell sharply between 2023 and 2024.",
         "answer": True,
         "why": "National death records show fewer fentanyl deaths, with and without stimulants. The 2024 figures are provisional."},
        {"claim": "cl_fent_deaths_fall_2024",
         "statement": "US deaths involving fentanyl together with stimulants were still rising in 2024.",
         "answer": False,
         "why": "They fell for the first time in 2024, from 41,583 to 28,062 in national death records. The 2024 figures are provisional."},
    ],
    "heroin": [
        {"claim": "cl_fent_deaths_fall_2024",
         "statement": "US overdose deaths involving heroin without fentanyl began falling around 2016.",
         "answer": True,
         "why": "National death records show them turning down in 2016. In 2024 the overall overdose death rate fell 24.4%."},
        {"claim": "cl_fent_deaths_fall_2024",
         "statement": "In 2024, the fall in US overdose deaths came mainly from fewer heroin deaths without fentanyl.",
         "answer": False,
         "why": "It came mainly from fewer deaths involving illegally made fentanyl. Heroin deaths without fentanyl had been falling since 2016."},
    ],
    "prescription-opioids": [
        {"claim": "cl_fent_deaths_fall_2024",
         "statement": "US overdose deaths involving prescription opioids, without fentanyl, have been falling since about 2017.",
         "answer": True,
         "why": "National death records show this first 'wave' of the crisis turning down in 2017. In 2024 overall overdose deaths fell 24.4%."},
        {"claim": "cl_fent_deaths_fall_2024",
         "statement": "In 2024, the fall in US overdose deaths came mainly from fewer prescription painkiller deaths.",
         "answer": False,
         "why": "It came mainly from fewer deaths involving illegally made fentanyl. Prescription opioid deaths without fentanyl had been falling since 2017."},
    ],
    "cocaine": [
        {"claim": "cl_fent_deaths_fall_2024",
         "statement": "US overdose deaths involving cocaine or methamphetamine without fentanyl kept rising in 2024, while overall deaths fell.",
         "answer": True,
         "why": "They rose from 18,142 to 18,907, from 17.3% to 23.8% of overdose deaths. The 2024 figures are provisional."},
        {"claim": "cl_fent_deaths_fall_2024",
         "statement": "In 2024, US cocaine overdose deaths without fentanyl hit every racial group about equally.",
         "answer": False,
         "why": "Black and African Americans' rate was 3.13 times the national average, in national death records."},
    ],
    "methamphetamine": [
        {"claim": "cl_fent_deaths_fall_2024",
         "statement": "US overdose deaths involving methamphetamine without fentanyl kept rising between 2023 and 2024.",
         "answer": True,
         "why": "National death records show deaths involving stimulants without fentanyl growing, to 23.8% of overdose deaths in 2024. The 2024 figures are provisional."},
        {"claim": "cl_fent_deaths_fall_2024",
         "statement": "In 2024, US methamphetamine overdose deaths without fentanyl hit every racial group about equally.",
         "answer": False,
         "why": "American Indian and Alaska Native people's rate was 3.24 times the national average, in national death records."},
    ],
    "general": [
        {"claim": "cl_fent_deaths_fall_2024",
         "statement": "The US overdose death rate fell by about a quarter between 2023 and 2024.",
         "answer": True,
         "why": "National death records show a 24.4% drop, to 23.7 per 100,000. The 2024 figures are provisional, and about 80,000 people still died."},
        {"claim": "cl_fent_deaths_fall_2024",
         "statement": "The 2024 fall in US overdose deaths was the same for every racial group.",
         "answer": False,
         "why": "Black Americans' rate fell most, by 29.3%, but stayed 1.51 times the national rate. American Indian and Alaska Native people had the highest rate and a smaller fall, 20.1%."},
    ],
    "cannabis": [
        {"claim": "cl_can_worker_fatal_asthma",
         "statement": "A legal cannabis worker in Massachusetts died in 2022 of asthma that investigators judged consistent with a cannabis allergy from work.",
         "answer": True,
         "why": "She had no known asthma before the job. Allergy tests were never done, so the link rests on her symptoms and their timing."},
        {"claim": "cl_can_worker_fatal_asthma",
         "statement": "If dust levels in a cannabis grinding room are below work limits, the dust cannot trigger asthma.",
         "answer": False,
         "why": "At one facility, measured dust and bacterial toxin were below limits, yet investigators say that does not rule out enough cannabis allergen to trigger asthma."},
    ],
}}
json.dump(S, open(ROOT / "data/verification/v65/h35/w1602_simple.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("written")
