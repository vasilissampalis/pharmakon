#!/usr/bin/env python3
"""Writer 1708, batch h37: builds the three new answers, their slim cards, plain lines and myth-or-fact cards.
Run from the repository root: python3 -I data/verification/v65/h37/w1708_make.py
Every `locate` is checked here against the paper's PMC text before anything is written."""
import json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[4]
TXT = pathlib.Path("/home/claude/v65-scratch/h37/text")
N, DAY, BATCH = 1708, "2026-12-18", "h37"
BY = f"AI reader {N} (v65 writer)"
H = lambda s: s.replace("-", "\u2010")  # Wiley's text uses U+2010 hyphens

def anchor(ref, locator, locate, extracted, role="supports", quote=None):
    t = (TXT / ref / "pmc.txt").read_text(encoding="utf-8")
    if locate not in t:
        sys.exit(f"locate not found in {ref}: {locate}")
    if not 6 <= len(locate.split()) <= 15:
        sys.exit(f"locate length {len(locate.split())} in {ref}: {locate}")
    if quote and quote not in t:
        sys.exit(f"quote not found in {ref}: {quote}")
    a = {"reference": ref, "study_card": f"sc_{ref}", "page": "PMC HTML", "locator": locator, "locate": locate}
    if quote: a["quote"] = quote
    a.update({"extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": f"{BY}, from the PMC full text",
              "located_on": DAY, "source_read": SRC[ref]})
    return a

SRC = {"pelham_2022": "PMC full text PMC9443328 (author manuscript; title, abstract, body, notes; tables and figures not in the text)",
       "ashford_2018": "PMC full text PMC6330014 (author manuscript; title, abstract, body, notes; tables not in the text)",
       "vaccaro_2025": "PMC full text PMC12401647 (title, abstracts, body, Tables 1 to 3, notes)"}

def grade(start, dom, cert, reasoning):
    d = {k: {"levels": v[0], "note": v[1]} for k, v in dom.items()}
    for k in ("large_effect", "dose_response", "plausible_confounding"): d[k] = {"levels": 0}
    return {"starting_level": start, "domains": d, "certainty": cert, "reasoning": reasoning}

def claim(**k):
    c = {"id": k["id"], "substance": k["substance"], "section": k["section"], "statement": k["statement"], "plain": k["plain"],
         "population": k["population"], "exposure": k["exposure"], "comparator": k["comparator"], "outcome": k["outcome"],
         "relation": k["relation"], "magnitude": k["magnitude"], "evidence": k["evidence"], "grade": k["grade"],
         "status": "single-study", "verification": {"status": "draft", "drafted_by": BY, "drafted_on": DAY},
         "version": "0.1.0",
         "changelog": [{"version": "0.1.0", "date": DAY, "change": f"New draft answer by {BY}, batch {BATCH} (round papers-2026-12-18j, myth: {k['myth']}), from the PMC full text of {k['ref']}; staged in data/claims/_incoming/v65_w{N}.json."}]}
    return c

