#!/usr/bin/env python3
"""Writer 1607, batch h35: builds v65_w1607.json (2 new answers), patch_v65_w1607.json (cl_n2o_nerve_damage),
three slim cards and w1607_simple.json. Run: python3 -I data/verification/v65/h35/w1607_make.py (from the repository root)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
D = "2026-12-18"
W = "AI reader 1607 (v65 writer)"
LB = W + ", from the PDF"


def A(ref, card, loc, locate, extracted, role="supports", src=None, quote=None):
    e = {"reference": ref, "study_card": card, "page": "PMC HTML", "locator": loc, "locate": locate}
    if quote: e["quote"] = quote
    e.update({"extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": LB,
              "located_on": D, "source_read": src})
    return e


# ---------------------------------------------------------------- myth 1: alcohol and witnesses
SG = ("PMC HTML full text of Gawrylowicz et al. (2017), PMC5362659 (open access): every section, Tables 1 to 3, notes "
      "and funding note, read as prepared text (pmc.txt)")
g = lambda *a, **k: A("gawrylowicz_2017", "sc_gawrylowicz_2017", *a, src=SG, **k)
ev1 = [
    g("Method > Participants and design, 1st paragraph",
      "Eighty-three participants (students and staff from London South Bank University)",
      "83 participants, students and staff of London South Bank University (60 women, 23 men), aged 18 to 58 (mean 27.38); "
      "one did not return for the second session; screened (age, weight, height, drinking history, medical conditions) "
      "to make sure drinking was safe for them; a 3 × 2 mixed design (condition between people; planted against "
      "control items within people)."),
    g("Method > Materials > Crime event, 1st paragraph",
      "The event was a video-recorded staged non-violent crime depicting a distractor burglary",
      "The witnessed event was a filmed, staged, non-violent burglary (two people steal jewellery, money and a laptop "
      "from a house), 4 min and 25 s long."),
    g("Method > Procedure, 1st paragraph",
      "participants were randomly assigned to one of three conditions",
      "After watching the film, people were randomly assigned to alcohol they expected (Beck's lager; alcohol condition, "
      "N = 28), alcohol they did not expect, told it was alcohol-free Beck's Blue (reverse placebo, N = 28), or no "
      "alcohol and no alcohol expected (Beck's Blue; control, N = 27); the target was a peak blood alcohol of about "
      "0.06%; drinks were poured out of sight; every group followed the same procedure, breath tests included."),
    g("Method > Materials > Post-event information (PEI) and memory test, 2nd and 3rd paragraphs",
      "The PEI was presented in a 330-word narrative.",
      "The post-event information was a 330-word written account in two versions, each with five misleading (planted "
      "false) items, the other version's five serving as control items; for example, the victim's blue jumper described "
      "as green. The next-day test had 10 cued-recall questions, five on misleading and five on control items, each with "
      "a confidence rating."),
    g("Method > Procedure, 2nd and 3rd paragraphs",
      "They were told that the narrative they read during the comprehension task",
      "After drinking, people read the account on scrambled cards and put it in order; the second session was the "
      "following day; people were told the account had contained some incorrect details, answered every question "
      "(guessing if needed), rated confidence, and marked which answers they would testify to in a court of law."),
    g("Results > Blood alcohol concentrations, 1st paragraph",
      "For the two groups who consumed alcohol (i.e., alcohol and reverse placebo group)",
      "Average blood alcohol in the two groups that drank was .065% (range .03% to .11%), measured by breath; the "
      "control group's was .00%; the alcohol and reverse placebo groups did not differ significantly."),
    g("Results > Proportion of misled responses, 1st paragraph; Table 1",
      "for the misinformation items a significant difference was present between the alcohol and control group",
      "On the misleading items, the control group gave the planted false detail significantly more often than the "
      "alcohol group (p = .002) and the reverse placebo group (p = .001), with no difference between the two alcohol "
      "groups (p > .999); on control items the groups did not differ significantly. Table 1, misled responses on "
      "misleading items (proportion out of 5): alcohol .30 [.213, .380], control .50 [.420, .587], reverse placebo "
      ".27 [.189, .353]; overall condition effect F (2, 79) = 3.51, p = .035."),
    g("Results > Proportion correct responses, 1st paragraph",
      "The main effect for condition, F (2, 79) = .05, p = .956",
      "Correct answers: no significant main effect of condition (p = .956) and no significant item by condition "
      "interaction (p = .267)."),
    g("Results > Proportion testified responses, 1st paragraph; Table 2",
      "the control group was significantly more likely to testify to a misled response",
      "The control group was significantly more likely to say it would testify to a misled response than the alcohol "
      "(p = .002) and reverse placebo (p = .001) groups; no group differences for testifying to correct or incorrect "
      "answers. Table 2, misled responses testified: alcohol .30, control .50, reverse placebo .27."),
    g("Results > Confidence ratings in correct, incorrect and misled responses, 1st paragraph",
      "Neither the main effect for Condition, F (2, 66) = .58, p = .562",
      "Confidence: no significant main effect of condition (p = .562) and no significant interaction with response type "
      "(p = .390)."),
    g("Discussion, 3rd paragraph",
      "These are tentative conclusions and further research is needed to disentangle expectancy",
      "Because both the alcohol and reverse placebo groups were less suggestible, the authors read the effect as more "
      "likely pharmacological than due to beliefs about alcohol, calling this tentative; they did not measure "
      "participants' beliefs about their intoxication and cannot rule out that control participants thought they had "
      "drunk alcohol.", role="qualifies"),
    g("Discussion, 2nd and 4th paragraphs",
      "intoxication reduces the formation of new memories thereby protecting already existing memories",
      "The authors' explanation: intoxication reduces the forming of new memories and so protects memories already "
      "formed from interference (retrograde facilitation); they found no group difference in correct responses, "
      "which they say goes against the idea that alcohol strengthens earlier memories.", role="qualifies"),
    g("Discussion, 9th paragraph",
      "The average peak BAC of .065% in the current study could be considered fairly low",
      "The authors call for studies in more realistic forensic settings, note that the average peak blood alcohol of "
      ".065% could be considered fairly low compared with levels more likely found in the real world, and ask whether "
      "the protective effect lasts over the long delays common between a crime and a witness's recall.",
      role="qualifies"),
    g("Discussion, 8th paragraph",
      "It remains to be seen whether the alcohol-induced retrograde facilitation effect can be generalized",
      "Whether the effect holds for other ways of giving misinformation (in questions, or face to face) remains to be "
      "seen; the study's scrambled-sentence task introduced it indirectly.", role="qualifies"),
    g("Results > Proportion of misled responses, note 2",
      "Participants gave more misled responses for narrative A (M = 2.14",
      "Which version of the account people read mattered: more misled responses with version A (M = 2.14) than B "
      "(M = 1.40), p = .002; the version did not change the effect of condition (interaction p = .441).",
      role="qualifies"),
    g("Introduction (main text), 1st and 2nd paragraphs",
      "those who were severely intoxicated were more suggestible to the leading questions",
      "Second-hand (studies cited by the authors): earlier studies of alcohol and eyewitness memory found generally "
      "detrimental or null effects; in a bar study, severely intoxicated people were more suggestible to leading "
      "questions than sober ones; in both studies the authors describe, people were intoxicated before witnessing "
      "the event.", role="qualifies"),
    g("Introduction (main text), 3rd paragraph",
      "can induce temporary anterograde amnesia to a point where individuals do not remember anything",
      "Second-hand: the authors write that alcohol and benzodiazepines taken before learning can cause temporary "
      "anterograde amnesia, the alcoholic blackout, which they call well known.", role="qualifies"),
    g("Discussion, 10th paragraph",
      "The assumption that alcohol inevitably impairs eyewitness memory performance is oversimplified.",
      "The authors conclude that the timing of drinking matters and that in certain circumstances alcohol can protect "
      "eyewitness memory by making people less suggestible to misinformation.",
      quote="The assumption that alcohol inevitably impairs eyewitness memory performance is oversimplified."),
]

c1 = {
    "id": "cl_alc_witness_misinformation",
    "substance": "alcohol",
    "section": 5,
    "statement": (
        "In a randomised laboratory experiment at London South Bank University (Gawrylowicz et al., 2017; "
        "Psychopharmacology), 83 students and staff (60 women and 23 men, aged 18 to 58, mean 27; screened to make sure "
        "drinking was safe for them; one did not come back on the second day) watched a 4-minute film of a staged, "
        "non-violent burglary and were then randomly given beer with alcohol that they were told contained alcohol "
        "(28 people), beer with alcohol that they were told was alcohol-free (28; a 'reverse placebo'), or alcohol-free "
        "beer that they were told was alcohol-free (27). As a study condition, the drinks aimed at a moderate level of "
        "alcohol in the blood (average .065%, measured by breath; range .03% to .11%). Everyone then read a written "
        "account of the crime with five false details planted in it (for example, the wrong colour of the victim's "
        "jumper), and the next day, sober, answered questions about what they had seen in the film, having been told "
        "the account contained some wrong details. People who had drunk no alcohol repeated the planted false details "
        "more often: on the questions about planted details, the sober group gave the false detail in a proportion of "
        ".50 of answers, against .30 for those who knew they had drunk and .27 for those who drank without knowing "
        "(p = .002 and p = .001 against the sober group; the two alcohol groups did not differ). On questions about "
        "details that were not planted, the groups showed no significant difference. The sober group was also more "
        "ready to say it would testify in court to a planted false detail. Drinking did not make people remember more "
        "of what really happened: correct answers showed no significant difference between the groups, and neither did "
        "how confident people were. Because people who drank without knowing it did as well as those who knew, the "
        "authors read the effect as coming from alcohol itself rather than from expecting it, a reading they call "
        "tentative: they did not ask whether the sober group believed it had drunk alcohol. Their explanation is that "
        "alcohol, by slowing the forming of new memories, shielded the memory of the film from the false account read "
        "afterwards ('retrograde facilitation'). The harm stands beside it: the paper's own introduction cites studies "
        "in which being drunk while seeing an event went with worse or no different eyewitness memory, and severely "
        "drunk people in a bar were more open to leading questions; it calls alcohol blackouts, not remembering what "
        "happened while drinking, well known (second-hand). Limits: one small experiment (27 or 28 people a group); a "
        "filmed crime, not a real one; a moderate level of alcohol that the authors say could be considered fairly low "
        "next to what real witnesses reach; one indirect way of planting false details and a test one day later, and "
        "the authors do not know whether the effect lasts over the longer delays common before witnesses are "
        "questioned; which of the two written accounts people read changed how many false details they repeated, "
        "though not the difference between groups; the paper mentions no registered protocol; the authors call for "
        "studies in real forensic settings. Nothing here suggests drinking to help memory. Certainty: very low. "
        "Status: single study."),
    "population": "83 students and staff of London South Bank University (60 women, 23 men, aged 18 to 58), screened as safe to drink alcohol; 82 completed the next-day test",
    "exposure": "Alcohol (lager) drunk after watching a filmed staged crime and before reading a written account with planted false details, either expected (28) or not expected (reverse placebo, 28); study target a moderate peak blood alcohol level",
    "comparator": "Alcohol-free lager that people were told was alcohol-free (27)",
    "outcome": "Next-day cued recall of the film: answers repeating planted false details, correct answers, confidence, and willingness to testify to an answer in court",
    "relation": "reduces",
    "magnitude": (
        "Planted false details repeated on the next day (proportion of answers to the five planted-detail questions, "
        "Table 1): sober control .50 (95% CI .420 to .587), alcohol expected .30 (.213 to .380), alcohol not expected "
        ".27 (.189 to .353); control against alcohol p = .002, against reverse placebo p = .001; alcohol groups not "
        "different. Non-planted items: no significant group difference. Correct answers: no significant effect of "
        "condition (p = .956). Willing to testify to a misled answer: control more than alcohol (p = .002) and reverse "
        "placebo (p = .001). Confidence: no significant group difference (p = .562). One randomised experiment, 27 to "
        "28 people a group."),
    "evidence": ev1,
    "grade": {
        "starting_level": "high",
        "domains": {
            "risk_of_bias": {"levels": 1, "note": "Randomised, with a reverse placebo, but no registered protocol is mentioned; the paper does not say whether the experimenter or the coders knew each person's group; the sober group's belief about its drink was not measured; which written account people read changed the number of false details repeated (not the group difference)."},
            "inconsistency": {"levels": 0, "note": "One study; the authors cite earlier laboratory findings in the same direction for memory of material learnt before drinking (second-hand)."},
            "indirectness": {"levels": 1, "note": "A filmed staged crime, a moderate blood alcohol level that the authors call fairly low next to real witnesses, misinformation given indirectly in writing and a test one day later; students and staff of one university."},
            "imprecision": {"levels": 1, "note": "27 or 28 people a group; the overall effect of condition was p = .035; a single small experiment."},
            "publication_bias": {"levels": 0, "note": "Not assessable for one study."},
            "large_effect": {"levels": 0},
            "dose_response": {"levels": 0},
            "plausible_confounding": {"levels": 0},
        },
        "certainty": "very-low",
        "reasoning": "A randomised experiment starts high; down one each for risk of bias (no registered protocol, blinding of staff and coders not described, the sober group's beliefs not measured), indirectness (a video, a moderate amount of alcohol, written misinformation, a next-day test) and imprecision (27 or 28 people a group), so very low. It shows that, in this experiment, people who drank after seeing a filmed crime repeated fewer planted false details the next day than people who did not drink; it does not show that drinking improves memory (correct answers showed no significant difference), that the effect holds for real crimes, heavier drinking or longer delays, or anything about drinking before or during an event, which the studies the paper cites link with worse or no different memory. Not used: the authors' practical suggestions for researchers.",
    },
    "status": "single-study",
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": D, "change": "New answer for the myth list (writer 1607, v65 batch h35): alcohol drunk after a filmed crime and planted false details (Gawrylowicz et al., 2017), read from the PMC full text."}],
    "verification": {"status": "draft", "drafted_by": W, "drafted_on": D},
    "plain": (
        "Does a drink after seeing a crime make you a worse witness? Not in one small London experiment. 83 students and "
        "staff watched a filmed burglary and were then, at random, given beer with alcohol, beer with alcohol they were "
        "told was alcohol-free, or alcohol-free beer. They then read an account of the crime with false details slipped "
        "in. The next day, sober, the people who had no alcohol repeated about half of the false details; those who drank "
        "repeated about 3 in 10, whether or not they knew they had drunk. The sober people were also more ready to swear "
        "to a false detail in court. The authors think alcohol, by slowing the forming of new memories, shielded the "
        "memory of the film from what came after, a reading they call tentative. Drinking did not help people remember "
        "more of what really happened, and the paper cites studies in which being drunk while seeing an event went with "
        "worse or no better memory, and calls blackouts well known. It is one small study, with a video, a moderate "
        "amount of alcohol and a test one day later; real witnesses often drink more, and whether it lasts longer is "
        "not known."),
}

# ---------------------------------------------------------------- myth 2: street methamphetamine
SK = ("PMC HTML full text of Koncsol et al. (2026), PMC13718678 (open access; the journal version, not the preprint): "
      "every section, Tables 1 to 3 and their notes, funding and competing-interest statements, read as prepared text "
      "(pmc.txt); the figures and Supplemental Table A are not in that text")
k = lambda *a, **kw: A("koncsol_2026", "sc_koncsol_2026", *a, src=SK, **kw)
ev2 = [
    k("Methods > Point-of-service drug checking, 1st paragraph",
      "anonymous participants utilizing a community-based drug checking program, Drug Checking Los Angeles",
      "Anonymous people using Drug Checking Los Angeles gave small samples of drug products at four sites in Los Angeles "
      "County (East Los Angeles, Downtown/Skid Row, Hollywood, South-Central), February 2023 to December 2025; an "
      "optional anonymous survey asked what the drug was sold as and what the person expected it to contain."),
    k("Methods > Laboratory-based confirmatory analysis, 1st and 2nd paragraphs",
      "NIST RaDAR evaluated all samples included in the study with direct-analysis-in-real-time mass spectrometry",
      "Samples were also sent to the National Institute of Standards and Technology Rapid Drug Analysis and Research "
      "program: all tested by DART-MS against a library of nearly 1500 substances (presence or absence only), a subset "
      "quantified by LC-MS/MS; laboratory methods may not detect by-products or precursors without laboratory standards."),
    k("Results, 1st paragraph",
      "We tested N = 2193 samples of drug product with DART-MS",
      "2193 samples tested, February 2023 to December 2025; 652 contained methamphetamine, 67% of them expected to "
      "contain it (432 methamphetamine only, plus 4 expected mixtures); the remaining 33% (n = 220) were not expected "
      "to contain methamphetamine."),
    k("Table 2, row 'Methamphetamine'",
      "Methamphetamine | 9 | 2.0% | 432 | 98.0% | 441 | 20.1%",
      "Of 441 samples expected to be methamphetamine, 432 (98.0%) were methamphetamine-positive and 9 (2.0%) were not."),
    k("Results > Co-prevalent compounds in methamphetamine, 1st paragraph; Table 1",
      "Most samples (n = 387, 89.6%) expected to be methamphetamine contained only methamphetamine",
      "Of 432 methamphetamine-positive samples expected to contain only methamphetamine, 387 (89.6%) had no other "
      "compound detected by DART-MS; the most common other compounds were cocaine (9, 2.1%), ephedrine (8, 1.9%), "
      "lidocaine (8, 1.9%) and fentanyl (7, 1.6%)."),
    k("Results > Purity of methamphetamine, 1st paragraph",
      "the average percent by mass of methamphetamine hydrochloride was 78.2% mass fraction",
      "208 of the 652 methamphetamine-positive samples were quantified; in those expected to be methamphetamine "
      "(n = 172 in this paragraph) the average was 78.2% methamphetamine hydrochloride by mass (SD 24.0%), from below "
      "the limit of quantitation (about 0.1%) to virtually pure (about 100%); for samples not pure but with nothing "
      "else detected, the authors think the rest was likely inert precursors and by-products of inefficient synthesis."),
    k("Table 3, rows 'Methamphetamine', 'Fentanyl' and 'Heroin'",
      "Methamphetamine | 78.2 | 24.0 | [<LOQ - ≈ 100%] | 145",
      "Table 3: methamphetamine expected, mean 78.2% by mass, SD 24.0, N = 145; fentanyl expected, mean 17.5%, SD 33.0, "
      "N = 30; heroin expected, mean 15.2%, SD 27.0, N = 9; all methamphetamine-positive quantified samples N = 208.",
      role="qualifies"),
    k("Abstract (highlights), 3rd paragraph",
      "Samples expected to contain methamphetamine had a mean purity of 72% (SD 24%).",
      "The highlights give a mean purity of 72% (SD 24%) for samples expected to contain methamphetamine, unlike the "
      "78.2% of the abstract, results and Table 3.", role="qualifies"),
    k("Introduction, 2nd paragraph",
      "Methamphetamine seized by law enforcement tends to have exceptionally high purity",
      "Second-hand (sources cited by the authors): methamphetamine seized by law enforcement has exceptionally high "
      "purity, recent US national averages exceeding 90%; seizures may be made higher in the supply chain, before "
      "cutting, than what buyers receive.", role="qualifies"),
    k("Discussion, 1st paragraph",
      "These findings illustrate that the purity of methamphetamine at the street-level in Los Angeles",
      "Samples expected to be methamphetamine contained only methamphetamine 90% of the time; purity ranged from well "
      "below 1% to nearly 100%, average 78%; the authors conclude street purity in Los Angeles is not as uniform or "
      "high as law-enforcement seizure data suggest (95%-100%)."),
    k("Results > Methamphetamine’s role as an adulterant, 1st paragraph; Table 2",
      "methamphetamine was detected in 8.5% of expected fentanyl samples (n = 62)",
      "In about 33% (n = 220) of samples with methamphetamine, it was not expected. It was found in 8.5% of samples "
      "expected to be fentanyl (62; of 733 in Table 2), 16.4% of heroin (34; of 207), 14.0% of MDMA/MDA (19; of 136), "
      "70.4% of amphetamine (19; of 27), 41.2% of 2C-B (7; of 17), 11.5% of benzodiazepines (6; of 52), 33.3% of "
      "GHB/BDO (2; of 6), 4.0% of oxycodone (3; of 75) and 3.8% of powder and crack cocaine (6; of 158); in tars, pills "
      "(primarily as a substitute in counterfeit Adderall), liquids and other forms."),
    k("Results > Methamphetamine’s role as an adulterant, 2nd paragraph; Table 3",
      "among 30 samples expected to only contain fentanyl, the mean methamphetamine concentration was 17.5%",
      "As an adulterant, methamphetamine was at levels the authors call likely pharmacologically active: mean 17.5% by "
      "mass in 30 samples expected to be only fentanyl and 15.2% in 9 expected to be only heroin, very unevenly (this "
      "paragraph gives standard deviations of 33.0% and 27.0% for heroin and fentanyl respectively; Table 3 gives 33.0 "
      "for fentanyl and 27.0 for heroin)."),
    k("Discussion, 5th paragraph",
      "one sample of powder heroin contained 10 times more methamphetamine than heroin by weight",
      "Methamphetamine was regularly found in samples expected to be other drugs, mostly fentanyl, heroin and MDMA/MDA, "
      "sometimes far above trace amounts; one sample of powder heroin held 81% methamphetamine and only 7% heroin."),
    k("Discussion, 3rd paragraph",
      "Our findings do not support the notion that fentanyl has been regularly added",
      "Fentanyl was detected in 1.6% of samples expected to be methamphetamine, at very low concentrations where "
      "quantified; it is unknown how many were contaminated before purchase or later through shared equipment or "
      "storage; the findings may not generalize because drug markets are highly localized and change rapidly.",
      role="qualifies"),
    k("Discussion, 4th paragraph",
      "Any fentanyl cross-contamination, even trace amounts, presents a substantial risk of fatal opioid overdose",
      "The authors write that any fentanyl cross-contamination, even trace amounts, presents a substantial risk of "
      "fatal opioid overdose to people without opioid tolerance, and that messaging should not imply that fentanyl in "
      "methamphetamine is widespread.", role="qualifies"),
    k("Discussion, 2nd paragraph",
      "Individuals expecting or accustomed to lower purity samples may be inadvertently and unwittingly exposed",
      "The authors write that varying purity may expose people used to lower purity to a higher dose than they expect, "
      "likely with implications for toxicity, including risk of psychosis, mood dysregulation, cardiovascular and "
      "pulmonary harms.", role="qualifies"),
    k("Discussion, 6th paragraph",
      "may unknowingly be exposed to methamphetamine, which could have harmful or unpleasant consequences",
      "People who use fentanyl, heroin, amphetamines, 2C-B, MDMA, MDA and other phenethylamines may unknowingly be "
      "exposed to methamphetamine, which could have harmful or unpleasant consequences, typically at levels that may be "
      "pharmacologically active.", role="qualifies"),
    k("Discussion > Limitations, 1st paragraph",
      "it was not possible to completely distinguish between intentional adulteration and accidental cross-contamination",
      "Low-level findings may come from accidental cross-contamination (shared bags or containers, touching); the study "
      "could not completely tell this apart from intentional adulteration, though quantitative testing shows cases far "
      "above what cross-contamination alone would explain.", role="qualifies"),
    k("Discussion > Limitations, 2nd paragraph",
      "this is ultimately a convenience sample that may or may not be generalizable",
      "What a sample was expected to be was self-reported and open to memory errors and mixed-up bags; a convenience "
      "sample, perhaps brought more often after an adverse or unusual experience; DART-MS cannot detect some molecules "
      "such as lactose or starches and may miss synthesis by-products; the LC-MS/MS panel covered only a subset of "
      "compounds.", role="qualifies"),
    k("Funding acknowledgements; Declaration of Competing interest",
      "The funders had no role in designing the study, analyzing the data",
      "Funded by the Centers for Disease Control and Prevention (Overdose Data to Action: LOCAL), the National Institutes "
      "of Health and an equipment grant from the James B. Pendleton Charitable Trust, with NIH and NIDA support for two "
      "authors; the funders had no role in the study; the authors declare no competing interests.", role="qualifies"),
]

c2 = {
    "id": "cl_meth_street_purity",
    "substance": "methamphetamine",
    "section": 10,
    "statement": (
        "In 2193 drug samples that people brought to a community drug checking program in Los Angeles County (Drug "
        "Checking Los Angeles, four sites), February 2023 to December 2025, and that a US National Institute of "
        "Standards and Technology laboratory program tested by mass spectrometry (Koncsol et al., 2026; Drug and Alcohol "
        "Dependence Reports; the journal version of an earlier preprint; funded by the US Centers for Disease Control "
        "and Prevention, the National Institutes of Health and a charitable trust, the funders having no role; no "
        "competing interests declared), samples bought as methamphetamine were mostly just methamphetamine. Of 441 "
        "samples people expected to be methamphetamine, 432 contained it; of those 432, 387 (89.6%) had no other "
        "compound detected, and the most common other substances were cocaine (9, 2.1%), ephedrine (8), lidocaine (8) "
        "and fentanyl (7, 1.6%), the fentanyl at very low concentrations where it was measured. In the samples "
        "expected to be methamphetamine whose purity was measured, methamphetamine made up on average 78.2% of the "
        "weight (standard deviation 24.0), from below the measurable limit to virtually pure: lower and more uneven "
        "than the over 90% averages of US law-enforcement seizures the paper cites (second-hand). For samples with "
        "nothing else detected that were not pure, the authors think the rest was likely leftovers of inefficient "
        "manufacturing. The surprise runs the other way: methamphetamine turned up where people did not expect it. A "
        "third of all samples containing methamphetamine (220 of 652) had been expected to be something else: it was "
        "found in 62 of 733 samples expected to be fentanyl (8.5%), 34 of 207 expected to be heroin (16.4%), 19 of 136 "
        "expected to be MDMA or MDA (14.0%), 19 of 27 expected to be amphetamine (70.4%), 7 of 17 expected to be 2C-B, "
        "6 of 52 expected to be benzodiazepines and 6 of 158 expected to be cocaine or crack (3.8%), and in pills, "
        "mostly as a stand-in in counterfeit Adderall, as well as in tars and liquids. Where measured, it was often far "
        "more than a trace: on average 17.5% of the weight of 30 samples expected to be only fentanyl and 15.2% of 9 "
        "expected to be only heroin, very unevenly, and one powder expected to be heroin held 81% methamphetamine and "
        "7% heroin. The authors write that this unexpected methamphetamine could have harmful or unpleasant effects; "
        "that uneven purity may expose people to a stronger dose than they expect, with risks such as psychosis and "
        "heart and lung harm; and that any fentanyl, even traces, carries a substantial risk of fatal overdose for "
        "people without opioid tolerance, while their data do not support the idea that fentanyl is regularly added to "
        "methamphetamine in Los Angeles. Limits: a convenience sample of what people chose to bring, perhaps more often "
        "after an unusual experience, from one city in 2023 to 2025, and local drug markets change fast; what each "
        "sample was expected to be rests on people's own word and memory; small amounts may come from accidental "
        "cross-contamination (shared bags, tools or touch), which the study could not fully tell apart from deliberate "
        "adding, though large shares by weight go beyond what that would explain; the main test cannot detect some "
        "fillers, such as lactose or starches, nor manufacturing by-products without reference standards, so 'nothing "
        "else detected' is not 'nothing else there'; only some samples had amounts measured. The paper's own figures "
        "differ in places: the highlights give an average purity of 72%, the results and tables 78.2%; the measured "
        "samples expected to be methamphetamine number 172 in the text and 145 in Table 3; and the text gives the "
        "spread for heroin and fentanyl the other way round from Table 3 (the table's figures are used here). "
        "Certainty: very low. Status: single study."),
    "population": "2193 drug samples brought by people to Drug Checking Los Angeles (four sites, Los Angeles County), February 2023 to December 2025; 652 contained methamphetamine, 441 were expected to be methamphetamine",
    "exposure": "What the sample was sold as or expected to contain, by the person's own report",
    "comparator": "None: descriptive counts and laboratory measurements by expected drug",
    "outcome": "Methamphetamine and other compounds detected by DART-MS; methamphetamine purity or concentration by mass (LC-MS/MS) in a subset",
    "relation": "describes",
    "magnitude": (
        "Expected methamphetamine: 432 of 441 positive; 387 of 432 (89.6%) no other compound detected; fentanyl 7 "
        "(1.6%), cocaine 9 (2.1%); purity mean 78.2% by mass (SD 24.0; text n = 172, Table 3 N = 145; highlights 72%). "
        "Methamphetamine unexpected in 220 of 652 positive samples (33%): fentanyl 62 of 733 (8.5%), heroin 34 of 207 "
        "(16.4%), MDMA/MDA 19 of 136 (14.0%), amphetamine 19 of 27 (70.4%), 2C-B 7 of 17 (41.2%), benzodiazepines 6 of "
        "52 (11.5%), cocaine or crack 6 of 158 (3.8%), oxycodone 3 of 75 (4.0%). Mean methamphetamine share by weight "
        "when unexpected: fentanyl 17.5% (SD 33.0, N = 30), heroin 15.2% (SD 27.0, N = 9). Convenience sample of one "
        "city's drug checking; no comparison group."),
    "evidence": ev2,
    "grade": {
        "starting_level": "low",
        "domains": {
            "risk_of_bias": {"levels": 1, "note": "A convenience sample of what people chose to bring to drug checking, perhaps more often after an unusual experience; what each sample was expected to be is self-reported; accidental cross-contamination cannot be fully told apart from deliberate adding; the main test misses some fillers and by-products; only a subset was quantified; the paper's figures disagree in three places (72% against 78.2%, 172 against 145, standard deviations swapped)."},
            "inconsistency": {"levels": 0, "note": "One study; the authors cite law-enforcement seizure data showing higher purity, which they explain by where in the supply chain seizures are made (second-hand)."},
            "indirectness": {"levels": 0, "note": "Worded for samples brought to one Los Angeles program in 2023 to 2025, not for street drugs everywhere."},
            "imprecision": {"levels": 0, "note": "Large numbers for the main shares; some groups are small (27 amphetamine, 17 2C-B samples), given with their counts."},
            "publication_bias": {"levels": 0, "note": "Not assessable for one study."},
            "large_effect": {"levels": 0},
            "dose_response": {"levels": 0},
            "plausible_confounding": {"levels": 0},
        },
        "certainty": "very-low",
        "reasoning": "A descriptive laboratory study of a convenience sample starts low; down one for risk of bias (self-selected samples, self-reported expectations, cross-contamination not fully separable, fillers missed by the test, the paper's own figures disagreeing), so very low. It describes what one city's drug checking program found: samples bought as methamphetamine mostly held methamphetamine alone, at uneven purity, while methamphetamine often turned up in samples bought as other drugs. It cannot say how common this is in Los Angeles's whole market, elsewhere, or later, nor show harm to any person. Not used: the authors' public-health and messaging recommendations, the international reports they cite, their speculation on why methamphetamine is added and the self-reported prices; no amount to take is given.",
    },
    "status": "single-study",
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": D, "change": "New answer for the myth list (writer 1607, v65 batch h35): methamphetamine purity and methamphetamine in other drugs in Los Angeles drug checking (Koncsol et al., 2026), read from the PMC full text."}],
    "verification": {"status": "draft", "drafted_by": W, "drafted_on": D},
    "plain": (
        "Is street meth cut with all sorts of other stuff? In Los Angeles, mostly not. A drug checking program tested "
        "2193 samples people brought in from 2023 to 2025. Of the samples bought as meth that contained meth, about 9 in "
        "10 held nothing else the tests could find, and fentanyl was found in fewer than 2 in 100, at very low levels "
        "where measured. Purity was uneven: on average about 78% of the weight was meth, from almost none to nearly pure. "
        "The surprise runs the other way: meth turned up where people did not expect it, in 62 of 733 samples bought as "
        "fentanyl, 34 of 207 bought as heroin and 19 of 136 bought as MDMA or MDA, often as a big share of the weight; "
        "one 'heroin' was 81% meth. The authors write that unexpected meth could be harmful or unpleasant, that uneven "
        "purity can mean a stronger dose than expected, and that even traces of fentanyl can cause a deadly overdose in "
        "people without opioid tolerance. These are samples people chose to bring, in one city, with what each should be "
        "resting on their word; the tests cannot see some fillers such as lactose or starches; some meth may come from "
        "shared bags or tools; and some of the paper's own figures disagree."),
}

# ---------------------------------------------------------------- myth 3: patch to cl_n2o_nerve_damage
SD = ("PMC HTML full text of Dawudi et al. (2024), PMC11136741 (open access): every section, Table 1 and figure legends, "
      "read as prepared text (pmc.txt); the figures, the supplement and any funding or competing-interest statement are "
      "not in that text")
d = lambda *a, **kw: A("dawudi_2024", "sc_dawudi_2024", *a, src=SD, **kw)
ev3 = [
    d("Methods, 1st paragraph",
      "we established a retrospective multicentric cohort of adult patients with severe NI-NDs",
      "Retrospective multicentre cohort of adults with severe nitrous oxide-induced myelopathy or peripheral neuropathy, "
      "January 1, 2018, to December 31, 2021; all neurology and general internal medicine departments of the Greater "
      "Paris area contacted; symptoms related to nitrous oxide with no alternative diagnosis and hospital care required. "
      "Comparison rates of myelitis and Guillain–Barré syndrome came from a 1/97th sample of the French health insurance "
      "database (91,000 inpatients), adults hospitalized from 2011 to 2019."),
    d("Results, 1st paragraph",
      "Out of the 81 units contacted, 78 (96%) participated in the retrospective study",
      "78 of 81 units (96%) took part and reported 181 patients; 169 (95%) from neurology; 143/178 (80%) hospitalized. "
      "No cases were detected before the end of 2019; the incidence then rose sharply in 2020, with a maximum of 143/178 "
      "(80%) cases in 2021."),
    d("Results, 2nd paragraph",
      "with full recovery reported only in 5/64 (8%)",
      "One hundred and seven patients (60%) were aged 20 to 25, with no previous medical history in 169/178 (95%); 44/181 (25%) myelopathy, "
      "66/181 (37%) peripheral neuropathy, 68/181 (38%) mixed; an acute Rankin score of 4 or more in 42/128 (33%) with "
      "data; of 64 with data after 1 month, full recovery in 5/64 (8%); one hundred sixty-eight (96%) treated with vitamin B12; 18/161 (11%) "
      "had taken vitamin B12 themselves before hospital without altering their consumption."),
    d("Table 1, rows 'Age in years', 'Unemployed', 'Motor deficiency', 'Gait disorder', 'Carboy'",
      "Gait disorder | 144/172 (84%)",
      "Table 1: mean age 23.1 (SD 4.7); men 96/178 (54%); unemployed 61/167 (37%); motor deficiency 127/177 (72%); "
      "sensory deficiency 175/178 (98%); gait disorder 144/172 (84%); carboy (large canister) use 91/127 (72%)."),
    d("Results, 6th paragraph",
      "Among the 20–25 years old individuals, the incidence of NI-myelopathy was 6.15",
      "Whole Greater Paris area: nitrous oxide myelopathy 0.75 [0.6; 0.91] against other myelitis 0.66 [0.41; 0.92]; "
      "nitrous oxide neuropathy 0.84 [0.67; 1.00] against Guillain–Barré syndrome 3.77 [3.17; 4.38] cases per 100,000 "
      "person-years. Aged 20 to 25: nitrous oxide myelopathy 6.15 [4.72; 8.24] against other myelitis 0.35 [0.02; 2.00]; "
      "nitrous oxide neuropathy 7.48 [5.59; 9.37] against Guillain–Barré 2.47 [0.64; 4.30], both significantly higher. "
      "Seine-Saint-Denis, aged 20 to 25: 16.64 [8.96; 24.33] and 20.34 [11.84; 28.84], significantly higher than the "
      "whole area."),
    d("Abstract, Results",
      "was two to three times higher in the most socially disadvantaged areas.",
      "The abstract gives the 2021 incidence in 20–25-year-olds (6.15 for myelopathy, 7.48 for neuropathy per 100,000) "
      "and says incidence was two to three times higher in the most socially disadvantaged areas; it peaked mid-2021."),
    d("Results, 4th and 5th paragraphs",
      "The unemployment rate was higher in cohort patients (61/167; 37%)",
      "Cases: 60/181 (33%) in Paris, 109/181 (61%) inner suburbs, 29/181 (6%) outer suburbs, as printed; 62/109 (57%) of "
      "cases outside Paris in Seine-Saint-Denis, the county with the highest incidence and the lowest average incomes; "
      "unemployment 37% against 8% in the area (p < 0.001); workers often had low-income jobs."),
    d("Discussion, 3rd and 6th paragraphs",
      "The main limitation of our study is that we compared incidence obtained from cases collection",
      "The authors call comparing incidence from case collection with incidence from an administrative database the "
      "main limitation, arguing the true gap could be larger since only severe cases were selected; a possible border "
      "effect, as cases are located by hospital; income comparisons are ecological, so no individual-level conclusions.",
      role="qualifies"),
    d("Discussion, 7th and 8th paragraphs",
      "Moreover, medical students did not manifest any severe neurological complications",
      "Medical students in the same area and period reported far smaller use and showed no severe neurological "
      "complications, which the authors read as pointing to a dose-dependent effect; they describe their cohort's use as "
      "characteristic of an addictive disorder; rates cover only severe cases, and since minor sensory symptoms are "
      "reported in some people who use nitrous oxide (second-hand), the overall rate is probably far higher.",
      role="qualifies"),
    d("Discussion, 9th paragraph",
      "coinciding with the introduction of N2O carboys on the market",
      "The study was restricted to the Greater Paris area (20% of the French population, 12.4 million inhabitants); the "
      "authors link the rise in use and complications, from around 2018, with large canisters (carboys) coming onto the "
      "market, and suggest COVID-19 and lockdown may have contributed in France.", role="qualifies"),
]

old_end = "Certainty: very low. Status: replicated."
new_n2o = (
    "A count of hospital cases in France shows such damage is no longer a rarity in some young adults (Dawudi et al., "
    "2024; Journal of Neurology; a retrospective study across hospitals, with no group of people exposed and not "
    "exposed; no funding or competing-interest statement in the text read). 78 of the 81 neurology and general internal "
    "medicine departments of the Greater Paris area (12.4 million people) reported every adult they had seen from 2018 "
    "to 2021 with severe spinal-cord or nerve disease from nitrous oxide and no other explanation: 181 people, mean age "
    "23.1, 107 (60%) aged 20 to 25, 95% with no earlier illness on record; 44 (25%) had spinal-cord disease, 66 (37%) "
    "nerve disease and 68 (38%) both. No case was detected before the end of 2019; cases rose sharply in 2020 and "
    "peaked in mid-2021. Among people aged 20 to 25, the yearly rate of spinal-cord disease from nitrous oxide was 6.15 "
    "per 100,000 (95% CI 4.72 to 8.24), against 0.35 (0.02 to 2.00) for spinal-cord inflammation from other causes, and "
    "of nerve disease from nitrous oxide 7.48 (5.59 to 9.37), against 2.47 (0.64 to 4.30) for Guillain–Barré syndrome, "
    "the commonest severe nerve disease; across the whole Greater Paris area the rates were similar (spinal cord: 0.75 "
    "against 0.66) or lower (nerves: 0.84 against 3.77), each under 1 per 100,000 a year. In Seine-Saint-Denis, the "
    "county with the lowest average incomes, the rates in 20-to-25-year-olds were 16.64 and 20.34 per 100,000, and the "
    "abstract puts rates in the most disadvantaged areas at two to three times higher; 37% of the patients were "
    "unemployed, against 8% in the region. The harm was serious: 72% had weakness and 84% trouble walking, 42 of 128 "
    "with data (33%) had a severe disability score (Rankin 4 or more), and of the 64 with news after a month only 5 (8%) "
    "had fully recovered; 168 (96%) were treated with vitamin B12, and 18 of 161 (11%) had taken B12 on their own before "
    "coming to hospital without changing their use of the gas. Most had used large gas canisters (91 of 127, 72%), whose "
    "arrival on the market around 2018 the authors link to the rise, and they describe their patients' use as "
    "characteristic of addiction; medical students in the same area, who reported far smaller use, showed no severe "
    "neurological complications, which the authors read as harm rising with amount. Limits named by the authors: the "
    "rates of the other diseases come from a health insurance sample from 2011 to 2019 while the nitrous oxide cases "
    "were collected by doctors, a comparison they call the main limitation; cases were placed where people were "
    "treated, not where they lived; the link with income compares areas, not people; and only severe cases seen in "
    "hospital were counted, so milder ones are not in these rates. One region and period. The paper's figures do not "
    "all fit: it collected cases from 2018 but detected none before the end of 2019; the same figure, 143 of 178 (80%), "
    "is given both for those admitted to hospital and for the cases in 2021; and its area counts (60, 109 and 29 of 181) "
    "add to more than 181 (editors' calculation), the last printed as 6%. ")

plain3 = (
    "Is nerve damage from laughing gas a rare freak event? Not any more for some young adults. Hospitals across the "
    "Greater Paris area counted every adult they treated for severe spinal-cord or nerve damage from nitrous oxide from "
    "2018 to 2021: 181 people, most aged 20 to 25. Cases soared from 2020 and peaked in 2021. Among 20-to-25-year-olds, "
    "spinal-cord damage from the gas was far more common than spinal-cord inflammation from other causes, and nerve "
    "damage from the gas about three times as common as Guillain–Barré syndrome, a similar nerve disease. Across all "
    "adults it was still rare, under 1 case in 100,000 a year of each kind. Rates were two to three times higher in the "
    "poorest areas. The harm was serious: a third of those with data were badly disabled, and of 64 followed for over a "
    "month only 5 had fully recovered. These are hospital counts from one region, compared with diseases counted another "
    "way and in earlier years, and some of the paper's figures do not fit together. Earlier evidence points the same "
    "way: a review of doctors' reports on 100 people found numbness or tingling in 80 and low vitamin B12 in 58 of 82 "
    "tested, and a second review found that most of 59 people followed after treatment, mostly with B12, got better, "
    "with no untreated group to compare. In online surveys people chose to join, 3 to 4 in 100 who had used the gas that "
    "year reported lasting numbness, more often the more they said they used in a session; no doctor checked, and no "
    "survey compared people who did not use it.")

patch = [{
    "claim": "cl_n2o_nerve_damage",
    "expect": {"version": "0.7.2"},
    "replace": [
        ["statement", old_end, new_n2o + old_end],
        ["population", "and answered the amount and symptom questions (median age 22; 69.3% of the 16,124 with a gender were men)",
         "and answered the amount and symptom questions (median age 22; 69.3% of the 16,124 with a gender were men); and "
         "all 181 adults treated in Greater Paris hospitals for severe nitrous oxide-related spinal-cord or nerve disease, "
         "2018 to 2021 (Dawudi et al., 2024; mean age 23.1; 107 aged 20 to 25)"],
        ["comparator", "with no group that did not use nitrous oxide",
         "with no group that did not use nitrous oxide; the Paris hospital count compares its rates with those of "
         "spinal-cord inflammation from other causes and of Guillain–Barré syndrome in a French health insurance sample "
         "(2011 to 2019), not with people who did not use the gas"],
        ["outcome", "lasting at least 2 weeks after last use (in 2014, in the arms or legs, lasting days or weeks), in the last 12 months",
         "lasting at least 2 weeks after last use (in 2014, in the arms or legs, lasting days or weeks), in the last 12 months; "
         "in the Paris hospital count, yearly rates of severe nitrous oxide-related spinal-cord and nerve disease per "
         "100,000, disability and recovery"],
        ["magnitude", "Self-reported, not clinically confirmed; no share among people who use nitrous oxide in general can be given.",
         "Self-reported, not clinically confirmed; no share among people who use nitrous oxide in general can be given. "
         "Dawudi et al. (2024), Greater Paris hospitals, 2018 to 2021, 181 severe cases, no unexposed group: per 100,000 "
         "a year, aged 20 to 25, nitrous oxide spinal-cord disease 6.15 (4.72 to 8.24) against other myelitis 0.35 (0.02 "
         "to 2.00), nitrous oxide nerve disease 7.48 (5.59 to 9.37) against Guillain–Barré 2.47 (0.64 to 4.30); all "
         "ages 0.75 against 0.66 and 0.84 against 3.77; Seine-Saint-Denis aged 20 to 25, 16.64 and 20.34. Disability "
         "score 4 or more 42 of 128 (33%); full recovery after a month 5 of 64 (8%). Comparison rates from another source "
         "and period (health insurance sample, 2011 to 2019)."],
        ["grade.reasoning", "The claim gives no advice on amounts or supplements.",
         "The claim gives no advice on amounts or supplements. Dawudi et al. (2024) add a count of every severe hospital "
         "case in one region of France, 2018 to 2021 (181 adults): it gives rates, not only cases, and shows that in "
         "people aged 20 to 25 severe nitrous oxide-related spinal-cord and nerve disease became more common than two "
         "similar diseases from other causes, with severe disability and little full recovery; it is independent of "
         "the case reports and surveys and points the same way. It does not change the rating: the comparison rates "
         "come from another source and earlier years, only severe hospital cases were counted, the link with income "
         "compares areas, not people, and some of its figures do not fit together; across all adults the rates stayed "
         "under 1 per 100,000 a year. Not used from it: the average amounts its patients used and the cartridge "
         "comparison (amounts), its call for prevention campaigns, and its reading of the patients' use as addiction "
         "beyond the authors' own words."],
    ],
    "set": {"plain": plain3},
    "evidence_add": ev3,
    "bump": "minor",
    "change": "Writer 1607 (v65, batch h35): adds the Greater Paris hospital count (Dawudi et al., 2024; 181 adults with severe nitrous oxide-related spinal-cord or nerve disease, 2018 to 2021; in people aged 20 to 25, rates above those of similar diseases from other causes; severe disability, little full recovery, higher rates in poorer areas; limits and the paper's inconsistent figures stated); 10 anchors; plain rewritten to lead with it; rating and status unchanged (very low, replicated).",
}]

# ---------------------------------------------------------------- slim cards
VER = lambda src: {"status": "first-pass", "first_pass_by": W, "first_pass_on": D, "source_read": src}
cards = {
    "alcohol/sc_gawrylowicz_2017.json": {
        "id": "sc_gawrylowicz_2017", "substance": "alcohol", "reference": "gawrylowicz_2017",
        "design": "human-laboratory",
        "design_detail": "Randomised between-groups laboratory experiment with a reverse placebo: alcohol expected, alcohol not expected, no alcohol; misinformation paradigm with next-day cued recall.",
        "can_establish": "Whether alcohol drunk after watching a filmed crime changes how often people repeat planted false details the next day, in this setting.",
        "cannot_establish": "Effects on real witnesses, at higher levels of alcohol, over longer delays, with other ways of giving misinformation, or of drinking before or during an event.",
        "sample": {"n_total": 83, "recruitment": "Students and staff of London South Bank University (60 women, 23 men, aged 18 to 58), screened as safe to drink; course credit or a small payment.",
                   "selection_effects": "Volunteers from one university; one did not return for the second session."},
        "exposure": {"measurement": "Lager with or without alcohol, poured out of sight; breath alcohol measured (average .065% in the two alcohol groups).",
                     "polysubstance": "Not reported."},
        "comparison": {"controls": "Alcohol-free lager, told alcohol-free (27); alcohol told alcohol (28); alcohol told alcohol-free (28).",
                       "unmeasured_premorbid": "Beliefs about the drink were not measured; randomisation method not described."},
        "outcomes": {"instruments": "10 cued-recall questions (five planted, five control items), confidence 0-100%, willingness to testify.",
                     "operationalization": "Proportions of correct, misled and incorrect answers; two coders on 20% of tests.",
                     "n_outcomes_tested": 4, "multiplicity_correction": "Bonferroni post-hoc tests."},
        "analysis": {"effect_sizes": "Misled answers on planted items: control .50 [.420, .587], alcohol .30 [.213, .380], reverse placebo .27 [.189, .353]; control vs alcohol p = .002, vs reverse placebo p = .001; correct answers p = .956 for condition.",
                     "preregistration": "unknown"},
        "interpretation_gap": {"results_show": "In this experiment, the two alcohol groups repeated fewer planted false details than the sober group; correct answers and confidence showed no significant difference.",
                               "claimed": "Alcohol can sometimes protect eyewitness memory against misleading post-event information (abstract; Discussion, 10th paragraph).",
                               "gap_assessment": "minor"},
        "replication": {"status": "not-attempted", "where_it_stands": "The authors describe it as the first study of this in an eyewitness misinformation paradigm; no other study read here for this answer."},
        "funding": {"funder": "Funding note names Glasgow Caledonian University.", "declared_conflicts": "No competing-interest statement in the text read."},
        "what_would_settle_it": "Larger, preregistered replications with blinded staff, measured beliefs about the drink, higher alcohol levels, longer delays and more realistic events.",
        "risk_of_bias": {"instrument": "RoB 2", "domains": [
            {"domain": "Randomisation process", "judgment": "some-concerns", "note": "Randomly assigned; method and concealment not described."},
            {"domain": "Deviations from intended interventions", "judgment": "some-concerns", "note": "Participants deceived as designed; whether staff knew the groups is not stated; beliefs not measured."},
            {"domain": "Missing outcome data", "judgment": "low", "note": "One of 83 lost."},
            {"domain": "Measurement of the outcome", "judgment": "low", "note": "Written answers coded against the film; two coders agreed closely."},
            {"domain": "Selection of the reported result", "judgment": "some-concerns", "note": "No registered protocol mentioned."}],
            "overall": "some-concerns",
            "reasoning": "A small randomised laboratory experiment with sound outcome coding; randomisation details, blinding of staff and a protocol are not reported."},
        "key_findings": [
            {"finding": "Control group gave more misled answers on planted items (.50) than alcohol (.30) and reverse placebo (.27) groups.", "page": "PMC HTML", "locator": "Results > Proportion of misled responses, 1st paragraph; Table 1"},
            {"finding": "No significant group difference in correct answers or confidence.", "page": "PMC HTML", "locator": "Results > Proportion correct responses; Confidence ratings, 1st paragraphs"},
            {"finding": "Control group more likely to say it would testify to a misled answer.", "page": "PMC HTML", "locator": "Results > Proportion testified responses, 1st paragraph"},
            {"finding": "Authors call the expectancy reading tentative; beliefs about the drink not measured; average blood alcohol fairly low.", "page": "PMC HTML", "locator": "Discussion, 3rd and 9th paragraphs"}],
        "reporting_issues": [
            {"issue": "Table 2's proportions of misled answers testified (.30, .50, .27) are the same as Table 1's misled answers on planted items, though they measure different things.", "page": "PMC HTML"},
            {"issue": "83 participants with one lost, but analyses report 79 error degrees of freedom (82 people) and fewer in some tests without saying why.", "page": "PMC HTML"}],
        "verification": VER(SG),
    },
    "methamphetamine/sc_koncsol_2026.json": {
        "id": "sc_koncsol_2026", "substance": "methamphetamine", "reference": "koncsol_2026",
        "design": "cross-sectional",
        "design_detail": "Descriptive laboratory analysis of samples brought to a community drug checking program (DART-MS for all, LC-MS/MS for a subset), by what people expected each sample to be.",
        "can_establish": "What was detected in samples brought to Drug Checking Los Angeles, 2023 to 2025, by expected drug.",
        "cannot_establish": "How common these findings are in the whole market, elsewhere or later; harm to any person; whether low-level findings were deliberate.",
        "sample": {"n_total": 2193, "recruitment": "Anonymous people using a drug checking program at four sites in Los Angeles County, February 2023 to December 2025.",
                   "selection_effects": "Convenience sample; people may bring samples more often after an adverse or unusual experience or when already using syringe services."},
        "exposure": {"measurement": "Expected drug by the person's own report (sold as, or expected to contain).",
                     "polysubstance": "Polysubstance use and storage asked where people chose to share it."},
        "comparison": {"controls": "None; counts by expected drug.",
                       "unmeasured_premorbid": "Not applicable; cross-contamination not fully separable from adulteration."},
        "outcomes": {"instruments": "DART-MS (library of nearly 1500 substances), LC-MS/MS quantitation panel for a subset.",
                     "operationalization": "Presence of compounds; methamphetamine share by mass, freebase converted to hydrochloride, values of 85% freebase or more set to 100%.",
                     "n_outcomes_tested": 2, "multiplicity_correction": "Not applicable (descriptive)."},
        "analysis": {"effect_sizes": "Expected methamphetamine: 387 of 432 (89.6%) nothing else detected; purity mean 78.2% (SD 24.0). Methamphetamine in 62 of 733 expected fentanyl (8.5%), 34 of 207 heroin (16.4%), 19 of 136 MDMA/MDA (14.0%), 19 of 27 amphetamine (70.4%); mean share 17.5% in 30 fentanyl, 15.2% in 9 heroin samples.",
                     "preregistration": "none"},
        "interpretation_gap": {"results_show": "In this program's samples, methamphetamine bought as such was mostly unadulterated but of uneven purity, and methamphetamine often appeared in samples expected to be other drugs.",
                               "claimed": "Methamphetamine is frequently used as an adulterant in other drugs; fentanyl is not a common adulterant in Los Angeles methamphetamine (Discussion; Conclusion).",
                               "gap_assessment": "minor"},
        "replication": {"status": "not-attempted", "where_it_stands": "No other study read here for this answer; the authors cite seizure data with higher purity (second-hand)."},
        "funding": {"funder": "US Centers for Disease Control and Prevention (Overdose Data to Action: LOCAL), National Institutes of Health, James B. Pendleton Charitable Trust; funders had no role.",
                    "declared_conflicts": "The authors declare no competing interests."},
        "what_would_settle_it": "Repeated, representative sampling of street drugs in several cities, with full quantitation and records separating contamination from deliberate adding.",
        "risk_of_bias": {"instrument": "editors-qualitative", "domains": [
            {"domain": "Selection", "judgment": "high", "note": "Convenience sample of samples people chose to bring."},
            {"domain": "Measurement", "judgment": "some-concerns", "note": "Expected drug self-reported; DART-MS misses some fillers and by-products; subset quantified."},
            {"domain": "Reporting", "judgment": "some-concerns", "note": "Purity 72% in highlights vs 78.2%; 172 vs 145 quantified samples; standard deviations swapped between text and Table 3."}],
            "overall": "high",
            "reasoning": "Good laboratory methods on a self-selected sample; the findings describe this program's samples, not the market."},
        "key_findings": [
            {"finding": "387 of 432 (89.6%) samples expected to be methamphetamine had no other compound detected; fentanyl in 7 (1.6%).", "page": "PMC HTML", "locator": "Results > Co-prevalent compounds in methamphetamine, 1st paragraph; Table 1"},
            {"finding": "Mean purity 78.2% (SD 24.0), from below quantitation to virtually pure.", "page": "PMC HTML", "locator": "Results > Purity of methamphetamine, 1st paragraph"},
            {"finding": "Methamphetamine in 8.5% of expected fentanyl, 16.4% heroin, 14.0% MDMA/MDA, 70.4% amphetamine samples.", "page": "PMC HTML", "locator": "Results > Methamphetamine’s role as an adulterant, 1st paragraph; Table 2"},
            {"finding": "Mean methamphetamine 17.5% by mass in 30 fentanyl and 15.2% in 9 heroin samples; one heroin powder 81% methamphetamine, 7% heroin.", "page": "PMC HTML", "locator": "Results > role as an adulterant, 2nd paragraph; Table 3; Discussion, 5th paragraph"},
            {"finding": "Convenience sample, self-reported expectations, cross-contamination not fully separable, fillers such as lactose or starches not detected.", "page": "PMC HTML", "locator": "Discussion > Limitations, 1st and 2nd paragraphs"}],
        "reporting_issues": [
            {"issue": "Highlights give mean purity 72% (SD 24%); abstract, results and Table 3 give 78.2%.", "page": "PMC HTML"},
            {"issue": "Quantified samples expected to be methamphetamine: n = 172 in the results text, N = 145 in Table 3.", "page": "PMC HTML"},
            {"issue": "Results text gives SD 33.0% for heroin and 27.0% for fentanyl; Table 3 gives 33.0 for fentanyl and 27.0 for heroin.", "page": "PMC HTML"}],
        "verification": VER(SK),
    },
    "nitrous-oxide/sc_dawudi_2024.json": {
        "id": "sc_dawudi_2024", "substance": "nitrous-oxide", "reference": "dawudi_2024",
        "design": "retrospective-cohort",
        "design_detail": "Retrospective multicentre collection of all adults with severe nitrous oxide-induced myelopathy or neuropathy in Greater Paris neurology and internal medicine departments, 2018 to 2021, with incidence compared against myelitis and Guillain–Barré syndrome from a national health insurance sample (2011 to 2019).",
        "can_establish": "How many severe nitrous oxide-related neurological cases reached Greater Paris hospitals in 2018 to 2021, their features, and rough rates by age and area.",
        "cannot_establish": "The risk for people who use nitrous oxide (no count of people exposed); milder cases; individual-level links with income; a precise comparison with other diseases counted differently.",
        "sample": {"n_total": 181, "recruitment": "Cases reported by 78 of 81 neurology and general internal medicine units contacted (96%).",
                   "selection_effects": "Severe hospital cases only; located by hospital, not home; case collection relies on doctors' recall."},
        "exposure": {"measurement": "Nitrous oxide use as recorded by the referring physician on a standardised form.",
                     "polysubstance": "Smoking 59%, cannabis 24%, frequent alcohol 15% (Table 1)."},
        "comparison": {"controls": "Myelitis and Guillain–Barré syndrome rates from the French health insurance general sample (EGB), 2011 to 2019.",
                       "unmeasured_premorbid": "Comparison rates from another source and period; ecological income comparisons."},
        "outcomes": {"instruments": "Standardised data grid (clinical, MRI, electromyography, laboratory, follow-up); ICD-10 codes for comparison diseases.",
                     "operationalization": "Incidence per 100,000 person-years with 95% binomial intervals; non-overlapping intervals taken as significant.",
                     "n_outcomes_tested": 4, "multiplicity_correction": "None."},
        "analysis": {"effect_sizes": "Aged 20 to 25: NI-myelopathy 6.15 [4.72; 8.24] vs myelitis 0.35 [0.02; 2.00]; NI-neuropathy 7.48 [5.59; 9.37] vs GBS 2.47 [0.64; 4.30]; all ages 0.75 vs 0.66 and 0.84 vs 3.77 per 100,000 person-years.",
                     "preregistration": "none"},
        "interpretation_gap": {"results_show": "In people aged 20 to 25 in Greater Paris, severe nitrous oxide-related neurological disease reached rates above those of similar diseases measured differently; across all adults rates stayed under 1 per 100,000.",
                               "claimed": "The rise in recreational use has led to a rise in severe disorders, particularly in young adults with low socioeconomic status, for whom they strongly outweigh similar disorders (abstract).",
                               "gap_assessment": "minor"},
        "replication": {"status": "not-attempted", "where_it_stands": "Earlier evidence is case reports and surveys (other answers' sources); no other incidence study read here."},
        "funding": {"funder": "Not stated in the text read.", "declared_conflicts": "Not stated in the text read."},
        "what_would_settle_it": "Population-based surveillance with a dedicated diagnosis code, counts of people who use nitrous oxide, and comparison rates measured the same way and in the same years.",
        "risk_of_bias": {"instrument": "editors-qualitative", "domains": [
            {"domain": "Selection", "judgment": "some-concerns", "note": "Near-complete participation of units; severe hospital cases only."},
            {"domain": "Comparison", "judgment": "high", "note": "Comparison rates from a different source and period."},
            {"domain": "Reporting", "judgment": "some-concerns", "note": "Inconsistent counts (see reporting issues)."}],
            "overall": "high",
            "reasoning": "A useful regional case count; the comparison with other diseases and the area-level income link are weak by design."},
        "key_findings": [
            {"finding": "181 adults; 60% aged 20 to 25; none detected before end 2019, peak 2021.", "page": "PMC HTML", "locator": "Results, 1st and 2nd paragraphs"},
            {"finding": "Aged 20 to 25: NI-myelopathy 6.15 vs myelitis 0.35, NI-neuropathy 7.48 vs GBS 2.47 per 100,000 person-years; all ages 0.75 vs 0.66, 0.84 vs 3.77.", "page": "PMC HTML", "locator": "Results, 6th paragraph"},
            {"finding": "Rankin 4 or more in 42/128 (33%); full recovery in 5/64 (8%) after a month.", "page": "PMC HTML", "locator": "Results, 2nd paragraph"},
            {"finding": "Unemployment 37% vs 8%; highest incidence in Seine-Saint-Denis, lowest incomes; two to three times higher in most disadvantaged areas.", "page": "PMC HTML", "locator": "Results, 5th paragraph; Abstract"},
            {"finding": "Main limitation: incidence from case collection compared with an administrative database; border effect; ecological income data.", "page": "PMC HTML", "locator": "Discussion, 3rd and 6th paragraphs"}],
        "reporting_issues": [
            {"issue": "Cases collected from 2018, but none detected before the end of 2019.", "page": "PMC HTML"},
            {"issue": "143/178 (80%) is given both as those hospitalized and as the cases in 2021.", "page": "PMC HTML"},
            {"issue": "Area counts 60, 109 and 29 of 181 sum to 198; 29/181 printed as 6%.", "page": "PMC HTML"}],
        "verification": VER(SD),
    },
}

# ---------------------------------------------------------------- lines and cards
simple = {"claims": {
    "cl_alc_witness_misinformation": {
        "q": "Does a drink after seeing a crime make you a worse witness?",
        "ways": ["Does drinking after witnessing a crime mess up your memory of it?",
                 "Are witnesses who had a drink afterwards easier to mislead?",
                 "Can alcohol after an event protect your memory of it?"],
        "topic": "Myths and facts", "myth_section": "m-everyday",
        "pages": ["alcohol"],
        "short": "Not in this experiment: next day, people given alcohol after watching a filmed crime repeated about 3 in 10 planted false details; sober people, 5 in 10.",
        "but": "One small lab study with a moderate drink and a video, not a real crime; drinking while seeing an event is linked with worse memory, and drinkers recalled no more of what happened.",
        "how": [
            "83 London students and staff were randomly given alcohol, alcohol they were told was alcohol-free, or alcohol-free beer, then read an account with false details.",
            "Both alcohol groups did equally well, so the authors think alcohol itself, not expecting it, shielded the memory; they call this tentative.",
            "Sober people were also more ready to swear in court to a false detail.",
            "Correct answers and how confident people felt showed no significant difference between the groups."],
        "how_src": [["gawrylowicz_2017"], ["gawrylowicz_2017"], ["gawrylowicz_2017"], ["gawrylowicz_2017"]],
        "rate": "Very low: one small randomised experiment, with a filmed crime, a moderate amount of alcohol and a test the next day; real witnesses often drink more, as the authors note.",
    },
    "cl_meth_street_purity": {
        "q": "Is street meth cut with all sorts of other stuff?",
        "ways": ["Is meth usually mixed with other drugs?", "How pure is street meth?", "Is there fentanyl in meth?"],
        "topic": "Myths and facts", "myth_section": "m-stimulants",
        "pages": ["methamphetamine", "fentanyl-and-analogues", "heroin", "mdma", "drug-checking"],
        "short": "Mostly not, in Los Angeles drug checking: about 9 in 10 samples bought as meth held nothing else detected. The surprise: meth turned up in other drugs.",
        "but": "These are samples people chose to bring, in one city, and the tests cannot see some fillers, such as lactose or starches, so 'nothing else detected' is not proof.",
        "how": [
            "Purity varied hugely: samples bought as meth averaged about 78% meth by weight, from under 1% to nearly pure.",
            "Meth was found in 62 of 733 samples bought as fentanyl, 34 of 207 bought as heroin and 19 of 136 bought as MDMA or MDA.",
            "Often it was far more than a trace: on average about 15 to 18% of the weight in measured fentanyl and heroin samples; one 'heroin' was 81% meth.",
            "Fentanyl was found in 7 of 432 meth samples, at very low levels where measured; the authors write that even traces risk a deadly overdose for people without opioid tolerance."],
        "how_src": [["koncsol_2026"], ["koncsol_2026"], ["koncsol_2026"], ["koncsol_2026"]],
        "rate": "Very low: one city's drug checking samples, brought by people who chose to come, with what each sample should be resting on their word; some of the paper's figures disagree.",
    },
    "cl_n2o_nerve_damage": {
        "q": "Is nerve damage from laughing gas a rare freak event?",
        "ways": ["Is nerve damage from nitrous oxide really that rare?",
                 "Can laughing gas damage your nerves?",
                 "How common is spinal cord damage from laughing gas?"],
        "topic": "Myths and facts", "myth_section": "m-everyday",
        "pages": ["nitrous-oxide"],
        "short": "Not for young adults around Paris: in 2021, gas-linked spinal-cord and nerve damage hit 20-to-25-year-olds more often than similar diseases from other causes.",
        "but": "These are hospital counts from one region, compared with diseases counted another way in earlier years; across all adults, each kind stayed under 1 case in 100,000 a year.",
        "how": [
            "181 adults were treated in Greater Paris hospitals from 2018 to 2021 for severe spinal-cord or nerve damage from the gas; cases soared from 2020 and peaked in 2021.",
            "The harm was serious: a third of those with data were badly disabled, and of 64 followed for over a month only 5 had fully recovered.",
            "Rates were two to three times higher in the poorest areas, and 37 in 100 patients were unemployed, against 8 in 100 in the region.",
            "Earlier doctors' reports found numbness or tingling in 80 of 100 people and low vitamin B12 in 58 of 82 tested; in online surveys, 3 to 4 in 100 people who had used it that year reported lasting numbness, unchecked by a doctor."],
        "how_src": [["dawudi_2024"], ["dawudi_2024"], ["dawudi_2024"], ["oussalah_2019", "kaar_2016", "winstock_2020"]],
        "rate": "Very low: hospital counts from one region, plus doctors' case reports and online surveys. None compares people who used the gas with people who did not.",
    },
}, "tf": {
    "alcohol": [
        {"claim": "cl_alc_witness_misinformation",
         "statement": "In a lab experiment, people who drank alcohol after watching a filmed crime were less likely to repeat false details planted afterwards.",
         "answer": True,
         "why": "About 3 in 10 planted details against 5 in 10 for sober people, in 83 students and staff. It is one small study with a video, not a real crime."},
        {"claim": "cl_alc_witness_misinformation",
         "statement": "In a lab experiment, drinking alcohol after watching a filmed crime helped people remember more of what really happened.",
         "answer": False,
         "why": "Correct answers showed no significant difference between the groups; the drinkers only repeated fewer planted false details. Drinking while seeing an event is linked with worse memory."}],
    "methamphetamine": [
        {"claim": "cl_meth_street_purity",
         "statement": "In Los Angeles drug checking, about 9 in 10 samples bought as meth held no other drug the tests detected.",
         "answer": True,
         "why": "387 of 432 samples, 2023 to 2025. The tests cannot see some fillers, and the samples came from people who chose to bring them."},
        {"claim": "cl_meth_street_purity",
         "statement": "Samples bought as meth at a Los Angeles drug checking program were all close to pure.",
         "answer": False,
         "why": "They averaged about 78% meth by weight, from under 1% to nearly pure."}],
    "fentanyl-and-analogues": [
        {"claim": "cl_meth_street_purity",
         "statement": "In Los Angeles drug checking, some samples bought as fentanyl turned out to contain meth.",
         "answer": True,
         "why": "62 of 733 samples, 2023 to 2025. Where measured, meth was often far more than a trace."},
        {"claim": "cl_meth_street_purity",
         "statement": "Los Angeles drug checking found fentanyl in most samples bought as meth.",
         "answer": False,
         "why": "Fentanyl was found in 7 of 432, at very low levels where measured. The authors write that even traces risk a deadly overdose for people without opioid tolerance."}],
    "heroin": [
        {"claim": "cl_meth_street_purity",
         "statement": "In Los Angeles drug checking, about 1 in 6 samples bought as heroin contained meth.",
         "answer": True,
         "why": "34 of 207 samples, 2023 to 2025. One sample bought as heroin was 81% meth."},
        {"claim": "cl_meth_street_purity",
         "statement": "Meth found in heroin samples at a Los Angeles drug checking program was always just a trace.",
         "answer": False,
         "why": "In measured fentanyl and heroin samples, meth made up on average about 15 to 18% of the weight. One 'heroin' was 81% meth."}],
    "mdma": [
        {"claim": "cl_meth_street_purity",
         "statement": "In Los Angeles drug checking, some samples bought as MDMA or MDA contained meth.",
         "answer": True,
         "why": "19 of 136 samples, 2023 to 2025. The samples came from people who chose to bring them."},
        {"claim": "cl_meth_street_purity",
         "statement": "At a Los Angeles drug checking program, meth turned up only in samples bought as meth.",
         "answer": False,
         "why": "It also turned up in samples bought as MDMA or MDA (19 of 136), fentanyl and heroin."}],
    "drug-checking": [
        {"claim": "cl_meth_street_purity",
         "statement": "Drug checking in Los Angeles found meth in samples people had bought as other drugs, such as fentanyl or heroin.",
         "answer": True,
         "why": "62 of 733 bought as fentanyl and 34 of 207 bought as heroin, 2023 to 2025. The samples came from people who chose to bring them."},
        {"claim": "cl_meth_street_purity",
         "statement": "In Los Angeles drug checking, 'nothing else detected' in a meth sample proved it held nothing else.",
         "answer": False,
         "why": "The tests cannot see some fillers, such as lactose or starches. So a sample can hold more than the tests show."}],
    "nitrous-oxide": [
        {"claim": "cl_n2o_nerve_damage",
         "statement": "Around Paris in 2021, nerve damage linked to laughing gas hit 20-to-25-year-olds more often than a similar nerve disease with other causes.",
         "answer": True,
         "why": "Severe gas-linked spinal-cord and nerve damage was more common in this age group than similar diseases from other causes. Across all adults, each kind stayed under 1 case in 100,000 a year."},
        {"claim": "cl_n2o_nerve_damage",
         "statement": "Most people treated in Paris hospitals for severe nerve damage from laughing gas had fully recovered a month later.",
         "answer": False,
         "why": "Of 64 followed for over a month, only 5 had fully recovered. A third of those with data were badly disabled."}],
}}


def dump(path, obj):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


dump("data/claims/_incoming/v65_w1607.json", [c1, c2])
dump("data/claims/_incoming/patch_v65_w1607.json", patch)
for rel, card in cards.items():
    dump(f"data/study-cards/_incoming/{rel}", card)
dump("data/verification/v65/h35/w1607_simple.json", simple)
print("written")
