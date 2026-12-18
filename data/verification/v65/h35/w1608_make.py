#!/usr/bin/env python3
"""Writer 1608 (v65 h35): builds the new claims, the patch to cl_psi_smoking, the lines and the slim cards.
Run from the repository root: python3 -I data/verification/v65/h35/w1608_make.py"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
DAY = "2026-12-18"
WHO = "AI reader 1608 (v65 writer)"
LOC = WHO + ", from the PMC full text"


def anchor(ref, locator, locate, extracted, role, src):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": LOC,
            "located_on": DAY, "source_read": src}


def dump(path, obj):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def gr(start, rob, inc, ind, imp, pub, cert, reasoning):
    return {"starting_level": start, "domains": {
        "risk_of_bias": {"levels": rob[0], "note": rob[1]},
        "inconsistency": {"levels": inc[0], "note": inc[1]},
        "indirectness": {"levels": ind[0], "note": ind[1]},
        "imprecision": {"levels": imp[0], "note": imp[1]},
        "publication_bias": {"levels": pub[0], "note": pub[1]},
        "large_effect": {"levels": 0}, "dose_response": {"levels": 0}, "plausible_confounding": {"levels": 0}},
        "certainty": cert, "reasoning": reasoning}


SRC_G = "PMC full text PMC5974271 (all sections; supplementary information not read)"
SRC_H = "PMC full text PMC12311713 (all sections and tables; supplements not read); erratum PMC12426791 read on PubMed (conflict-of-interest disclosure only)"
SRC_J = "PMC full text PMC12976795 (all sections and tables; supplements not read)"

# ---------------------------------------------------------------- myth 1: gabay_2018
G = [
    anchor("gabay_2018", "Introduction, 3rd and 4th paragraphs",
           "If the offer is rejected, neither player receives any money at all",
           "In the classic Ultimatum Game a proposer splits a sum of money with a responder, who accepts or rejects the split; if the offer is rejected neither player receives any money. The economically rational choice is to accept any amount, yet most people reject low, unequal offers; rejection has been proposed to be a form of altruistic punishment, costly to the self, of violations of social norms about unfair treatment, although whether it is prosocial or revenge is debated.",
           "qualifies", SRC_G),
    anchor("gabay_2018", "Study two – the effects of MDMA > Methods > Participants; Experimental procedures, 1st paragraph",
           "This study followed a double-blind, placebo-controlled, cross-over, counter-balanced design",
           "MDMA study: 21 men recruited from the community, all with previous experience of MDMA; 20 completed the study (mean age 24.8, SD 3.7, range 21 to 37). Double-blind, placebo-controlled, crossover, counterbalanced design: two study days at least one week apart (mean 9.3 days).",
           "qualifies", SRC_G),
    anchor("gabay_2018", "Study two – the effects of MDMA > Results > The Ultimatum Game, 3rd paragraph",
           "MDMA produced a lower probability of rejecting unfair offers in the first-person condition",
           "On MDMA compared with placebo, participants were less likely to reject unfair offers (10 to 20% of the stake) made to themselves (odds ratio 0.57, 95% CI 0.41 to 0.80, p = 0.001), but not significantly when deciding on offers made to a third party (odds ratio 0.68, 95% CI 0.45 to 1.01, p = 0.057); there was no effect on unfair offers from the game server, a computer (odds ratio 0.85, 95% CI 0.56 to 1.30, p = 0.413), and no other statistically significant treatment effect on rejections. Treatment order had no significant effect.",
           "supports", SRC_G),
    anchor("gabay_2018", "Study two – the effects of MDMA > Results > The Ultimatum Game, 5th paragraph",
           "placebo mean offer = 48.2%; MDMA mean offer = 55.7%",
           "When participants made offers themselves, the average offer was 55.7% of the stake on MDMA against 48.2% on placebo (mean difference 7.5, t(18) = 3.17, p = 0.006, Cohen's d = 0.82).",
           "supports", SRC_G),
    anchor("gabay_2018", "Study two – the effects of MDMA > Results > Reward sensitivity task; Questionnaires, 1st to 3rd paragraphs",
           "There was a significant relationship between the change in SRQ prosociality subscale",
           "MDMA did not change sensitivity to reward on a reaction-time task (session effect p = 0.588) and there was no evidence that it altered prosocial or egoistic responses on the Social Value Orientation questionnaire (p = 0.138 and p = 0.337). On the Social Reward Questionnaire only the prosocial interactions subscale changed, rising on MDMA (p = 0.03); in a post hoc regression, a larger rise on that subscale went with a larger fall in rejections of unfair first-person offers (beta = -0.498, R2 = 0.248, p = 0.035).",
           "qualifies", SRC_G),
    anchor("gabay_2018", "Study one – the effects of psilocybin > Methods; Participants; Experimental procedure, 1st and 2nd paragraphs",
           "this represents an open-label designed analysis of psilocybin vs a drug-free session",
           "Psilocybin study: part of a larger study; 23 men recruited from the community, all with previous experience of a psychedelic drug; 20 completed. The analysis compares a drug-free screening session with a later session in which psilocybin was given open-label to all, by intravenous infusion (mean 36.0 days apart); the Ultimatum Game was played 60 minutes after the infusion, when most of the acute effects had diminished.",
           "qualifies", SRC_G),
    anchor("gabay_2018", "Study one – the effects of psilocybin > Methods > The Ultimatum Game, 2nd and 3rd paragraphs",
           "in reality participants were paid a fixed sum for their participation",
           "In the psilocybin study's game, participants were told that offers had been collected from previous participants, who would be paid according to the current participants' responses, and that they themselves would be paid one percent of the total earned; in reality they were paid a fixed sum.",
           "qualifies", SRC_G),
    anchor("gabay_2018", "Study one – the effects of psilocybin > Results, 1st and 2nd paragraphs",
           "there was a reduced probability of rejecting first-person unfair offers in the psilocybin session",
           "One participant did not complete the task on the drug-free day, so the analyses are of 19. All fair and hyper-fair offers were accepted except by one participant who, on psilocybin, rejected 50% and 43.8% of hyper-fair offers. Compared with the drug-free session, participants on psilocybin were less likely to reject unfair offers from another person (odds ratio 0.48, p = 0.018) and also unfair offers generated at random by a computer (odds ratio 0.30, p = 0.009). The abstract gives 0.42 for psilocybin.",
           "supports", SRC_G),
    anchor("gabay_2018", "Discussion, 14th, 17th and 18th paragraphs",
           "A major limitation of the current presentation is the open-label nature of the psilocybin study",
           "The authors name as a major limitation the open-label psilocybin study and its lack of counterbalancing; inert placebos do not sufficiently blind participants in psychedelic research, and there is no recognised active placebo. Both studies recruited only men, and gender differences in the Ultimatum Game have been found. All participants had prior experience of the drug they were given and had reported only positive previous experiences (an ethical requirement), which may bias the participants and limit generalisability.",
           "qualifies", SRC_G),
    anchor("gabay_2018", "Discussion, 6th and 19th paragraphs",
           "MDMA and psilocybin reduce costly punishment through alteration of the",
           "The authors argue that with MDMA concern for the direct relationship with other players was more motivating than with placebo, and that MDMA and psilocybin reduce costly punishment by altering the 'social reward currency', increasing one's concern for the outcome of interacting partners.",
           "qualifies", SRC_G),
]

cl_g = {
    "id": "cl_mdma_ultimatum_punish", "substance": "mdma", "section": 5,
    "statement": "In two small laboratory studies by one London team (Gabay et al., 2018; Scientific Reports), healthy men who had taken the drug before, with only positive past experiences, played the Ultimatum Game, a money game in which a player accepts a split of a sum offered by another player or turns it down so that neither gets anything; turning down an unfair offer is read as costly punishment of the other player. In the MDMA study (20 men who completed it, mean age 24.8; double-blind, placebo-controlled, crossover, counterbalanced), men on MDMA were less likely than on placebo to turn down unfair offers (10 to 20% of the stake) made to themselves (odds ratio 0.57, 95% CI 0.41 to 0.80), not clearly less likely when deciding for a third party (odds ratio 0.68, 0.45 to 1.01, p = 0.057), and no less likely with offers from a computer (odds ratio 0.85); as proposers they offered on average 55.7% of the stake on MDMA against 48.2% on placebo (Cohen's d 0.82). MDMA did not change a measure of reward sensitivity, and there was no evidence that it changed the Social Value Orientation measure of prosociality; the prosocial interactions subscale of the Social Reward Questionnaire (for example, enjoying treating others fairly) rose on MDMA, and in a post hoc analysis a larger rise went with a larger fall in turning down unfair offers (R2 = 0.248, p = 0.035). In the psilocybin study (19 men analysed, all with earlier psychedelic experience; open-label, a drug-free day compared with a later psilocybin day, not counterbalanced; psilocybin given by infusion into a vein by the study team and the game played 60 minutes later, when most acute effects had faded), men on psilocybin were less likely to turn down unfair offers from another person (odds ratio 0.48 in the Results; the abstract gives 0.42) and also unfair offers they were told came at random from a computer (odds ratio 0.30). The authors read this as the drugs shifting 'social reward' towards more concern for the other player. Limits: two small studies of men only; the psilocybin study had no placebo and a fixed order; dummy pills are seen through in psychedelic research; all participants had liked the drug before (an ethical requirement the authors say may bias the results); in the psilocybin study participants were told their pay depended on their choices in the game, while in fact it was fixed; choices in a laboratory money game, not forgiveness in daily life, were measured.",
    "population": "Healthy men recruited from the community who had used the study drug before with only positive past experiences: 20 completing an MDMA study (mean age 24.8) and 19 analysed in a psilocybin study (20 completed; mean age 26.6), London (Gabay et al., 2018)",
    "exposure": "MDMA in a double-blind, placebo-controlled, counterbalanced crossover study; psilocybin given open-label by intravenous infusion by the study team, compared with an earlier drug-free day (trial conditions only)",
    "comparator": "Placebo day (MDMA study); drug-free screening day (psilocybin study)",
    "outcome": "Rejection of unfair offers (10 to 20% of the stake) in the Ultimatum Game made to oneself, to a third party (MDMA study) or by a computer; amount offered as proposer (MDMA study); reward sensitivity and social questionnaires (MDMA study)",
    "relation": "is-associated-with",
    "magnitude": "MDMA vs placebo (n = 20): rejection of unfair offers to oneself OR 0.57 (95% CI 0.41 to 0.80), p = 0.001; third party OR 0.68 (0.45 to 1.01), p = 0.057; computer OR 0.85 (0.56 to 1.30), p = 0.413; mean offer 55.7% vs 48.2% of the stake, d = 0.82; post hoc link between rise in prosocial interactions score and fall in rejections R2 = 0.248, p = 0.035. Psilocybin vs drug-free day (n = 19): rejection of unfair offers from a person OR 0.48, p = 0.018 (abstract: 0.42); from a computer OR 0.30, p = 0.009.",
    "evidence": G,
    "grade": gr("high",
                (2, "Card sc_gabay_2018 (RoB 2): high. The psilocybin study was open-label with a fixed order (drug-free day first), which the authors call a major limitation; in the MDMA study an inert placebo is likely to be recognised, and how the order was set beyond counterbalancing is not described. Participants were deceived about whose offers they saw and how they would be paid. Down two."),
                (0, "Both studies point the same way for offers to oneself; the MDMA third-party and computer results and the psilocybin computer result differ, which is part of the answer, not inconsistency."),
                (1, "The question is about forgiveness in life; the studies measured choices in a laboratory money game, in men only, all with earlier positive experience of the drug. Down one."),
                (1, "20 and 19 people; the third-party result's interval runs from 0.45 to 1.01. Down one."),
                (0, "Not assessable for one paper."),
                "very-low",
                "Laboratory studies with a placebo-controlled crossover start high (METHODS §6.3); down two for risk of bias (open-label psilocybin day in a fixed order; recognisable placebo), one for indirectness (a money game, men only, people who had liked the drug) and one for imprecision (about 20 people each): very low, the floor. 'Is associated with' because the certainty is very low. Single study: one paper, each drug tested once."),
    "status": "single-study",
    "plain": "Do ecstasy and magic mushrooms make people more forgiving? In a laboratory money game, a little. Players could accept a share of money offered by someone else or turn it down so that neither got anything. Twenty men on MDMA turned down unfair offers less often than on a dummy pill, and offered others more of the money themselves. Nineteen men on psilocybin also turned down unfair offers less often than on a drug-free day, but they did so with offers from a computer too. These were two small studies of men who had used the drug before and liked it; the psilocybin study had no dummy pill and always came second, and dummy pills are easy to see through. The game measures choices about money, not forgiveness in daily life.",
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": DAY, "change": "New answer (v65 h35, AI reader 1608): MDMA and psilocybin and turning down unfair offers in the Ultimatum Game (Gabay 2018)."}],
    "verification": {"status": "draft", "drafted_by": WHO + "", "drafted_on": DAY},
}

# ---------------------------------------------------------------- myth 3: hieronymus_2025
H = [
    anchor("hieronymus_2025", "Methods > Data Acquisition, 1st paragraph",
           "double-blind trials on adult MDD or TRD with a relevant control treatment arm",
           "Meta-analysis of double-blind trials on adult major depressive disorder or treatment-resistant depression with a relevant control treatment arm (inert placebo, low-dose psilocybin or niacin) that used the MADRS, taken from 3 reviews published between March 2019 and December 2024: psilocybin trials from a meta-analysis by Freitas and colleagues, esketamine trials from the FDA review, SSRI trials from an individual-participant meta-analysis by Hieronymus and colleagues. Studies only of people younger than 18 or older than 65, crossover studies and studies shorter than 2 weeks were excluded; three authors extracted data independently; random-effects models.",
           "qualifies", SRC_H),
    anchor("hieronymus_2025", "Results, 1st paragraph; Table 1",
           "baseline and end point scores for all included trials are provided in Table 1",
           "Included: 4 trials of psilocybin (n = 373), 2 of esketamine (n = 573) and 11 of SSRIs (n = 4014). Table 1, years conducted: psilocybin trials 2019-2020 to 2019-2022; esketamine 2015-2017 and 2015-2018; SSRI trials from 1984-1985 to 2001. Time from baseline to evaluation 6 weeks except one psilocybin trial (2 weeks) and the esketamine trials (4 weeks).",
           "qualifies", SRC_H),
    anchor("hieronymus_2025", "Results, 2nd paragraph",
           "Study population (psilocybin, SSRIs, or esketamine) was a significant moderator of between-group effect sizes",
           "Pre- to post-treatment effect sizes (SMC [SEM]): psilocybin 1.21 (0.15), esketamine 1.43 (0.15), SSRIs 1.28 (0.06); their control treatments 0.50 (0.15), 1.12 (0.17) and 1.00 (0.08). Between-group effect sizes (SMD [SEM]): 0.70 (0.12), 0.30 (0.12) and 0.27 (0.05). Study population was a significant moderator of between-group effect sizes (QM 10.7, P = .005) and of control treatment effect sizes (QM 10.4, P = .005) but not of active treatment effect sizes (QM 1.21, P = .55).",
           "supports", SRC_H),
    anchor("hieronymus_2025", "Results, 3rd paragraph; Table 2, 'Pooled' rows",
           "Control treatment response rates were thus 23 percentage points higher for esketamine than for psilocybin",
           "Pooled response rates (MADRS halved), active arms: psilocybin 89 of 186 (48%), esketamine 181 of 349 (52%), SSRIs 1245 of 2694 (46%); control arms: 35 of 187 (19%), 94 of 224 (42%), 433 of 1320 (33%), so control response was 23 percentage points higher for esketamine and 14 higher for SSRIs than for psilocybin. Dropout, active and control arms: psilocybin 10 of 186 (5%) and 20 of 187 (11%); esketamine 43 of 349 (12%) and 18 of 224 (8%); SSRIs 866 of 2694 (32%) and 467 of 1320 (35%).",
           "supports", SRC_H),
    anchor("hieronymus_2025", "Discussion, 1st paragraph",
           "were closer to those in waiting list control (0.37) and care as usual (0.64)",
           "In absolute terms, the control-arm effect size in psilocybin trials (0.50) was closer to waiting-list (0.37) and care-as-usual (0.64) arms in psychotherapy trials than to pill placebo arms in antidepressant trials (1.05), figures the authors cite from earlier studies. Active-arm effect sizes did not differ significantly between study populations.",
           "supports", SRC_H),
    anchor("hieronymus_2025", "Discussion, 3rd and 4th paragraphs",
           "the analyses herein reported were indirect and, thus, can provide little guidance",
           "One possible difference is that blinding is harder to keep with psilocybin, so its control treatment may work more like a waiting list in terms of expectancy; but the analyses were indirect and give little guidance as to why the trial populations differed: funding, publication year, number of study sites, inclusion and exclusion criteria or concomitant treatments could each underlie the difference. Unblinding was not assessed in the included psilocybin and esketamine trials and likely not in the SSRI trials.",
           "qualifies", SRC_H),
    anchor("hieronymus_2025", "Discussion, 5th and 6th paragraphs",
           "most SSRI trials were undertaken during the 1980s and 1990s",
           "Most SSRI trials were run in the 1980s and 1990s while all psilocybin trials were published after 2020, so the effect of time cannot be separated from that of being an SSRI trial. Differential dropout can be ruled out with some confidence as the explanation; psilocybin and esketamine are both given on site, SSRIs are not.",
           "qualifies", SRC_H),
    anchor("hieronymus_2025", "Discussion > Limitations, 1st paragraph",
           "the available psilocybin literature is small and heterogenous",
           "The primary limitation is that the study shows only that control outcomes differed, not why; the psilocybin literature is small and heterogeneous, and the reference groups are not exhaustive. One included psilocybin trial (Carhart-Harris) compared psilocybin with very-low-dose psilocybin plus escitalopram; sensitivity analyses omitting it did not alter the results.",
           "qualifies", SRC_H),
    anchor("hieronymus_2025", "Discussion, 10th paragraph",
           "suggests that psilocybin may not be as broadly effective for depression as estimated",
           "The authors conclude that the small improvement in psilocybin control arms (data up to 6 weeks after randomization) suggests psilocybin may not be as broadly effective for depression as estimated: if its trials recruited people less likely to respond to control treatment, its effect in the larger population is unshown; if a methodological factor is the cause, its acute effects may be overestimated even for the population studied.",
           "qualifies", SRC_H),
]

cl_h = {
    "id": "cl_psi_control_groups", "substance": "psilocybin", "section": 12,
    "statement": "In a meta-analysis of 17 double-blind randomized trials in adults with major or treatment-resistant depression, rated on the Montgomery-Åsberg Depression Rating Scale (MADRS) up to 6 weeks after randomization (Hieronymus, López, Werin Sjögren & Lundberg, 2025; JAMA Network Open), taken from two earlier meta-analyses and a US Food and Drug Administration review rather than a new search, 4 trials of psilocybin (373 people; run 2019 to 2022), 2 of esketamine (573; 2015 to 2018) and 11 of SSRIs (4,014; run 1984 to 2001) were compared. People given the drug improved by similar amounts in all three kinds of trial (pre- to post-treatment standardized change 1.21 with psilocybin, 1.43 with esketamine, 1.28 with SSRIs; the kind of trial did not significantly explain the differences, P = .55), but people given the comparison treatment (an inert placebo, a very low dose of psilocybin or niacin; in one psilocybin trial a very low dose of psilocybin with the SSRI escitalopram) improved much less in psilocybin trials (0.50) than in esketamine (1.12) or SSRI trials (1.00) (P = .005), so the gap between drug and comparison was larger in psilocybin trials (standardized mean difference 0.70, against 0.30 and 0.27; P = .005). Depression scores were at least halved in 48% (89 of 186) on psilocybin, 52% (181 of 349) on esketamine and 46% (1,245 of 2,694) on SSRIs, and in 19% (35 of 187), 42% (94 of 224) and 33% (433 of 1,320) of the comparison groups: 23 and 14 percentage points fewer in psilocybin trials. The authors set the 0.50 beside figures they cite from other studies: 0.37 for waiting lists and 0.64 for care as usual in psychotherapy trials, and 1.05 for pill placebo in antidepressant trials. Dropout was 5% and 11% (drug and comparison) in psilocybin trials, 12% and 8% in esketamine trials and 32% and 35% in SSRI trials; the authors rule out dropout as the explanation with some confidence. They suggest that blinding is harder with psilocybin, so that its comparison may work more like a waiting list, but say the indirect analysis gives little guidance as to why the groups differed: funding, publication year, number of sites, inclusion criteria or other treatments could each explain it; unblinding was not assessed in the psilocybin and esketamine trials included and likely not in the SSRI trials; and most SSRI trials ran in the 1980s and 1990s while all psilocybin trials were published after 2020, so time cannot be separated from the kind of trial. They conclude that psilocybin may not be as broadly effective for depression as estimated and that its acute effects may be overestimated. Limits: an indirect comparison of different trials, people and decades; only four small, varied psilocybin trials; results to 6 weeks; leaving out the trial whose comparison included escitalopram did not change the results. This answer leans on the answers on blinding in psychedelic trials (cl_xc_trials_blinding) and on psilocybin for depression (cl_psi_miracle_cure).",
    "population": "Adults with major depressive disorder or treatment-resistant depression in 17 double-blind randomized trials (studies only of people under 18 or over 65 were excluded): 4 of psilocybin (373 people), 2 of esketamine (573) and 11 of SSRIs (4,014) (Hieronymus et al., 2025)",
    "exposure": "Being given the comparison treatment (inert placebo, very low dose of psilocybin, niacin, or very low dose of psilocybin with escitalopram) in a psilocybin trial",
    "comparator": "Comparison groups (placebo) in esketamine and SSRI trials; the drug groups of each kind of trial",
    "outcome": "Pre- to post-treatment change in MADRS scores up to 6 weeks after randomization (standardized mean change), drug-comparison difference (standardized mean difference), response (score at least halved) and dropout",
    "relation": "is-associated-with",
    "magnitude": "Comparison groups, standardized change (SEM): psilocybin trials 0.50 (0.15), esketamine 1.12 (0.17), SSRIs 1.00 (0.08), P = .005; drug groups 1.21 (0.15), 1.43 (0.15), 1.28 (0.06), P = .55; drug vs comparison SMD 0.70 (0.12), 0.30 (0.12), 0.27 (0.05), P = .005. Response, comparison groups 19% (35/187), 42% (94/224), 33% (433/1320); drug groups 48% (89/186), 52% (181/349), 46% (1245/2694). Dropout, drug and comparison: 5% and 11%; 12% and 8%; 32% and 35%.",
    "evidence": H,
    "grade": gr("low",
                (1, "Card sc_hieronymus_2025 (AMSTAR 2): critically low confidence as a review: trials taken from three earlier reviews without a new search or protocol, and no risk-of-bias assessment of the trials; unblinding was not assessed in the trials. Down one."),
                (0, "The psilocybin trials' comparison groups all improved less than the SSRI and esketamine pooled values (Table 1); four trials only."),
                (0, "Worded for what was compared: comparison groups in short double-blind trials of adults (studies only of people under 18 or over 65 excluded)."),
                (1, "Only four small psilocybin trials (187 people in the comparison groups); standard errors of 0.15. Down one."),
                (0, "Not assessable."),
                "very-low",
                "The comparison that carries the answer is between groups in different trials, run decades apart in different people, so it is not randomized and starts low; down one for risk of bias (no new search, no appraisal of the trials) and one for imprecision (four small psilocybin trials): very low, the floor. 'Is associated with': the kind of trial goes with smaller improvement in comparison groups; why is not shown. Single study: one meta-analysis. The erratum (JAMA Netw Open 2025;8(9):e2536707) corrects only an author's conflict-of-interest disclosure."),
    "status": "single-study",
    "plain": "Is psilocybin a far stronger antidepressant than ordinary pills? Maybe not. A 2025 review of 17 depression trials compared 4 trials of psilocybin, 2 of esketamine (a nasal spray related to ketamine) and 11 of SSRI antidepressants. People given the drug improved by similar amounts in all three kinds of trial. What differed was the comparison groups: in psilocybin trials only 19 in 100 people given the comparison treatment had their depression scores halved, against 33 in 100 in SSRI trials and 42 in 100 in esketamine trials. So psilocybin looked stronger mainly because its comparison groups improved less. The authors suggest people can often tell they did not get psilocybin, but say their data cannot show why; the trials were run decades apart in different people, and there were only four small psilocybin trials. They conclude psilocybin may not be as broadly effective for depression as estimated.",
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": DAY, "change": "New answer (v65 h35, AI reader 1608): comparison groups in psilocybin, esketamine and SSRI depression trials (Hieronymus 2025)."}],
    "verification": {"status": "draft", "drafted_by": WHO, "drafted_on": DAY},
}

# ---------------------------------------------------------------- myth 2: johnson_2026 (patch to cl_psi_smoking)
J = [
    anchor("johnson_2026", "Abstract (Design, Setting, and Participants); Introduction, 2nd paragraph; Methods, 1st paragraph",
           "participants and investigators were unblinded to treatment condition",
           "Pilot randomized clinical trial at the Johns Hopkins Bayview Medical Center, Baltimore; participants and investigators were unblinded to treatment condition, with an optional crossover after the primary end point; data collected January 20, 2015, to May 8, 2023. 152 individuals screened, 82 randomized; sample size was set by funding rather than statistical considerations. An earlier open-label pilot of psilocybin for smoking cessation was run by some of the current authors (M.W.J. and A.G.R.). Registered at ClinicalTrials.gov, NCT01943994.",
           "qualifies", SRC_J),
    anchor("johnson_2026", "Methods > Participants; Methods > Eligibility Criteria",
           "Eligible volunteers were daily smokers aged 21 to 80 years",
           "Recruited through advertisements seeking cigarette smokers interested in a novel research approach to quitting smoking; no monetary compensation. Eligible: daily smokers aged 21 to 80 with more than 1 previous unsuccessful quit attempt and continued desire to quit; excluded: cardiovascular conditions such as uncontrolled hypertension, pregnancy, current or past psychotic or bipolar disorders, alcohol or drug dependence or severe major depression in the last 5 years, and other personal or family history of serious mental health concerns.",
           "qualifies", SRC_J),
    anchor("johnson_2026", "Methods > Procedures, 1st and 2nd paragraphs; Methods > Treatment Groups, 1st and 2nd paragraphs",
           "Two facilitators who were aware of treatment assignments",
           "All participants had a 13-week CBT programme; they were randomized 1:1 by the principal investigator in week 3 (urn stratification). On the target quit date in week 5 one group received psilocybin (trial conditions: 30 mg/70 kg, once) and the other began an 8- to 10-week course of nicotine patches per FDA labelling; both had counselling visits weekly through week 7 and every 2 weeks to week 13. The two facilitators who delivered the intervention were aware of treatment assignments. Patch participants could have one crossover psilocybin session after the 6-month follow-up; 12-month results are to be published separately.",
           "qualifies", SRC_J),
    anchor("johnson_2026", "Methods > Outcome Measures; Methods > Statistical Analysis",
           "Prolonged abstinence was defined as no smoking following an initial 14-day grace period",
           "Primary outcome: prolonged abstinence at 6 months (no smoking after a 14-day grace period following the target quit date); secondary: 7-day point prevalence abstinence. Abstinence determined by carbon monoxide, cotinine and timeline follow-back; carbon monoxide of 5 ppm or less and cotinine below 200 ng/mL indicated nonsmoking. Intention-to-treat analysis included all randomized participants; those who discontinued or were lost to follow-up were counted as nonabstinent.",
           "qualifies", SRC_J),
    anchor("johnson_2026", "Results, 1st paragraph; Table 1",
           "smoked a mean of 15.7 CPD and reported a median of 6 previous quit attempts",
           "82 randomized (42 psilocybin, 40 nicotine patch): mean age 47.6; 49 (59.8%) male; 73 (89.0%) White; a mean of 15.7 cigarettes a day; a median of 6 previous quit attempts; groups comparable. Table 1: bachelor's degree or higher 52 (63.4%); lifetime classic psychedelic use 53 (64.6%). 68 (82.9%) completed the 6-month follow-up (35 psilocybin, 33 patch).",
           "qualifies", SRC_J),
    anchor("johnson_2026", "Results > Smoking Cessation Outcomes, 1st paragraph",
           "17 participants (40.5%) in the psilocybin group exhibited biochemically verified prolonged abstinence",
           "At 6 months, biochemically verified prolonged abstinence: 17 (40.5%) psilocybin vs 4 (10.0%) nicotine patch (OR 6.12, 95% CI 1.99-23.26, P = .003); 7-day point prevalence abstinence: 22 (52.4%) vs 10 (25.0%) (OR 3.30, 95% CI 1.32-8.70, P = .01). Exploratory: mean observed cigarettes a day between the quit date and 6 months 1.79 vs 3.73. Editors' calculation: difference in prolonged abstinence 30.5 percentage points.",
           "supports", SRC_J),
    anchor("johnson_2026", "Results > Adverse Events, 1st paragraph; Table 2",
           "In one psilocybin administration, 0.4 mg of sublingual nitroglycerin was physician administered",
           "No serious study-related adverse events. Table 2 (40 who received each treatment): any adverse event over 6 months 37 (92.5%) psilocybin vs 33 (82.5%) patch; serious adverse event 0 vs 1 (2.5%); on the target quit date 35 (87.5%) vs 11 (27.5%), largely modest rises in blood pressure and heart rate monitored only in the psilocybin group. Elevated blood pressure (above 160 systolic or 100 diastolic) 24 (60.0%) with psilocybin; once, nitroglycerin was given by a physician to manage hypertension, with no further sequelae. Over 6 months: headache 22 (55.0%) vs 4 (10.0%); visual disturbance 6 (15.0%) vs 0; rash 0 vs 7 (17.5%); vivid dreams 0 vs 6 (15.0%); depression 12 (30.0%) vs 9 (22.5%); anxiety 9 (22.5%) vs 12 (30.0%).",
           "qualifies", SRC_J),
    anchor("johnson_2026", "Results, 1st paragraph; Discussion > Limitations, 4th paragraph",
           "psilocybin participants spent a median (range) of 29.6 (9.3-39.8) hours",
           "Psilocybin participants spent a median of 29.6 hours in treatment visits against 16.8 hours for patch participants, mainly because the psilocybin session typically lasted 8 to 9 hours and was followed by a debriefing visit. The authors say the psilocybin group's greater contact time could have contributed to increased efficacy and that future studies should equalize it.",
           "qualifies", SRC_J),
    anchor("johnson_2026", "Discussion > Limitations, 1st to 3rd paragraphs",
           "In this nonblinded study, expectancy could have contributed to positive outcomes",
           "Limitations named by the authors: nonblinded, so expectancy could have contributed; a sample low in ethnoracial diversity, highly educated and of high intelligence; 64.6% reported prior psychedelic use against 13.8% in national data, suggesting potential recruitment bias (efficacy was unrelated to prior use in exploratory analyses); both groups had CBT, so the contribution of psychotherapy is unknown; the nicotine patch was used rather than medications with somewhat greater efficacy such as varenicline and combination NRT.",
           "qualifies", SRC_J),
    anchor("johnson_2026", "Discussion, 3rd paragraph",
           "although these results require further validation due to the small sample size",
           "The patch group's rates (10% prolonged, 25% 7-day abstinence) were consistent with a meta-analysis the authors cite (about 8% and 20% for standalone NRT); the psilocybin group's odds ratio of 6.1 against the patch requires further validation because of the small sample size.",
           "qualifies", SRC_J),
]


def build_patch():
    cur = None
    for c in json.load(open(ROOT / "data/claims/psilocybin.json", encoding="utf-8")):
        if c["id"] == "cl_psi_smoking": cur = c
    old_open = "In adults who smoked at least 10 cigarettes a day and still wanted to quit after several attempts, evidence is insufficient to say whether psilocybin given by a study team within an intensive counselling programme, compared with the same programme without psilocybin (not studied: there was no comparison group), changes how many stop smoking: in one open-label pilot at Johns Hopkins (Johnson et al., 2014), 15 adults"
    new_open = ("In adults who smoked daily, had tried to quit before and still wanted to, one psilocybin session given in a clinic with 13 weeks of cognitive behavioural therapy (CBT) went with more people staying off cigarettes at 6 months than nicotine patches with the same CBT, in one small randomized trial in which everyone knew who got what. "
                "In that pilot randomized clinical trial at the Johns Hopkins Bayview Medical Center, Baltimore (Johnson, Naudé, Hendricks & Garcia-Romeu, 2026; JAMA Network Open; registered NCT01943994; data January 2015 to May 2023), 82 psychiatrically healthy adults aged 21 to 80 who smoked daily, had more than one earlier failed quit attempt and still wanted to quit (recruited through advertisements for a novel research approach to quitting, unpaid; mean age 47.6; 49 men; 73 White; 52 with a bachelor's degree or higher; a mean of 15.7 cigarettes a day and a median of 6 earlier quit attempts; 53 had used a classic psychedelic before) were randomized in week 3 to one psilocybin session on the quit date in week 5 (trial conditions: 30 mg/70 kg once, in a session typically lasting 8 to 9 hours) or an 8- to 10-week course of nicotine patches from the quit date, both with a 13-week manualized CBT programme; participants, investigators and the two facilitators who gave the counselling knew the allocation. "
                "Six months after the quit date, counting everyone randomized and anyone lost to follow-up as smoking, prolonged abstinence (no smoking after a 2-week grace period, confirmed by breath carbon monoxide of 5 ppm or less and urine cotinine below 200 ng/mL) was 17 of 42 (40.5%) with psilocybin and 4 of 40 (10.0%) with patches (odds ratio 6.12, 95% CI 1.99 to 23.26), and 7-day point-prevalence abstinence 22 of 42 (52.4%) and 10 of 40 (25.0%) (odds ratio 3.30, 1.32 to 8.70); 68 of the 82 completed the 6-month follow-up. "
                "No serious adverse event was attributed to either treatment (one serious adverse event occurred in the patch group, none with psilocybin). On the quit date 35 of 40 who received psilocybin and 11 of 40 on patches had an adverse event, largely rises in blood pressure and heart rate that were monitored only in the psilocybin group: blood pressure rose above 160 systolic or 100 diastolic in 24 of 40, and once a physician gave nitroglycerin for high blood pressure, with no further problems. Over 6 months headache affected 22 of 40 with psilocybin and 4 of 40 with patches and visual disturbance 6 of 40 with psilocybin, while rash (7 of 40) and vivid dreams (6 of 40) occurred only with patches; depression was reported by 12 and 9 and anxiety by 9 and 12 of 40. "
                "Psilocybin participants spent a median of 29.6 hours in treatment visits against 16.8 hours, and the authors say this greater contact time could have added to the effect. The authors' other limits: no blinding, so expectancy could have contributed; a sample low in ethnoracial diversity, highly educated and of high intelligence, 64.6% of whom had used psychedelics before against 13.8% in national data (possible recruitment bias); both groups had CBT, so the part played by therapy is unknown; nicotine patches rather than somewhat more effective medicines such as varenicline or combination nicotine replacement; a sample size set by funding; results that need validation in larger samples; 12-month results are to be published separately. The patch group's rates were in line with a meta-analysis the authors cite (about 8% prolonged and 20% 7-day abstinence with nicotine replacement alone; second-hand). None of these papers compared psilocybin with the same counselling without psilocybin. "
                "In an earlier open-label pilot at Johns Hopkins without a comparison group, by two of the same authors (Johnson et al., 2014), 15 adults")
    assert cur["statement"].count(old_open) == 1
    new_mag = ("Johnson et al. (2026), randomized, 82 people, intention to treat, 6 months after the quit date: prolonged abstinence 17/42 (40.5%) with psilocybin vs 4/40 (10.0%) with nicotine patches, OR 6.12 (95% CI 1.99 to 23.26), P = .003, a difference of 30.5 percentage points (editors' calculation); 7-day point prevalence 22/42 (52.4%) vs 10/40 (25.0%), OR 3.30 (1.32 to 8.70), P = .01; mean observed cigarettes a day from the quit date to 6 months 1.79 vs 3.73 (exploratory). Adverse events in the 40 who received each treatment: serious 0 vs 1; any on the quit date 35 vs 11; blood pressure above 160/100 24 with psilocybin (not measured in the patch group that day); headache over 6 months 22 vs 4; visual disturbance 6 vs 0; rash 0 vs 7; vivid dreams 0 vs 6. Treatment-visit time, median 29.6 vs 16.8 hours. "
               + cur["magnitude"])
    grade = gr("high",
               (1, "Card sc_johnson_2026 (RoB 2): some concerns. Participants, investigators and facilitators knew the allocation, so expectancy could have contributed (the authors say so), and the psilocybin group had more contact time (median 29.6 against 16.8 hours). The outcome was confirmed by breath carbon monoxide and urine cotinine and analysed by intention to treat with anyone lost counted as smoking, and the trial was registered with a prespecified primary outcome, which protects the main result. The earlier pilot (sc_johnson_2014, critical risk of bias, no comparison group) gives no estimate of effect and is reported for what happened to its 15 volunteers. Down one."),
               (0, "One randomized trial; the uncontrolled pilot points the same way but cannot be compared."),
               (0, "Not rated down: the answer is worded for the comparison made (one psilocybin session against nicotine patches, both with intensive CBT, in selected, mostly White, highly educated volunteers, 65 in 100 of whom had used psychedelics) and for 6 months; whether it lasts 'for good' is stated as not known from a controlled comparison."),
               (1, "82 people with 17 and 4 abstainers; the odds ratio's interval runs from 1.99 to 23.26. Down one."),
               (0, "Registered trial (NCT01943994); not otherwise assessable for one trial."),
               "low",
               "Rated on one randomized trial (Johnson et al., 2026): randomized evidence starts high; down one for risk of bias (open label, unequal contact time) and one for imprecision (82 people, a wide interval): low. 'Is associated with' because the certainty is low (METHODS §6.1). Status single study: one randomized trial; the earlier pilot of the same team (Johnson et al., 2014, and its follow-up, 2017) had no comparison group and is not counted as replication. The earlier pilot alone was very low. No doses are given beyond the trial conditions.")
    plain = "Can psilocybin help people quit smoking for good? In one small trial at Johns Hopkins, 82 adults who smoked had the same 13 weeks of counselling, and chance decided whether they also got one psilocybin session in a clinic or a course of nicotine patches. Six months later, breath and urine tests confirmed that 41 in 100 in the psilocybin group had stayed off cigarettes, against 10 in 100 on patches. Everyone knew which treatment they got, the psilocybin group spent more time with staff, and most volunteers were White, well educated and had used psychedelics before. During the session, psilocybin often pushed blood pressure up, and headaches were more common; one person needed medicine from a doctor for high blood pressure, and no serious side effects were linked to either treatment. An earlier study of 15 people with no comparison group found 9 confirmed not smoking about two and a half years later on average. The authors call the trial a pilot whose results need checking in bigger samples, and the results reported so far end at 6 months, so whether it works for good is not known yet."
    pop = "Johnson et al. (2026): 82 psychiatrically healthy adults aged 21 to 80 who smoked daily, had more than one earlier failed quit attempt and still wanted to quit, recruited through advertisements for a novel research approach to quitting at Johns Hopkins, unpaid (mean age 47.6; 49 men; 73 White; 52 with a bachelor's degree or higher; a mean of 15.7 cigarettes a day; a median of 6 earlier quit attempts; 53 with earlier classic psychedelic use). Earlier pilot: " + cur["population"]
    exp = "Johnson et al. (2026): one psilocybin session on the quit date in week 5 (trial conditions: 30 mg/70 kg), given in a clinic, within a 13-week manualized CBT programme, unblinded. Earlier pilot: " + cur["exposure"]
    comp = "Johnson et al. (2026): an 8- to 10-week course of nicotine patches from the quit date with the same 13-week CBT programme (randomized). Earlier pilot: " + cur["comparator"]
    outc = "Johnson et al. (2026): biochemically verified prolonged abstinence (no smoking after a 2-week grace period; carbon monoxide 5 ppm or less, cotinine below 200 ng/mL) and 7-day point-prevalence abstinence 6 months after the quit date, intention to treat with anyone lost counted as smoking; adverse events. Earlier pilot: " + cur["outcome"]
    return [{
        "claim": "cl_psi_smoking",
        "expect": {"version": "0.3.0", "relation": "insufficient-evidence"},
        "replace": [["statement", old_open, new_open],
                    ["statement", "was under way.", "was under way; its results are given above (Johnson et al., 2026)."],
                    ["statement", "Certainty: very low. Status: single study.", "Certainty: low (resting on the randomized trial). Status: single study."]],
        "set": {"plain": plain, "magnitude": new_mag, "grade": grade, "relation": "is-associated-with",
                "population": pop, "exposure": exp, "comparator": comp, "outcome": outc},
        "evidence_add": J,
        "bump": "minor",
        "change": "v65 h35 (writer 1608): added the pilot randomized trial of one psilocybin session against nicotine patches, both with CBT (Johnson et al., 2026): verified prolonged abstinence at 6 months 17/42 against 4/40; side effects and the authors' limits. Relation insufficient evidence to is associated with; certainty very low to low (one randomized trial); status single study; plain rewritten.",
    }]


# ---------------------------------------------------------------- lines
simple = {"claims": {
    "cl_mdma_ultimatum_punish": {
        "q": "Do ecstasy and magic mushrooms make people more forgiving?",
        "topic": "Myths and facts", "myth_section": "m-psychedelics", "pages": ["mdma", "psilocybin"],
        "short": "In a lab money game, a little: men on MDMA or psilocybin turned down unfair offers less often, and on MDMA they shared more.",
        "but": "Two small studies of men in a laboratory game; the psilocybin study had no dummy pill, and forgiveness itself was not measured.",
        "how": [
            "In the game, a player can take a share of money someone offers or turn it down so neither gets anything; turning down unfair offers is seen as punishing the other player.",
            "On MDMA, 20 men turned down unfair offers made to them less often than on a dummy pill, and offered others about 56% of the money instead of 48%.",
            "On psilocybin, 19 men turned down unfair offers less often than on a drug-free day, including offers they were told came at random from a computer.",
            "All the men had used the drug before and liked it; the authors say this, the men-only samples and dummy pills people can see through limit the results.",
        ],
        "how_src": [["gabay_2018"], ["gabay_2018"], ["gabay_2018"], ["gabay_2018"]],
        "rate": "Two small laboratory studies from one team, about 20 men each, playing a money game; the psilocybin study had no dummy pill and always came second, so the result is very uncertain.",
    },
    "cl_psi_smoking": {
        "q": "Can psilocybin help people quit smoking for good?",
        "topic": "Myths and facts", "myth_section": "m-psychedelics", "pages": ["psilocybin", "nicotine"],
        "short": "Maybe: in a small trial, 41 in 100 smokers given one psilocybin session stayed off cigarettes for 6 months, against 10 in 100 on nicotine patches.",
        "but": "Everyone knew who got what, the psilocybin group spent more time with staff, and results so far end at 6 months.",
        "how": [
            "At Johns Hopkins, 82 adults who smoked and wanted to quit had the same counselling; chance decided whether they also got one psilocybin session or nicotine patches.",
            "Breath and urine tests checked the results, and anyone who dropped out counted as smoking. At 6 months, 52 in 100 on psilocybin and 25 in 100 on patches had not smoked in the past week.",
            "During the session psilocybin often raised blood pressure, and headaches were more common; one person needed medicine from a doctor for high blood pressure. No serious side effects were linked to either treatment.",
            "Most volunteers were White, highly educated and had used psychedelics before; the authors call it a pilot. An earlier study of 15 people with no comparison group found 9 confirmed not smoking about two and a half years later.",
        ],
        "how_src": [["johnson_2026"], ["johnson_2026"], ["johnson_2026"], ["johnson_2026", "johnson_2014", "johnson_2017"]],
        "rate": "One small trial of 82 people in which everyone knew who got what and the psilocybin group had more staff time, against nicotine patches rather than stronger quit medicines; an earlier study had no comparison group.",
    },
    "cl_psi_control_groups": {
        "q": "Is psilocybin a far stronger antidepressant than ordinary pills?",
        "topic": "Myths and facts", "myth_section": "m-psychedelics", "pages": ["psilocybin", "ketamine"],
        "short": "Maybe not: across 17 trials, people on psilocybin improved about as much as people on SSRIs; its bigger lead came from comparison groups improving less.",
        "but": "This compares different trials, people and decades, with only four small psilocybin trials; it cannot show why the comparison groups did worse.",
        "how": [
            "People given psilocybin, esketamine (a nasal spray related to ketamine) or SSRI antidepressants improved by similar amounts in their own trials.",
            "Only 19 in 100 people given the comparison treatment in psilocybin trials had their depression scores halved, against 33 in 100 in SSRI trials and 42 in 100 in esketamine trials.",
            "The authors suggest people may tell they did not get psilocybin, so the comparison works more like a waiting list, but say their data cannot show why.",
            "They conclude psilocybin may not be as broadly effective for depression as estimated.",
        ],
        "how_src": [["hieronymus_2025"], ["hieronymus_2025"], ["hieronymus_2025"], ["hieronymus_2025"]],
        "rate": "One review comparing groups across different trials run decades apart, with only four small psilocybin trials, so other differences between the trials could explain the gap.",
    },
}, "tf": {
    "mdma": [
        {"claim": "cl_mdma_ultimatum_punish", "statement": "In a lab study, men on MDMA turned down unfair money offers less often than on a dummy pill.", "answer": True,
         "why": "Twenty men played a money game on both days. On MDMA they also offered others more of the money."},
        {"claim": "cl_mdma_ultimatum_punish", "statement": "In the lab study, men on MDMA clearly turned down unfair offers less often even when deciding for someone else.", "answer": False,
         "why": "When deciding for a third person, the drop was not clear and could be chance. The authors call for a bigger study."},
    ],
    "psilocybin": [
        {"claim": "cl_mdma_ultimatum_punish", "statement": "In a small study, men on psilocybin turned down unfair money offers less often than on a drug-free day.", "answer": True,
         "why": "Nineteen men played a lab money game. There was no dummy pill, and the psilocybin day always came second."},
        {"claim": "cl_mdma_ultimatum_punish", "statement": "Research has shown that magic mushrooms make people more forgiving in daily life.", "answer": False,
         "why": "The study read here measured choices in a lab money game, not forgiveness. All 19 were men who had used psychedelics before."},
        {"claim": "cl_psi_smoking", "statement": "In a small trial, smokers given one psilocybin session more often stayed off cigarettes for 6 months than smokers on nicotine patches.", "answer": True,
         "why": "41 in 100 against 10 in 100, checked by breath and urine tests. Everyone knew which treatment they got."},
        {"claim": "cl_psi_smoking", "statement": "Psilocybin has been proven to help people stop smoking for good.", "answer": False,
         "why": "One small open trial followed people for 6 months, and an earlier study of 15 had no comparison group. The authors say the results need checking in bigger samples."},
        {"claim": "cl_psi_control_groups", "statement": "In psilocybin depression trials, people given the comparison treatment improved less than people given dummy pills in SSRI trials.", "answer": True,
         "why": "19 in 100 had their scores halved, against 33 in 100 in SSRI trials. Why is not known."},
        {"claim": "cl_psi_control_groups", "statement": "In trials, people given psilocybin improved far more than people given SSRI antidepressants in theirs.", "answer": False,
         "why": "In one review, both drug groups improved by similar amounts. Psilocybin's bigger lead came from its comparison groups improving less."},
    ],
    "nicotine": [
        {"claim": "cl_psi_smoking", "statement": "In one trial, 10 in 100 smokers given nicotine patches with counselling stayed off cigarettes for 6 months.", "answer": True,
         "why": "The authors say this is in line with earlier research. In that small trial, psilocybin with the same counselling did better."},
        {"claim": "cl_psi_smoking", "statement": "The psilocybin trial compared it with the strongest quit-smoking medicines.", "answer": False,
         "why": "It compared psilocybin with nicotine patches. The authors note that varenicline and combined nicotine replacement work somewhat better than patches."},
    ],
    "ketamine": [
        {"claim": "cl_psi_control_groups", "statement": "In esketamine depression trials, comparison groups improved about as much as in SSRI trials.", "answer": True,
         "why": "In one review, 42 in 100 people in esketamine trials' comparison groups had their scores halved, against 33 in 100 in SSRI trials."},
        {"claim": "cl_psi_control_groups", "statement": "Comparison groups in esketamine trials improved as little as those in psilocybin trials.", "answer": False,
         "why": "In one review, 42 in 100 in esketamine trials' comparison groups had their scores halved, against 19 in 100 in psilocybin trials."},
    ],
}}


# ---------------------------------------------------------------- slim cards
def card(cid, sub, ref, design, detail, can, cannot, sample, exposure, comparison, outcomes, analysis, gap, repl, funding, settle, rob, kf, src):
    return {"id": cid, "substance": sub, "reference": ref, "design": design, "design_detail": detail, "can_establish": can,
            "cannot_establish": cannot, "sample": sample, "exposure": exposure, "comparison": comparison, "outcomes": outcomes,
            "analysis": analysis, "interpretation_gap": gap, "replication": repl, "funding": funding, "what_would_settle_it": settle,
            "risk_of_bias": rob, "key_findings": [{"finding": f, "page": "PMC HTML", "locator": l} for f, l in kf],
            "verification": {"status": "first-pass", "first_pass_by": WHO, "first_pass_on": DAY, "source_read": src}}


cards = {
    "data/study-cards/_incoming/mdma/sc_gabay_2018.json": card(
        "sc_gabay_2018", "mdma", "gabay_2018", "human-laboratory",
        "Two laboratory studies in one paper: MDMA vs placebo, double-blind, crossover, counterbalanced (20 men); psilocybin open-label (intravenous) vs an earlier drug-free day, not counterbalanced (19 men analysed); Ultimatum Game rejection of unfair offers and offers made.",
        "Whether, in a laboratory money game, men who had used these drugs turned down unfair offers less often on MDMA (vs placebo) or psilocybin (vs a drug-free day).",
        "Effects on forgiveness or behaviour in daily life, in women, or in people without positive past experience of the drug; for psilocybin, a drug effect separate from order and expectation.",
        {"n_total": 39, "recruitment": "Men from the community with earlier experience of the study drug.", "selection_effects": "Men only; only people with positive past drug experiences (an ethical requirement)."},
        {"measurement": "MDMA or placebo; psilocybin given by the study team (trial conditions only).", "polysubstance": "Not reported."},
        {"controls": "Placebo day (MDMA); drug-free screening day (psilocybin).", "unmeasured_premorbid": "Not applicable (within-person)."},
        {"instruments": "Ultimatum Game (first-person, third-party, computer offers); reward-sensitivity task; Social Value Orientation; Social Reward Questionnaire.",
         "operationalization": "Rejection of unfair (10-20%) offers; mean offer as proposer.", "n_outcomes_tested": 6, "multiplicity_correction": "Bonferroni for Ultimatum Game contrasts."},
        {"effect_sizes": "MDMA: OR 0.57 (first-person), 0.68 (third-party, p = 0.057), 0.85 (computer); offer 55.7% vs 48.2%, d = 0.82. Psilocybin: OR 0.48 (person), 0.30 (computer).", "preregistration": "unknown"},
        {"results_show": "Fewer rejections of unfair offers made to oneself on both drugs; MDMA raised offers; psilocybin also lowered rejections of computer offers.",
         "claimed": "The drugs reduce costly punishment by shifting 'social reward' towards concern for partners.", "gap_assessment": "minor"},
        {"status": "not-attempted"},
        {"funder": "An Institute of Psychiatry, Psychology & Neuroscience-Medical Research Council Excellence award supported the first author (acknowledgements); study funding is not stated in the PMC text read.", "declared_conflicts": "Not stated in the PMC text read."},
        "Larger placebo-controlled, randomized studies including women and people without earlier drug experience, with active placebos and real-life measures.",
        {"instrument": "RoB 2", "domains": [
            {"domain": "Randomization process", "judgment": "high", "note": "Psilocybin: fixed order (drug-free day first); MDMA counterbalanced, method not described."},
            {"domain": "Deviations from intended interventions", "judgment": "high", "note": "Psilocybin open-label; inert placebo for MDMA likely recognised."},
            {"domain": "Missing outcome data", "judgment": "low", "note": "One of 20 missing in the psilocybin study."},
            {"domain": "Measurement of the outcome", "judgment": "some-concerns", "note": "Behavioural task; participants deceived about offers and pay."},
            {"domain": "Selection of the reported result", "judgment": "some-concerns", "note": "Hypotheses stated; no registration mentioned; abstract and Results give different psilocybin odds ratios."}],
         "overall": "high", "reasoning": "The MDMA study is a reasonable crossover; the psilocybin comparison is open-label and order-confounded."},
        [("MDMA study: 20 men completed; double-blind, placebo-controlled, crossover, counterbalanced.", "Study two > Methods > Participants; Experimental procedures"),
         ("MDMA: rejection of unfair first-person offers OR 0.57 (0.41-0.80); third-party OR 0.68 (0.45-1.01), p = 0.057; computer OR 0.85.", "Study two > Results > The Ultimatum Game, 3rd paragraph"),
         ("MDMA: mean offer 55.7% vs 48.2% on placebo, d = 0.82.", "Study two > Results > The Ultimatum Game, 5th paragraph"),
         ("MDMA: no change in reward sensitivity or SVO; prosocial interactions subscale rose; post hoc link with fall in rejections R2 = 0.248.", "Study two > Results > Reward sensitivity task; Questionnaires"),
         ("Psilocybin: open-label vs drug-free day; 19 analysed; rejections of unfair offers from a person OR 0.48, from a computer OR 0.30 (abstract gives 0.42).", "Study one > Methods; Results"),
         ("Limits: open-label psilocybin without counterbalancing; inert placebos do not blind; men only; prior positive drug experience.", "Discussion, 14th, 17th and 18th paragraphs")],
        SRC_G),
    "data/study-cards/_incoming/psilocybin/sc_hieronymus_2025.json": card(
        "sc_hieronymus_2025", "psilocybin", "hieronymus_2025", "meta-analysis",
        "Meta-analysis (random effects, meta-regression by trial type) of control and active arms of 17 double-blind depression trials (4 psilocybin, 2 esketamine, 11 SSRI) taken from three earlier reviews; MADRS up to 6 weeks.",
        "Whether comparison groups in psilocybin depression trials improved less than those in esketamine and SSRI trials, and whether drug arms differed.",
        "Why the comparison groups differed (unblinding, recruitment, era or other differences), or psilocybin's true effect.",
        {"n_total": 4960, "recruitment": "Trials from a psilocybin meta-analysis, an FDA esketamine review and an SSRI individual-participant meta-analysis.", "selection_effects": "No new search; adults 18 to 65; crossover and under-2-week trials excluded."},
        {"measurement": "Assignment to control treatment in each kind of trial.", "polysubstance": "Not applicable."},
        {"controls": "Control arms of esketamine and SSRI trials.", "unmeasured_premorbid": "Patient make-up, era, funding and sites differ between trial types."},
        {"instruments": "MADRS.", "operationalization": "Standardized mean change, standardized mean difference, response (score halved), dropout.", "n_outcomes_tested": 5, "multiplicity_correction": "None reported."},
        {"effect_sizes": "Control SMC 0.50 psilocybin, 1.12 esketamine, 1.00 SSRI (P = .005); active 1.21, 1.43, 1.28 (P = .55); control response 19%, 42%, 33%.", "preregistration": "none"},
        {"results_show": "Comparison groups in psilocybin trials improved less; drug arms similar.",
         "claimed": "Psilocybin may not be as broadly effective as estimated; its acute effects may be overestimated.", "gap_assessment": "minor"},
        {"status": "not-attempted"},
        {"funder": "Not stated in the PMC text read.", "declared_conflicts": "Not stated in the PMC text read; an erratum (2025) corrected one author's conflict-of-interest disclosure."},
        "Trials of psilocybin with several control treatments, blinding checks, and participants with positive expectations of the control treatment too.",
        {"instrument": "AMSTAR 2", "domains": [
            {"domain": "Protocol registered before the review", "judgment": "no", "note": "None mentioned."},
            {"domain": "Comprehensive literature search", "judgment": "no", "note": "Trials taken from three earlier reviews."},
            {"domain": "Duplicate data extraction", "judgment": "yes", "note": "Three authors independently."},
            {"domain": "Risk of bias of included studies assessed", "judgment": "no", "note": "Not assessed."},
            {"domain": "Appropriate meta-analytic methods", "judgment": "partial-yes", "note": "Random effects; indirect comparison by design."}],
         "overall": "critically-low", "reasoning": "A deliberate indirect comparison of trials from earlier reviews without its own search or appraisal; useful for the pattern, not its cause."},
        [("17 trials: 4 psilocybin (373), 2 esketamine (573), 11 SSRI (4014); years conducted in Table 1.", "Results, 1st paragraph; Table 1"),
         ("Control SMC 0.50, 1.12, 1.00; active 1.21, 1.43, 1.28; SMD 0.70, 0.30, 0.27; moderator P = .005 (control), .55 (active).", "Results, 2nd paragraph"),
         ("Response, control 19%, 42%, 33%; active 48%, 52%, 46%; dropout 5/11%, 12/8%, 32/35%.", "Results, 3rd paragraph; Table 2"),
         ("Analyses indirect; unblinding not assessed in the trials; era and other differences cannot be separated.", "Discussion, 3rd to 5th paragraphs"),
         ("Psilocybin may not be as broadly effective as estimated.", "Discussion, 10th paragraph")],
        SRC_H),
    "data/study-cards/_incoming/psilocybin/sc_johnson_2026.json": card(
        "sc_johnson_2026", "psilocybin", "johnson_2026", "rct",
        "Open-label pilot randomized trial, Johns Hopkins, 2015-2023: one psilocybin session vs an 8- to 10-week nicotine patch course, both with 13-week CBT; 82 adults who smoked; primary outcome verified prolonged abstinence at 6 months.",
        "Whether one psilocybin session with CBT gave more verified abstinence at 6 months than nicotine patches with CBT in these volunteers.",
        "Effects beyond 6 months, psilocybin without CBT, effects free of expectancy and extra contact time, or effects against stronger medicines.",
        {"n_total": 82, "recruitment": "Advertisements for a novel research approach to quitting; unpaid.", "selection_effects": "Mostly White, highly educated; 64.6% with prior psychedelic use."},
        {"measurement": "One psilocybin session in a clinic (trial conditions only).", "polysubstance": "Exclusions for recent drug or alcohol dependence."},
        {"controls": "Nicotine patch with the same CBT (randomized, urn stratification).", "unmeasured_premorbid": "Not applicable (randomized)."},
        {"instruments": "Breath carbon monoxide, urine cotinine, timeline follow-back.", "operationalization": "Prolonged abstinence after a 2-week grace period; 7-day point prevalence.", "n_outcomes_tested": 3, "multiplicity_correction": "None reported."},
        {"effect_sizes": "Prolonged abstinence 40.5% vs 10.0%, OR 6.12 (1.99-23.26); 7-day 52.4% vs 25.0%, OR 3.30 (1.32-8.70).", "preregistration": "registered"},
        {"results_show": "More verified abstinence at 6 months with psilocybin than patches, in an open-label pilot.",
         "claimed": "Psilocybin significantly increased long-term abstinence and should move forward towards FDA approval.", "gap_assessment": "minor"},
        {"status": "not-attempted"},
        {"funder": "Not stated in the PMC text read (the authors mention modest grant support).", "declared_conflicts": "Not stated in the PMC text read."},
        "Larger blinded or active-comparator trials with equal contact time, longer follow-up and more diverse participants.",
        {"instrument": "RoB 2", "domains": [
            {"domain": "Randomization process", "judgment": "some-concerns", "note": "Urn stratification by the principal investigator; concealment not described."},
            {"domain": "Deviations from intended interventions", "judgment": "some-concerns", "note": "Open-label; more contact time with psilocybin."},
            {"domain": "Missing outcome data", "judgment": "low", "note": "Intention to treat; lost counted as smoking; 82.9% followed up."},
            {"domain": "Measurement of the outcome", "judgment": "low", "note": "Biochemically verified."},
            {"domain": "Selection of the reported result", "judgment": "low", "note": "Registered, prespecified primary outcome."}],
         "overall": "some-concerns", "reasoning": "A registered randomized trial with verified outcomes, weakened by open label and unequal contact time."},
        [("Pilot RCT, unblinded, Johns Hopkins Bayview, 2015-2023; 152 screened, 82 randomized; NCT01943994.", "Abstract; Methods, 1st paragraph"),
         ("Psilocybin once on the quit date vs nicotine patches; both 13-week CBT; facilitators aware of allocation.", "Methods > Procedures; Treatment Groups"),
         ("82 randomized: mean age 47.6, 49 male, 73 White, 15.7 cigarettes a day; 64.6% prior psychedelic use.", "Results, 1st paragraph; Table 1"),
         ("Prolonged abstinence 17 (40.5%) vs 4 (10.0%), OR 6.12; 7-day 22 (52.4%) vs 10 (25.0%), OR 3.30.", "Results > Smoking Cessation Outcomes"),
         ("No serious study-related adverse events; elevated blood pressure 24 of 40 with psilocybin; headache 22 vs 4; nitroglycerin once.", "Results > Adverse Events; Table 2"),
         ("Limits: nonblinded, expectancy; low diversity; prior psychedelic use; CBT in both; patch comparator; more contact time.", "Discussion > Limitations")],
        SRC_J),
}

if __name__ == "__main__":
    dump("data/claims/_incoming/v65_w1608.json", [cl_g, cl_h])
    dump("data/claims/_incoming/patch_v65_w1608.json", build_patch())
    dump("data/verification/v65/h35/w1608_simple.json", simple)
    for p, c in cards.items(): dump(p, c)
    print("written")