# ---------------------------------------------------------------- Myth 1: ADHD medicine and learning (pelham_2022)
P = "pelham_2022"
ev1 = [
 anchor(P, "Method > Participants, 1st and 2nd paragraphs",
   "Participants were 173 children (77% male, 86% Hispanic, 10% African-American) with ADHD",
   "173 children aged 7 to 12 years (mean 9.2) with ADHD (77% boys, 86% Hispanic, 10% African-American), attending an eight-week therapeutic summer camp (Summer Treatment Program for ADHD) in 2014, 2015 or 2016, diagnoses confirmed by two clinicians; all camp attendees were in a larger clinical trial (MH099030) of tolerance to methylphenidate, and this protocol took the children old enough to do the academic tasks.",
   "qualifies"),
 anchor(P, "Method > Experimental Design, 1st paragraph; Method > Stimulant Medication, 1st paragraph; Results, 1st paragraph",
   "Children were randomized to take OROS-MPH each morning (including weekends) during either the first",
   "Triple-masked AB/BA crossover: two phases of daily 25-minute targeted instruction, each lasting 12 days over three weeks; each child took long-acting methylphenidate (OROS-MPH, Concerta) every morning during one phase and placebo during the other, with five days between phases. The amount was set for each child in a masked titration just before (80% of children were assigned the lowest of the three amounts tried). Children, families, teachers, teaching assistants and outcome scorers were masked; the pill was taken on 99% of days.",
   "qualifies"),
 anchor(P, "Method > Dependent Measures > Tests of vocabulary and subject-area knowledge, 1st paragraph; Method > Academic Instruction, 1st paragraph",
   "Tests of subject-area content knowledge consisted of 12 multiple-choice items",
   "Learning was measured by tests at the start and end of each three-week phase on the material taught in that phase (distinct in each phase): 20 multiple-choice vocabulary items and 12 on the science or social studies unit, read aloud by the teacher. Daily teaching came from a credentialed teacher and a teaching assistant in a real school classroom of 10 to 14 children, taught in small groups.",
   "qualifies"),
 anchor(P, "Results > Scores on Tests of Subject-Area Content, 1st paragraph",
   "Children\u2019s increases in subject-area content knowledge from pre-test to post-test did not differ",
   "Science and social studies scores rose from a marginal mean of 4.8 at pre-test to 6.6 at post-test (d = 0.80, 95% CI 0.68 to 0.91); the medication-by-time interaction, the test of learning, was not statistically significant (p = .73) and negligible in magnitude; the main effect of medication was not significant (p = .15)."),
 anchor(P, "Results > Scores on Tests of Vocabulary, 1st paragraph",
   "Children\u2019s increases in vocabulary content knowledge from pre-test to post-test did not differ",
   "Vocabulary scores rose from a marginal mean of 8.4 at pre-test to 14.7 at post-test (d = 2.00, 95% CI 1.87 to 2.14); the medication-by-time interaction was not significant (p = .75) and negligible in magnitude; scores were higher overall on methylphenidate than on placebo (11.9 against 11.3; d = 0.19, 95% CI 0.05 to 0.32; p = .007)."),
 anchor(P, "Discussion, 3rd and 4th paragraphs; Discussion > Clinical Implications, 2nd paragraph",
   "children answered 0.2 more subject-area content questions correctly (out of 12 possible)",
   "On methylphenidate children scored slightly higher at both pre-test and post-test: 0.2 more of 12 subject-area questions (d = 0.09, p = .15, not significant) and 0.6 more of 20 vocabulary questions (d = 0.19, p = .007), 1.7 and 3.0 percentage points; the authors call both small, present from the first day of taking it, and not an increase in knowledge of the material.",
   "qualifies"),
 anchor(P, "Results > Academic Seatwork Productivity and Classroom Behavior, 1st paragraph",
   "Children committed 53% fewer rule violations per hour when taking OROS-MPH",
   "Large, significant (p < .001) effects of medication on every single day of instruction, test days included: 37% more arithmetic problems per minute (marginal means 6.7 against 5.0) and 53% fewer classroom rule violations per hour (1.9 against 3.9) on methylphenidate than on placebo."),
 anchor(P, "Discussion > Strengths and Limitations, 2nd paragraph; Discussion > Future Directions, 1st and 3rd paragraphs",
   "the mean dosage of OROS-MPH may be small relative to current prescribing practices",
   "The authors' limits: the amounts may be small relative to current prescribing (though they gave large effects on productivity and behaviour); teaching was in small groups with behaviour management, and medicine might act differently with whole-class teaching or little behavioural support; sensitivity analyses found no variation by amount, group size or classroom disruption; a single study of 173 mostly Hispanic children in a specialised summer research classroom needs replication in ordinary classrooms over a full school year; results may differ for teenagers, who learn more by studying at home.",
   "qualifies"),
 anchor(P, "Conclusion, 1st paragraph; Discussion, 2nd paragraph; Introduction, 6th and 7th paragraphs",
   "Stimulant medication had no detectable impact on how much children with ADHD learned",
   "The authors conclude that medication had no detectable impact on learning from three kinds of academic units, inconsistent with a belief held by many physicians, parents and teachers; they call it preliminary evidence and the first study of its kind, consistent with the two earlier randomized studies (Molina et al., 2009, the MTA follow-up; Tamm et al., 2017) that found no long-term academic benefit, as the paper describes them.",
   "qualifies"),
]
c1 = claim(id="cl_mph_school_learning", substance="methylphenidate", section=12, myth="Do ADHD medicines help children learn more at school?", ref=P,
 statement=("In one triple-masked randomized crossover trial (Pelham et al., 2022), 173 children aged 7 to 12 with ADHD (77% boys, 86% Hispanic, "
  "10% African-American) at an eight-week therapeutic summer camp in 2014 to 2016 were taught two three-week units of science or social studies "
  "and vocabulary, 25 minutes a day each, in small groups by a credentialed teacher and a teaching assistant in a school classroom; each child took long-acting methylphenidate "
  "(OROS-MPH, Concerta) every morning during one unit and a dummy pill during the other, and neither the children, their families, the teachers nor "
  "the scorers knew which. Children learned the same amount either way: their test scores rose over each unit (science and social studies from 4.8 "
  "to 6.6 of 12 on average; vocabulary from 8.4 to 14.7 of 20), and the rise did not differ between the medicine and the dummy pill (p = .73 and "
  ".75; the authors call the difference negligible, and its size with an interval is not given in the text). On the medicine, the same children "
  "did 37% more arithmetic problems a minute and broke 53% fewer classroom rules an hour, on every day of teaching. They also scored slightly higher "
  "on test days themselves, already before the teaching (0.6 more of 20 vocabulary questions, d = 0.19, significant; 0.2 more of 12 subject "
  "questions, not significant), which the authors read as an effect of being on the medicine while tested, not of learning more. "
  "Limits: one study at one specialised summer research classroom, with short units, small groups and behaviour management in place; the authors "
  "say the medicine might act differently with whole-class teaching or little behavioural support, that most children took the lowest of the "
  "amounts tried, which may be small against current prescribing (no variation by amount was found), that teenagers, who learn more by studying at "
  "home, might differ, and that it needs repeating in ordinary classrooms over a whole school year. The trial sat inside a larger trial of tolerance "
  "to methylphenidate. The paper does not report side effects. It does not show the medicine is useless: behaviour and work done improved "
  "clearly. The authors call it preliminary evidence, in line with two earlier randomized studies that found no long-term benefit on school "
  "achievement (as this paper describes them, second-hand). One author declared funding from and advisory roles with drug companies. "
  "Certainty: low. Status: single study."),
 plain=("Do ADHD medicines help children learn more at school? In one careful trial, 173 children aged 7 to 12 with ADHD at a summer camp were "
  "taught science, social studies and new words in two three-week blocks. Each child took methylphenidate (Concerta) during one block and a dummy "
  "pill during the other, and nobody knew which was which. On the medicine, children got much more work done and broke about half as many class "
  "rules, every day. Yet they learned the same amount either way: their test scores went up just as much over each block. On the medicine they "
  "scored a little higher on the test days themselves, even before any teaching, which the authors put down to being on the medicine while "
  "tested, not to learning more. This was one summer camp with short lessons in small groups, mostly with Hispanic children; it has to be "
  "repeated in ordinary classrooms over a whole school year, and teenagers might differ."),
 population="173 children aged 7 to 12 with ADHD (77% boys, 86% Hispanic, 10% African-American) attending an eight-week therapeutic summer camp (Summer Treatment Program) in 2014, 2015 or 2016, taught in small groups in a school classroom",
 exposure="Long-acting methylphenidate (OROS-MPH, Concerta) every morning throughout one three-week teaching unit, the amount set for each child in a masked titration beforehand (study condition)",
 comparator="A dummy pill (placebo) every morning throughout the other three-week unit, in the same children (randomized AB/BA order, triple-masked)",
 outcome="Learning: the rise from start to end of each unit in test scores on the vocabulary and the science or social studies taught; also arithmetic seatwork done and classroom rule violations each day, and test scores on test days",
 relation="does-not-detectably-change",
 magnitude=("Learning (medication by time interaction): subject-area p = .73, vocabulary p = .75, both described as negligible in magnitude (no "
  "estimate or interval in the text). Gains over a unit, both phases: subject-area 4.8 to 6.6 of 12 (d 0.80, 0.68 to 0.91); vocabulary 8.4 to 14.7 "
  "of 20 (d 2.00, 1.87 to 2.14). Test-day effect of being on the medicine: vocabulary 11.9 against 11.3 (d 0.19, 0.05 to 0.32; p = .007; 0.6 of 20, "
  "3.0 percentage points); subject-area 0.2 of 12 (d 0.09, p = .15; 1.7 percentage points). Seatwork: 6.7 against 5.0 arithmetic problems a minute "
  "(37% more); rule violations 1.9 against 3.9 an hour (53% fewer); p < .001."),
 evidence=ev1,
 grade=grade("high", {
   "risk_of_bias": (0, "Triple-masked, randomized order, pills taken on 99% of days, no missing test scores; tests for carry-over were not significant and a first-phase-only analysis gave the same pattern (as the authors report; supplement not read). The learning protocol was embedded in a larger trial of tolerance to methylphenidate."),
   "inconsistency": (0, "One study; the authors describe the two earlier randomized studies as also finding no long-term academic benefit (second-hand)."),
   "indirectness": (1, "One specialised summer research classroom, three-week units taught in small groups with behaviour management, mostly Hispanic children aged 7 to 12, and mostly the lowest amount tried: the authors name whole-class teaching, ordinary schools, full school years, larger amounts and teenagers as open questions."),
   "imprecision": (1, "The no-difference result for learning rests on interaction tests (p = .73 and .75) whose size and interval are not given in the text (in Table 3 and the supplement, not read); 173 children in a within-person design make a large difference unlikely, but how small a difference the trial could exclude is not shown."),
   "publication_bias": (0, "Not assessable for one trial; a null result was published."),
  }, "low",
  "A randomized, triple-masked crossover trial starts high. Down one for indirectness (one summer research classroom, short units, small groups, mostly the lowest amount, children not teenagers) and one for imprecision (the learning difference is reported only as non-significant and negligible, without an interval in the text): low. The claim is worded as no detectable change in learning over three-week units, not as no effect at all, and it states the clear gains in work done and behaviour beside it."),
)

# ---------------------------------------------------------------- Myth 2: the word 'addict' (ashford_2018)
A = "ashford_2018"
ev2 = [
 anchor(A, "Methods > Participants, 1st paragraph; Methods > Procedure, 1st paragraph",
   "Participants were mostly female (75.8%), white (88.8%), and had a mean age of 43.18 years",
   "1,288 adults enrolled from ResearchMatch, a national health volunteer registry supported by the US National Institutes of Health (a first email went to 98,000 random volunteers of the registry): 75.8% women, 88.8% white, mean age 43.18 years, 40.5% with post-graduate degrees, 64.1% with household income over $50,000; 1126 completed every part and 162 all but the story task.",
   "qualifies"),
 anchor(A, "Methods > Procedure, 1st paragraph; Methods > Measures > Vignettes, 2nd paragraph; Methods > Measures > GNAT, 1st to 3rd paragraphs",
   "Participants that consented to participate in the study were sequentially placed into 7 groups",
   "Participants were placed one after another into 7 groups, one per pair of terms; each did a Go/No-Go Association Task (GNAT: classifying terms with 'good' or 'bad' under time limits, scored as d', a higher d' meaning a stronger automatic association) and, assigned at random, read one of three stories about the same woman: a control with no substance-use words, one with the hypothesized stigmatizing term, and one with the alternative term. Test blocks with a d' of 0 or below were removed (fewer than 8% of participants excluded).",
   "qualifies"),
 anchor(A, "Results > Implicit associations, 3rd paragraph",
   "\u201caddict\u201d + bad (d\u2019 =2.395) was the strongest association",
   "In the 'addict' group, 'addict' + bad, d' 2.395, was the strongest association and significantly different from 'addict' + good (1.584, p < 0.001), 'person with a substance use disorder' + good (1.584, p < 0.001) and 'person with a substance use disorder' + bad (2.069, p = 0.001)."),
 anchor(A, "Results > Implicit associations, 2nd, 4th and 6th paragraphs",
   "\u201calcoholic\u201d + bad (d\u2019 =2.436) was the strongest association",
   "The same pattern for three other labels: 'substance abuser' + bad 2.169 against 'person with a substance use disorder' + bad 1.862 (p = 0.007); 'alcoholic' + bad 2.436 against 'person with an alcohol use disorder' + bad 2.031 (p < 0.001); 'opioid addict' + bad 2.413 against 'person with an opioid use disorder' + bad 2.218 (p = 0.010); each label + bad was its group's strongest association."),
 anchor(A, "Results > Implicit associations, 5th, 7th and 8th paragraphs",
   "\u201crecurrence of use\u201d + good, though not the strongest association overall, was significantly different",
   "'Relapse' + bad (1.940) and 'recurrence of use' + bad (2.016) were the strongest associations and did not differ (p = 0.833); 'recurrence of use' + good (1.426) was significantly above 'relapse' + good (0.900, p < 0.001). 'Pharmacotherapy' + good (1.990) was its group's strongest association, above 'medication-assisted treatment' + good (1.701, p < 0.001). 'Medication-assisted recovery' + good (1.413) was its group's strongest, and 'long-term recovery' + good (1.264) was above 'long-term recovery' + bad (1.024)."),
 anchor(A, "Discussion > Future directions, 1st paragraph; Discussion, 4th paragraph",
   "the remaining positive terms were simply less negative",
   "The authors note that two of the alternative terms were overtly positive while the remaining positive terms were simply less negative; 'medication-assisted treatment' was not associated more with the positive than with the negative.",
   "qualifies"),
 anchor(A, "Results > Social distance, 1st to 5th paragraphs; Discussion, 6th paragraph",
   "the results do not support that explicit negative bias can be reduced",
   "Social distance after the stories (seven questions; a higher score means more willingness to be close): no story differed from the control in the 'substance abuser', 'alcoholic' and recovery groups; in the 'addict' group only the 'addict' story scored lower than the control (by 1.27, p = 0.001); in the other groups both wordings scored lower than the control ('opioid addict' 0.88, 'person with an opioid use disorder' 1.15, 'relapse' 1.79, 'recurrence of use' 1.33, 'medication-assisted treatment' 1.28, 'pharmacotherapy' 1.37); no other comparison, including the two wordings against each other, was significant. The authors conclude the results do not support that explicit negative bias can be reduced with the alternative terms, think it plausible that any term tied to a substance use disorder evokes negative feeling, and think the sample was too small and the scale too broad.",
   "qualifies"),
 anchor(A, "Discussion > Limitations, 1st paragraph; Discussion, 5th paragraph; Discussion > Future directions, 1st and 3rd paragraphs",
   "it also resulted in an oversampling of female and white participants",
   "The authors' limits: women and white participants were oversampled from the volunteer pool; the social distance scale was likely too broad; using only a woman in the stories may have confounded the explicit results; bias among people with a substance use disorder and health professionals, and whether bias predicts behaviour, still need study. They add that people in mutual-aid groups who call themselves 'addict' or 'alcoholic' may use the word as catharsis and identity reclamation, as the paper describes others' work.",
   "qualifies"),
]
c2 = claim(id="cl_gen_addict_word_snap_judgments", substance="general", section=11, myth="Does it matter whether you call someone an 'addict'?", ref=A,
 statement=("In one online study (Ashford et al., 2018) of 1,288 adults from ResearchMatch, a US health research volunteer registry (75.8% women, "
  "88.8% white, mean age 43, 40.5% with post-graduate degrees), labels for a person were tied to 'bad' more strongly than person-first wording in a "
  "timed word-sorting task (the Go/No-Go Association Task, which measures automatic associations): 'addict' + bad scored 2.395 against 2.069 for "
  "'person with a substance use disorder' + bad; 'substance abuser' 2.169 against 1.862; 'alcoholic' 2.436 against 2.031 for 'person with an alcohol "
  "use disorder'; 'opioid addict' 2.413 against 2.218 for 'person with an opioid use disorder' (all significant). The person-first terms were less "
  "negative, not positive: the authors write that, apart from two overtly positive terms, the alternative terms were simply less negative. 'Relapse' and 'recurrence of use' were both "
  "tied to 'bad' about equally, but 'recurrence of use' was tied to 'good' more strongly (1.426 against 0.900); 'pharmacotherapy' was tied to 'good' "
  "more strongly than 'medication-assisted treatment' (1.990 against 1.701), and 'medication-assisted recovery' and 'long-term recovery' leaned "
  "positive. In short stories about a woman, read after random assignment, the wording made no clear difference to how close readers were willing "
  "to be to her: in no group did a label and its person-first alternative differ from each other; in four of the seven groups a story naming drug "
  "problems scored lower than a control story with none, with either wording in three of them; and the authors conclude the results do not "
  "support that such bias can be reduced by the alternative terms, think any term tied to a substance use disorder may evoke negative feeling, "
  "and think the story test was too small and its scale too broad. Limits: volunteers, mostly white women with degrees, placed into groups one "
  "after another rather than at random; associations in a timed task and answers about a made-up person, not how people who use drugs are "
  "actually treated; only a woman in the stories. The authors note that some people in mutual-aid groups call themselves 'addict' by choice, "
  "as a way of reclaiming the word (as they describe others' work). Certainty: low. Status: single study."),
 plain=("Does it matter whether you call someone an 'addict'? In snap judgments, it seems to. In one online study, 1,288 adult volunteers from a "
  "US research registry sorted words against 'good' and 'bad' as fast as they could. 'Addict', 'substance abuser', 'alcoholic' and 'opioid addict' "
  "were each tied to 'bad' more strongly than wording such as 'person with a substance use disorder'. The person-first words were less negative, "
  "not positive. 'Recurrence of use' was tied to 'good' more than 'relapse'. But when the same volunteers read a short story about a woman, "
  "swapping 'addict' for person-first words made no clear difference to how close they were willing to be to her; in several groups, stories "
  "naming drug problems pushed readers away whatever the wording, and the authors think the story test may have been too small to show a difference. The volunteers "
  "were mostly white women with degrees, and a word game is not how people are treated in real life."),
 population="1,288 adult volunteers from ResearchMatch, a US national health research volunteer registry (75.8% women, 88.8% white, mean age 43.18, 40.5% with post-graduate degrees); 1,126 completed every part",
 exposure="Labels for a person or for treatment ('addict', 'substance abuser', 'alcoholic', 'opioid addict', 'relapse', 'medication-assisted treatment', 'medication-assisted recovery') in a timed word-sorting task and in short stories",
 comparator="The paired alternative terms ('person with a substance use disorder', 'person with an alcohol use disorder', 'person with an opioid use disorder', 'recurrence of use', 'pharmacotherapy', 'long-term recovery'); for the stories, also a control story without substance-use words",
 outcome="Strength of automatic association with 'good' or 'bad' (d' in the Go/No-Go Association Task); willingness to be close to the person in a story (Bogardus Social Distance Scale)",
 relation="is-associated-with",
 magnitude=("Word-sorting task, d' with 'bad', label against person-first term: 'addict' 2.395 against 2.069 (p = 0.001); 'substance abuser' 2.169 "
  "against 1.862 (p = 0.007); 'alcoholic' 2.436 against 2.031 (p < 0.001); 'opioid addict' 2.413 against 2.218 (p = 0.010). With 'good': relapse 0.900 "
  "against recurrence of use 1.426 (p < 0.001); medication-assisted treatment 1.701 against pharmacotherapy 1.990 (p < 0.001). Stories (social "
  "distance, lower = more distance, against the control story): 'addict' 1.27 lower (p = 0.001), person with a substance use disorder not different; "
  "'opioid addict' 0.88 and person with an opioid use disorder 1.15 lower; relapse 1.79 and recurrence of use 1.33 lower; medication-assisted "
  "treatment 1.28 and pharmacotherapy 1.37 lower; no difference in the 'substance abuser', 'alcoholic' and recovery groups; no label differed from its "
  "alternative."),
 evidence=ev2,
 grade=grade("high", {
   "risk_of_bias": (1, "Participants were placed into the seven groups one after another, not at random (the stories within a group were assigned at random); test blocks with d' of 0 or below were removed (under 8%); the story test was, by the authors' account, too small and its scale too broad; the tables are not in the text read."),
   "inconsistency": (0, "One study; the authors say it agrees with earlier explicit-bias studies of 'substance abuser' and 'opioid addict' (second-hand)."),
   "indirectness": (1, "Volunteers from one registry, mostly white women with degrees; automatic associations in a timed task and answers about a made-up woman, not how people who use drugs are treated by the public, health workers or services."),
   "imprecision": (0, "Group sizes are not given in the text; the word-task differences are significant, and the story-test results are stated as no clear difference, not as no effect."),
   "publication_bias": (0, "Not assessable for one study."),
  }, "low",
  "An experiment with a within-person timed task and stories assigned at random starts high, as within-person laboratory comparisons do. Down one for risk of bias (groups filled one after another; an underpowered story test) and one for indirectness (a volunteer sample, a word task and a made-up story rather than real treatment): low. Rated as worded: labels are tied to 'bad' more strongly in snap judgments; the stories showed no clear difference between wordings."),
)

# ---------------------------------------------------------------- Myth 3: drugs soaked into prison mail (vaccaro_2025)
V = "vaccaro_2025"
ev3 = [
 anchor(V, "Material and Methods > Seized Paper Sample, 1st paragraph",
   "seized by Her Majesty Prisons Service (HMPS) supplied in tamperproof polythene evidence bag",
   "One A5 sheet of paper (148 × 210 mm) seized by HM Prison Service in October 2018 and analysed in April 2019; the prison officers' quick test (ion mobility spectrometry) indicated synthetic cannabinoids ('Spice') without naming the substance; the sheet was divided into roughly 316 squares of 1 cm2.",
   "qualifies"),
 anchor(V, "Abstract, 1st paragraph",
   H("that confirmed the presence of 5F-MDMB-PINACA"),
   "The paper, from a UK prison, was first screened by liquid chromatography with high-resolution mass spectrometry, which confirmed the synthetic cannabinoid 5F-MDMB-PINACA; a validated quantification method then measured it on the sheet."),
 anchor(V, "Results and Discussion > 5F-MDMB-PINACA Quantification > Seized Paper Analysis, 1st paragraph; Table 3",
   "showing a significant degree of variability across the seized paper",
   "39 squares, chosen by a statistical sampling plan, were measured; the drug was found on every one, with a relative standard deviation of 119% across them, against 22% reported by Angerer et al. The amounts on this sheet were two to three orders of magnitude lower than in one earlier study of seized papers and in the range of another. Editors' calculation from Table 3: the highest square (17A) held about 212 times as much as the lowest (11C)."),
 anchor(V, "Results and Discussion > 5F-MDMB-PINACA Quantification > Seized Paper Analysis, 2nd paragraph",
   "the process employed to prepare such samples is neither controlled nor consistent",
   "The authors conclude that the high variability shows the process used to prepare such papers is neither controlled nor consistent and does not ensure an even spread of the drug on the paper.",
   quote="neither controlled nor consistent"),
 anchor(V, "Introduction, 1st paragraph; Abstract, 1st paragraph",
   "analysed 1250 paper seizures and found 52% of the seizures contained at least one SCRA",
   "Second-hand, as the paper cites others: synthetic cannabinoids on paper quickly became a main route into prisons, through mail, in the last decade; a study in English prisons found at least one synthetic cannabinoid in 52% of 1250 paper seizures, 5F-MDMB-PINACA most often; a survey in a UK men's prison found 46.7% had used synthetic cannabinoids, use linked with greater psychological distress; Duke et al. linked 48% of drug-related deaths in prisons in England and Wales from 2015 to 2020 to synthetic cannabinoids.",
   "qualifies"),
 anchor(V, "Conclusions, 1st paragraph; Introduction, 1st paragraph",
   H("reductions in SCRA-infused paper seized is being reported due to photocopying of prisoner's mail"),
   "The authors report, without a source, that less infused paper is being seized as prisoners' mail is photocopied, while confidential mail and full international compliance remain challenges; citing others, they note that new synthetic opioids and new benzodiazepines are starting to circulate in European prisons, including in infused letters.",
   "qualifies"),
]
c3 = claim(id="cl_scb_prison_paper", substance="synthetic-cannabinoids", section=10, myth="Can drugs get into prison soaked into letters?", ref=V,
 statement=("A sheet of A5 paper seized by HM Prison Service in a UK prison in October 2018 (Vaccaro et al., 2025) was soaked with the synthetic "
  "cannabinoid 5F-MDMB-PINACA (also called 5F-ADB), confirmed by laboratory mass spectrometry after the officers' quick test had said only 'Spice'. "
  "The sheet was cut into about 316 squares of 1 cm2, and all 39 squares tested held the drug, but in very different amounts: the relative "
  "standard deviation was 119%, and the richest square held about 212 times as much as the poorest (editors' calculation from the paper's table). "
  "The authors conclude that the way such papers are made is 'neither controlled nor consistent' and does not spread the drug evenly, so pieces of "
  "the same sheet can hold very different amounts; the amounts on this sheet were also far lower than on papers in one earlier study and similar to "
  "another, so sheets differ from each other too. As the paper reports others' work (second-hand): synthetic cannabinoids on paper became a main "
  "route into prisons, through mail, in the last decade; a study in English prisons found at least one synthetic cannabinoid on 52% of 1,250 seized "
  "papers; and another linked 48% of drug-related deaths in prisons in England and Wales from 2015 to 2020 to synthetic cannabinoids. The authors "
  "report, without a source, that less such paper is being seized where prisoners' mail is photocopied, and, citing others, that new synthetic "
  "opioids and benzodiazepines are starting to appear in European prisons, including in letters. Limits: one sheet from one prison, analysed six "
  "months after seizure in a study whose aim was a laboratory method; it shows that this route is real and that the strength on a sheet is uneven, "
  "not how often drugs enter prisons this way. Certainty: very low. Status: single study."),
 plain=("Can drugs get into prison soaked into letters? Yes. A sheet of paper seized in a UK prison in 2018 had been soaked with a synthetic "
  "cannabinoid; the prison's quick test had called it 'Spice'. A laboratory cut it into small squares and tested 39 of them: every one held the drug, but the amounts "
  "differed hugely, with one square holding about 200 times as much as another. The authors say such papers are made in a way that is neither "
  "controlled nor consistent, so two pieces of the same sheet can be very different in strength. A study "
  "the authors cite found synthetic cannabinoids on about half of the papers seized in English prisons. This was one sheet from one prison: it "
  "shows the route is real, not how common it is."),
 population="One A5 sheet of paper seized by HM Prison Service in a UK prison in October 2018 (39 of about 316 squares of 1 cm2 measured)",
 exposure="Paper soaked with the synthetic cannabinoid 5F-MDMB-PINACA, sent into prison",
 comparator="None: the squares of the same sheet compared with each other; published measurements of other seized papers, compared by the authors",
 outcome="Presence and spread of the drug across the sheet (laboratory liquid chromatography with mass spectrometry)",
 relation="describes",
 magnitude=("39 of 39 squares held 5F-MDMB-PINACA; relative standard deviation 119% across squares (against 22% in an earlier report); the highest "
  "square about 212 times the lowest (editors' calculation from Table 3). Second-hand: 52% of 1,250 paper seizures in English prisons held at least "
  "one synthetic cannabinoid; 48% of drug-related deaths in prisons in England and Wales, 2015 to 2020, linked to synthetic cannabinoids."),
 evidence=ev3,
 grade=grade("low", {
   "risk_of_bias": (0, "A validated laboratory method with a statistical sampling plan; the paper has unit slips (the spiked test papers are given in mg/cm2 in the abstract, results and Table 2 but as about the same numbers in micrograms in the methods) that do not touch the measurements of the seized sheet."),
   "inconsistency": (0, "One sheet; the authors set its uneven spread against an earlier report of a more even spread on paper prepared in a laboratory."),
   "indirectness": (1, "One sheet from one prison in 2018: it describes that sheet, not how often drugs enter prisons this way or what is sent now; the figures on how common it is are second-hand."),
   "imprecision": (0, "The measurements themselves are precise (under 2% repeat variation per square in Table 3)."),
   "publication_bias": (0, "Not assessable."),
  }, "very-low",
  "A descriptive laboratory analysis starts low; down one for indirectness (one sheet, one prison, one year): very low. The relation is describes: it says what was on this sheet and how unevenly, never upgraded. The figures on how often paper carries drugs into prisons and on deaths are second-hand and labelled so."),
)

claims = [c1, c2, c3]
(ROOT / f"data/claims/_incoming/v65_w{N}.json").write_text(json.dumps(claims, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- slim cards
def card(ref, sub, **k):
    c = {"id": f"sc_{ref}", "substance": sub, "reference": ref}
    c.update(k)
    c["verification"] = {"status": "first-pass", "first_pass_by": BY, "first_pass_on": DAY, "source_read": SRC[ref]}
    p = ROOT / f"data/study-cards/_incoming/{sub}/sc_{ref}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(c, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return p

def kf(evs, idx):
    return [{"finding": evs[i]["extracted"], "page": "PMC HTML", "locator": evs[i]["locator"]} for i in idx]

cards = [
 card(P, "methylphenidate", design="crossover-rct",
  design_detail="Triple-masked AB/BA crossover within a larger trial of tolerance to methylphenidate (NCT02039908): two three-week teaching units, long-acting methylphenidate (OROS-MPH) during one and placebo during the other; 173 children at a summer treatment programme, 2014 to 2016.",
  can_establish="Whether being on methylphenidate throughout a three-week teaching unit changes how much children with ADHD learn of the material taught, compared with placebo in the same children.",
  cannot_establish="Effects in ordinary school classrooms, over a full school year, with whole-class teaching, at larger amounts, or in teenagers; side effects (not reported).",
  sample={"n_total": 173, "recruitment": "Children with ADHD aged 7 to 12 attending an eight-week therapeutic summer camp in 2014, 2015 or 2016, all enrolled in a larger tolerance trial; those old enough for the academic tasks.",
          "selection_effects": "Families who chose a specialised summer programme; 86% Hispanic, 77% boys; IQ below 80, autism and some other conditions excluded."},
  exposure={"measurement": "Pill packs with a dated, masked sequence; parents confirmed each morning's capsule; taken on 99% of days.",
            "dose_frequency_duration_route": "Daily long-acting methylphenidate for one three-week unit, the amount set per child in a masked titration (study condition; amounts not given here).",
            "polysubstance": "Not applicable; psychotropic medicines for other conditions excluded."},
  comparison={"controls": "Placebo phase in the same children (randomized order); curricula A and B counterbalanced.", "unmeasured_premorbid": "Not applicable to a within-person randomized comparison."},
  outcomes={"instruments": "Tests of the vocabulary (20 items) and science or social studies (12 items) taught, at the start and end of each unit; daily arithmetic seatwork; classroom rule violations.",
            "operationalization": "Learning = the rise from pre-test to post-test within a unit; the medication-by-time interaction tests the effect on learning.",
            "n_outcomes_tested": 4, "multiplicity_correction": "None stated."},
  analysis={"effect_sizes": "Learning interaction p = .73 (subject) and .75 (vocabulary), negligible; seatwork 37% more, rule violations 53% fewer (p < .001); test-day vocabulary d 0.19.", "preregistration": "unknown",
            "preregistration_detail": "The parent trial is registered (NCT02039908); whether this learning protocol and its analysis were registered is not stated in the text."},
  interpretation_gap={"results_show": "No detectable difference in learning over three-week units; large gains in work done and behaviour; a small test-day bump.",
                      "claimed": "The authors call it preliminary evidence against the expectation that medication improves academic achievement (Discussion, 2nd paragraph; Conclusion).", "gap_assessment": "minor"},
  replication={"status": "not-attempted"},
  funding={"funder": "US National Institute of Mental Health (MH099030); authors also supported by NIAAA (AA026768).", "declared_conflicts": "One author (Waxmonsky) received research funding from NIH, Supernus and Pfizer and served on advisory boards of Iron Shore, NLS Pharma and Purdue Pharma; the others declared none."},
  what_would_settle_it="A masked randomized trial in ordinary school classrooms over a full school year, with whole-class teaching and usual amounts, and one in teenagers.",
  risk_of_bias={"instrument": "RoB 2", "domains": [
     {"domain": "Randomization process", "judgment": "low", "note": "Randomized AB/BA order; within-person comparison."},
     {"domain": "Deviations from intended interventions", "judgment": "low", "note": "Triple-masked; 99% adherence."},
     {"domain": "Missing outcome data", "judgment": "low", "note": "No missing test scores."},
     {"domain": "Measurement of the outcome", "judgment": "low", "note": "Scorers masked; tests read aloud."},
     {"domain": "Selection of the reported result", "judgment": "some-concerns", "note": "Registration of this sub-protocol's analysis not stated in the text; tables and supplement not read."}],
   "overall": "some-concerns", "reasoning": "A well-masked crossover with full test data; some concerns only because the registration of the learning analysis is not shown in the text read."},
  key_findings=kf(ev1, [3, 4, 5, 6])),
 card(A, "general", design="survey",
  design_detail="Online study with 1,288 volunteers from ResearchMatch in seven groups (one per pair of terms): a timed Go/No-Go Association Task (within-person) and one of three short stories assigned at random, followed by a social distance scale.",
  can_establish="How strongly, in this volunteer sample, each term is automatically tied to 'good' or 'bad', and whether story wording changed reported social distance.",
  cannot_establish="How people who use drugs are actually treated, or how the general public, health workers or people with a substance use disorder react.",
  sample={"n_total": 1288, "recruitment": "Email to 98,000 random volunteers of ResearchMatch, a US health research volunteer registry; 7,500 asked for details; 1,288 enrolled.",
          "selection_effects": "Volunteers, 75.8% women, 88.8% white, 40.5% with post-graduate degrees; a gift-card draw offered."},
  exposure={"measurement": "Terms shown in the timed task and in the stories.", "polysubstance": "Not applicable."},
  comparison={"controls": "Paired alternative terms (within person); a control story without substance-use words.", "unmeasured_premorbid": "Participants' own experience with substance use not reported."},
  outcomes={"instruments": "Go/No-Go Association Task (d'); Bogardus Social Distance Scale (seven items).", "operationalization": "Implicit bias = d' of a term with 'good' or 'bad'; explicit bias = social distance score.",
            "n_outcomes_tested": 14, "multiplicity_correction": "Sidak correction for post-hoc comparisons."},
  analysis={"effect_sizes": "d' values per term and evaluative category; social distance differences of 0.88 to 1.79 points against the control story; no effect sizes with intervals.", "preregistration": "none"},
  interpretation_gap={"results_show": "Labels tied to 'bad' more strongly than person-first terms in the timed task; no difference between wordings in the stories.",
                      "claimed": "The abstract and conclusion support ceasing the labels; the Discussion states the story results do not support reducing explicit bias with the alternative terms, which the abstract does not mention.", "gap_assessment": "minor"},
  replication={"status": "not-attempted"},
  funding={"funder": "US National Institute on Drug Abuse (R01DA039457), in part.", "declared_conflicts": "None declared."},
  what_would_settle_it="A randomized study in a representative sample and among health workers, measuring how people who use drugs are actually treated under each wording.",
  risk_of_bias={"instrument": "none-applicable", "domains": [
     {"domain": "Group assignment", "judgment": "some-concerns", "note": "Groups filled one after another; stories randomized within groups."},
     {"domain": "Sample", "judgment": "high", "note": "Volunteer registry, mostly white women with degrees."},
     {"domain": "Measurement", "judgment": "some-concerns", "note": "Timed task with blocks of d' 0 or below removed; social distance scale judged too broad by the authors."}],
   "overall": "high", "reasoning": "Within-person task results are fair evidence for this sample; how far they carry is limited by the volunteer sample and by measures that are not behaviour."},
  key_findings=kf(ev2, [2, 3, 4, 6])),
 card(V, "synthetic-cannabinoids", design="case-report",
  design_detail="Laboratory analysis of one A5 sheet seized in a UK prison in October 2018: identification by UPLC-QToF-MS, then a validated UPLC-QDa-MS quantification on 39 of about 316 squares of 1 cm2, plus recovery tests on paper spiked in the laboratory.",
  can_establish="What drug this sheet carried and how unevenly it was spread across it.",
  cannot_establish="How often drugs enter prisons on paper, or what such papers carry elsewhere or now.",
  sample={"n_total": 1, "recruitment": "One sheet seized by HM Prison Service.", "selection_effects": "A single seizure, analysed six months later; why this sheet was chosen is not stated."},
  exposure={"measurement": "Liquid chromatography with mass spectrometry, validated to UNODC guidance.", "polysubstance": "Only 5F-MDMB-PINACA reported."},
  comparison={"controls": "None; squares compared with each other and with published measurements.", "unmeasured_premorbid": "Not applicable."},
  outcomes={"instruments": "UPLC-QDa-MS quantification.", "operationalization": "Amount per square; spread as relative standard deviation.", "n_outcomes_tested": 1, "multiplicity_correction": "Not applicable."},
  analysis={"effect_sizes": "All 39 squares positive; relative standard deviation 119%.", "preregistration": "none"},
  interpretation_gap={"results_show": "One sheet carried the drug on every square tested, very unevenly.",
                      "claimed": "The authors conclude the preparation is neither controlled nor consistent and that analysis methods need many sampling areas and a wide range (Results, 2nd paragraph; Conclusions).", "gap_assessment": "none"},
  replication={"status": "n/a"},
  funding={"funder": "Not stated in the text read.", "declared_conflicts": "None declared."},
  what_would_settle_it="Routine quantified testing of many papers seized across prisons and years.",
  risk_of_bias={"instrument": "none-applicable", "domains": [
     {"domain": "Measurement", "judgment": "low", "note": "Validated method; repeat variation under 2% per square."},
     {"domain": "Representativeness", "judgment": "high", "note": "One sheet from one prison."}],
   "overall": "high", "reasoning": "Sound measurement of one sheet; nothing about how typical it is."},
  reporting_issues=[{"issue": "Spiked test papers are given as 1, 5 and 20 mg/cm2 in the abstract, results and Table 2 but as about 1, 5 and 20 micrograms per cm2 in the methods; the results also name the compound 4F-MDMB-PINACA once and give the highest amount in a per-millilitre unit once.", "page": "PMC HTML", "consequence": "Does not affect the measurements of the seized sheet (Table 3)."}],
  key_findings=kf(ev3, [0, 2, 3])),
]

# ---------------------------------------------------------------- plain lines and myth-or-fact cards
simple = {"claims": {
 "cl_mph_school_learning": {"q": "Do ADHD medicines help children learn more at school?", "topic": "Myths and facts", "myth_section": "m-stimulants",
  "pages": ["methylphenidate"],
  "short": "Not in this trial. 173 children with ADHD at a summer camp got more work done on methylphenidate, yet learned no more than on a dummy pill.",
  "but": "One summer camp with three-week lessons in small groups; it still has to be tested in ordinary classrooms over a whole school year.",
  "how": ["Each child took the medicine during one three-week block of lessons and a dummy pill during the other; nobody, not children, parents or teachers, knew which was which.",
          "On the medicine, children did 37% more sums a minute and broke about half as many class rules, every single day.",
          "But their test scores in science, social studies and new words rose just as much over each block either way.",
          "On the medicine they scored a little higher on test days themselves, even before any teaching: an effect of being on it, the authors say, not of learning more."],
  "how_src": [[P], [P], [P], [P]],
  "rate": "Low: a careful trial where nobody knew who got the medicine, but one summer camp, short lessons in small groups, mostly Hispanic children, and the size of the learning difference is not shown."},
 "cl_gen_addict_word_snap_judgments": {"q": "Does it matter whether you call someone an 'addict'?", "topic": "Myths and facts", "myth_section": "m-policy",
  "pages": ["general"],
  "short": "Yes, in snap judgments. Among 1,288 volunteers from a US research registry, 'addict' was tied to 'bad' more strongly than 'person with a substance use disorder'.",
  "but": "In short stories, person-first words made no clear difference to how close readers would be to the person; the authors think any drug-problem label may push people away.",
  "how": ["Volunteers sorted words against 'good' and 'bad' as fast as they could; how easily a word pairs with 'bad' shows an automatic lean.",
          "'Addict', 'substance abuser', 'alcoholic' and 'opioid addict' each paired with 'bad' more easily than person-first words did. The person-first words were less negative, not positive.",
          "'Recurrence of use' paired with 'good' more easily than 'relapse', and 'pharmacotherapy' more than 'medication-assisted treatment'.",
          "The volunteers were mostly white women with degrees, and a word game is not how people who use drugs are treated in real life."],
  "how_src": [[A], [A], [A], [A]],
  "rate": "Low: one online study of volunteers, mostly white women with degrees, measuring split-second word pairings and answers about a made-up woman, not how people who use drugs are actually treated."},
 "cl_scb_prison_paper": {"q": "Can drugs get into prison soaked into letters?", "topic": "Myths and facts", "myth_section": "m-policy",
  "pages": ["synthetic-cannabinoids"],
  "short": "Yes. A sheet seized in a UK prison carried a synthetic cannabinoid on every square tested, and one square held about 200 times as much as another.",
  "but": "This is one sheet from one prison, tested in a lab: it shows the route is real, not how common it is.",
  "how": ["A lab cut the sheet, seized in 2018, into small squares and tested 39 of them; every one held the drug, which the prison's quick test had called only 'Spice'.",
          "The amount swung wildly from square to square: the authors say such papers are made in a way that is 'neither controlled nor consistent'.",
          "So two pieces of the same sheet can be very different in strength: whoever ends up with a piece cannot tell how much drug it holds.",
          "A study the authors cite found synthetic cannabinoids on about half of 1,250 papers seized in English prisons."],
  "how_src": [[V], [V], [V], [V]],
  "rate": "Very low: a lab study of a single sheet from one prison. It shows what was on that paper, not how often drugs come in this way."},
}, "tf": {
 "methylphenidate": [
  {"claim": "cl_mph_school_learning", "statement": "In a trial of 173 children with ADHD, they learned more in three-week school lessons on methylphenidate than on a dummy pill.", "answer": False,
   "why": "They learned the same amount either way. The medicine did help them get more work done and break fewer rules."},
  {"claim": "cl_mph_school_learning", "statement": "In a summer-camp trial, children with ADHD broke about half as many class rules on methylphenidate as on a dummy pill.", "answer": True,
   "why": "They broke 53% fewer rules an hour on the medicine. Better behaviour still did not mean they learned more."}],
 "general": [
  {"claim": "cl_gen_addict_word_snap_judgments", "statement": "In a fast word-sorting test, US volunteers tied 'addict' to 'bad' more strongly than 'person with a substance use disorder'.", "answer": True,
   "why": "1,288 volunteers paired 'addict' with 'bad' more easily. The person-first words were less negative, not positive."},
  {"claim": "cl_gen_addict_word_snap_judgments", "statement": "In a US study of 1,288 volunteers, person-first words in a short story made readers keep less distance than 'addict' did.", "answer": False,
   "why": "The study found no clear difference between the two wordings in its stories. Several stories naming drug problems raised distance whatever the wording."}],
 "synthetic-cannabinoids": [
  {"claim": "cl_scb_prison_paper", "statement": "A sheet of paper seized in a UK prison was found soaked with a synthetic cannabinoid.", "answer": True,
   "why": "Lab tests found the drug on every one of 39 squares tested. It is one sheet from one prison."},
  {"claim": "cl_scb_prison_paper", "statement": "On a drug-soaked sheet seized in a UK prison, every piece held about the same amount of the drug.", "answer": False,
   "why": "One square held about 200 times as much as another. The authors say such papers are not made in a controlled way."}],
}}
(ROOT / f"data/verification/v65/{BATCH}/w{N}_simple.json").write_text(json.dumps(simple, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("written:", [c["id"] for c in claims], [str(p.relative_to(ROOT)) for p in cards])
