"""Writer 1509, batch h33: builds the claims, slim cards and plain lines for three myths. Run: python3 -I <this file> (from the repo root)."""
import json, pathlib

ROOT = pathlib.Path(".")
D = "2026-12-18"
W = "AI reader 1509 (v65 writer)"
LOC = W + ", from the PMC full text"


def A(ref, sr, locator, locate, extracted, role="supports"):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate,
            "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": LOC, "located_on": D,
            "source_read": sr}


def G(start, rob, inc, ind, imp, pub, certainty, reasoning, large=(0, None)):
    def d(x):
        lv, note = x
        o = {"levels": lv}
        if note:
            o["note"] = note
        return o
    return {"starting_level": start, "domains": {"risk_of_bias": d(rob), "inconsistency": d(inc), "indirectness": d(ind),
            "imprecision": d(imp), "publication_bias": d(pub), "large_effect": d(large), "dose_response": {"levels": 0},
            "plausible_confounding": {"levels": 0}}, "certainty": certainty, "reasoning": reasoning}


def V(desc):
    return {"status": "draft", "drafted_by": W, "drafted_on": D}


# ---------------------------------------------------------------- 1. cancer warning labels (hobin_2020)
SR_H = "PMC full text PMC7201213 (Journal of Studies on Alcohol and Drugs), all sections and Tables 1 to 3 read as prepared text"
R = "hobin_2020"
c1 = {
 "id": "cl_alc_cancer_warning_labels",
 "substance": "alcohol",
 "section": 11,
 "statement": (
  "In a real-world study in two cities of northern Canada (Hobin et al., 2020; Journal of Studies on Alcohol and Drugs; a pre–post "
  "quasi-experiment with a comparison site, not randomized; funded by Health Canada), cancer warning labels put on alcohol containers in the "
  "one government liquor store of Whitehorse, Yukon, from 20 November 2017 were stopped after one month of a planned eight, when the government "
  "of the intervention site halted its part in the study owing to significant pressure from representatives of Canada's national alcohol "
  "producers; about 47,000 cancer labels had been applied. Even so, drinkers surveyed at that store were far more likely afterwards to recall a "
  "cancer warning than drinkers at the two government liquor stores of Yellowknife, Northwest Territories, which kept their usual labels. From "
  "the survey four months before the labels to the one two months after they stopped, the share recalling the cancer warning without a prompt "
  "rose by 24.2 percentage points in Whitehorse against 0.6 in Yellowknife (adjusted odds ratio for the difference 32.7, 95% CI 5.4 to 197.7), "
  "and with a prompt by 35.7 against 4.1 (6.2, 3.6 to 10.9); six months after the labels stopped the rises were 12.6 against 1.6 (8.8, 1.6 to "
  "49.4) and 23.7 against 4.6 (3.5, 2.0 to 6.2). Two months after, almost 25% of participants exposed to the labels recalled the warning "
  "unprompted and 43% when prompted. Knowledge that drinking alcohol can cause breast cancer was low before the labels (25.6% in Whitehorse, "
  "23.0% in Yellowknife) and rose in both cities; the rise was only slightly larger in Whitehorse (12.1 against 11.6 points at two months, AOR "
  "1.1, 0.7 to 1.5; 16.0 against 11.4 at six months, AOR 1.1, 0.7 to 1.6), a difference that did not reach statistical significance. The authors "
  "attribute that to the shortened labelling, small samples and national and international media coverage of the industry's efforts to stop the "
  "labels, which likely raised knowledge in the comparison city. Across the surveys, drinkers who recalled the cancer message had 2.3 times the "
  "odds of knowing that alcohol can cause cancer (95% CI 1.9 to 2.7), and in every survey most drinkers in both cities agreed or strongly agreed "
  "that alcohol containers should carry warnings about diseases such as cancer (51.6% to 61.3%). As background, the paper states, from the "
  "International Agency for Research on Cancer (second-hand), that the ethanol in alcoholic drinks has been classed as a Group 1 carcinogen since "
  "1988 and is causally linked to cancers in at least seven sites, including the colon and breast. Limits: one intervention store and one "
  "comparison city, not randomized; the labels ran one month, and the in-store posters, point-of-sale materials and radio spots planned with "
  "them never ran; the cancer label came with a drinking-guidelines label, and from April 2018, before the six-month survey, guidelines and "
  "standard-drink labels without the cancer warning were back on the bottles, so the change cannot be put on the cancer label alone, as the "
  "authors say; survey response rates were 8.9% and 8.0%, and 53.2% and 47.5% of participants stayed for the later surveys; drinkers were "
  "recruited leaving liquor stores, so they represent people buying alcohol there, not the whole population; knowledge was one question, about "
  "breast cancer; and recall and knowledge are not drinking, which this paper did not report as an outcome. Certainty: very low. Status: single study."),
 "plain": (
  "Would a cancer warning on alcohol bottles make any difference? In one Canadian city, yes, for remembering it. Labels saying alcohol can cause "
  "cancer went on bottles in the one government liquor store of Whitehorse, and were stopped after one month, after pressure from Canada's big "
  "alcohol makers. Even so, two months later about a quarter of the drinkers surveyed there remembered the cancer warning without being asked, "
  "far more than in a similar city without the labels, and six months later they still did more often. Knowing that alcohol can cause cancer "
  "rose in both cities, only a little more where the labels were, perhaps because news of the industry's push reached both. Alcohol is a known "
  "cause of several cancers, including bowel and breast cancer. This was one store, labels for one month and a survey few people answered, and "
  "it did not measure whether people drank less."),
 "population": ("2,049 adult current drinkers (19 or older, at least one drink in the past 30 days; 1,056 male) recruited leaving government "
                "liquor stores in Whitehorse, Yukon (1,233) and Yellowknife, Northwest Territories (816), surveyed in 2017 and 2018"),
 "exposure": ("Cancer warning labels (with a drinking-guidelines label) on alcohol containers in Whitehorse's one government liquor store for "
              "one month from 20 November 2017, halted after industry pressure"),
 "comparator": "Drinkers at Yellowknife's two government liquor stores, which kept their usual labels (a pregnancy warning since 1991)",
 "outcome": ("Unprompted and prompted recall of the cancer warning and knowledge that alcohol can cause (breast) cancer, two and six months "
             "after the cancer labels stopped, against four months before"),
 "relation": "is-associated-with",
 "magnitude": (
  "Difference-in-difference adjusted odds ratios (GEE; adjusted for age, ethnicity, sex, education, alcohol use and time in sample), Whitehorse "
  "against Yellowknife: unprompted recall +24.2 against +0.6 points at two months, AOR 32.7 (95% CI 5.4 to 197.7); +12.6 against +1.6 at six "
  "months, 8.8 (1.6 to 49.4); prompted recall +35.7 against +4.1, 6.2 (3.6 to 10.9); +23.7 against +4.6, 3.5 (2.0 to 6.2); knowledge +12.1 "
  "against +11.6, 1.1 (0.7 to 1.5); +16.0 against +11.4, 1.1 (0.7 to 1.6). The paper prints the changes with a % sign; they add up as "
  "percentage points (25.6 + 12.1 + 3.9 = 41.6, the printed six-month level; editors' calculation). Recall and knowledge AOR 2.3 (1.9 to 2.7); "
  "knowledge and support for labels AOR 1.6 (1.38 to 1.89)."),
 "evidence": [
  A(R, SR_H, "Method > Timing of data collections, 1st and 2nd paragraphs",
    "owing to significant pressure from representatives of Canada’s national alcohol producers",
    "The cancer warning and national drinking guidelines labels were applied to alcohol containers in the intervention site's liquor store from "
    "November 20, 2017; only 1 month into the 8-month intervention period the government for the intervention site halted its participation "
    "owing to significant pressure from representatives of Canada's national alcohol producers and stopped applying labels. About 47,000 cancer "
    "warning labels and 53,000 drinking-guidelines labels were applied within the 1-month period. From April 12, 2018 the guidelines labels, and "
    "from May 28, 2018 to July 31, 2018 the standard drink labels, were applied again, with the cancer warning excluded; the in-store posters, "
    "point-of-sale materials and radio spots were never implemented, owing to industry interference."),
  A(R, SR_H, "Method > Study design, 1st paragraph; Method > Recruitment and survey procedures, 1st paragraph; Method > Participants, 1st paragraph; Acknowledgments, funding note",
    "A pre–post quasi-experimental study with comparison group was designed",
    "Pre–post quasi-experimental study with a comparison group. Intervention site: Whitehorse, Yukon, one government-owned liquor store; "
    "comparison site: Yellowknife, Northwest Territories, two government-owned liquor stores that continued usual labelling; both had used labels "
    "on the risk of drinking while pregnant since 1991. A cohort of adult drinkers was recruited as customers left the liquor stores, by an "
    "intercept technique, and replenished at later waves; eligible: of legal drinking age (19 or older), residents, current drinkers (one or "
    "more drinks in the past 30 days), buying alcohol at the store, not pregnant or breastfeeding. Funded by a Health Canada Substance Use and "
    "Addictions Program grant."),
  A(R, SR_H, "Results, 1st paragraph; Table 1",
    "response rates were 8.9% in the intervention and 8.0% in the comparison sites",
    "2,049 unique participants completed at least one of the three surveys (1,233 at the intervention site, 816 at the comparison site). "
    "Response rates (AAPOR #4) were 8.9% (intervention) and 8.0% (comparison); 53.2% of participants were retained at Wave 2 and 47.5% at Wave 3.",
    role="qualifies"),
  A(R, SR_H, "Results, 3rd paragraph; Table 3, rows 'Unprompted recall of cancer warning' and 'Prompted recall of cancer warning', 'Intervention vs. comparison site' comparisons",
    "Unprompted recall of the cancer warning message increased to a greater extent between Wave 1",
    "Unprompted recall of the cancer warning rose more in the intervention than the comparison site between Wave 1 (before the label) and "
    "Wave 2 (2 months after it was stopped): +24.2% against 0.6%, adjusted odds ratio 32.7 (95% CI 5.4 to 197.7); and between Wave 1 and Wave 3 "
    "(6 months after it was stopped): +12.6% against +1.6%, AOR 8.8 (1.6 to 49.4). Prompted recall: +35.7% against 4.1%, AOR 6.2 (3.6 to 10.9); "
    "and +23.7% against +4.6%, AOR 3.5 (2.0 to 6.2). Models adjusted for age, ethnicity, sex, education, alcohol use and time in sample."),
  A(R, SR_H, "Discussion, 1st paragraph; Method > Timing of data collections, 1st paragraph",
    "almost 25% of participants exposed to the intervention recalled the cancer warning message unprompted",
    "Two months after the cancer warning labels, almost 25% of participants exposed to the intervention recalled the cancer warning message "
    "unprompted, and 43% when prompted; recall decreased 6 months after the labels were removed. Wave 1 surveys began about 4 months before the "
    "labels were applied."),
  A(R, SR_H, "Results, 4th paragraph; Table 3, row 'Knowledge of alcohol as a carcinogen', 'Intervention vs. comparison site' comparisons; Method > Measures > Knowledge of alcohol as a carcinogen, 1st paragraph",
    "Knowledge that alcohol can cause cancer was low in Wave 1 in both",
    "Knowledge, asked as whether drinking alcohol can cause breast cancer (yes against no or don't know), was low at Wave 1 in both the "
    "intervention (25.6%) and comparison (23.0%) sites and increased at Waves 2 and 3 in both. The difference-in-difference showed a 10% greater "
    "increase in the intervention site: Waves 1 to 2, +12.1% against +11.6%, AOR 1.1 (95% CI 0.7 to 1.5); Waves 1 to 3, +16.0% against 11.4%, "
    "AOR 1.1 (0.7 to 1.6)."),
  A(R, SR_H, "Discussion > Limitations, 1st paragraph; Discussion, 3rd paragraph",
    "did not reach levels of conventional statistical significance",
    "The difference-in-difference analyses of knowledge did not reach conventional statistical significance, which the authors attribute "
    "likely to small samples in both sites, with wide confidence intervals; with the shortened intervention and media contamination of the "
    "comparison site, they say these biased the results toward the null. The surge in knowledge in the comparison site can likely be explained, "
    "they write, by substantial national and international media coverage of the alcohol industry's efforts to stop the labels; measures of "
    "exposure to other alcohol information showed no measurable difference between sites.", role="qualifies"),
  A(R, SR_H, "Results, 5th and 7th paragraphs",
    "those who recalled the cancer message had 2.3 greater odds of knowing",
    "Across the three waves, those who recalled the cancer message, unprompted or prompted, had 2.3 greater odds of knowing alcohol can cause "
    "cancer (AOR 2.3, 95% CI 1.9 to 2.7), adjusted for sociodemographics and other covariates. Most participants agreed or strongly agreed with "
    "health warning labels on alcohol containers: intervention site 57.4%, 57.3% and 61.3% at Waves 1 to 3; comparison site 53.7%, 51.6% and "
    "53.7%. Those who knew alcohol can cause cancer were more likely to support the labels (AOR 1.6, 95% CI 1.38 to 1.89)."),
  A(R, SR_H, "Introduction (untitled main text), 1st paragraph",
    "has been classified as a Group 1 carcinogen (the highest category of risk) since 1988",
    "As background, citing the International Agency for Research on Cancer (second-hand): the ethanol in alcoholic beverages has been classified "
    "as a Group 1 carcinogen, the highest category of risk, since 1988, and is confirmed to be causally related to malignant tumours in at least "
    "seven sites, including cancers of the colon and breast.", role="qualifies"),
  A(R, SR_H, "Discussion > Limitations, 2nd paragraph",
    "it is difficult to attribute the changes in consumer knowledge of the link",
    "The study cannot give representative estimates of the population, since participants were recruited from liquor stores in city centres "
    "(broadly representative of people buying alcohol in those cities, biased toward heavier drinkers). Only one measure, specific to breast "
    "cancer, tested knowledge. Because the intervention had three complementary label messages, it is difficult to attribute the changes in "
    "knowledge solely to the cancer warning.", role="qualifies"),
 ],
 "grade": G("low",
   (1, "Non-randomized comparison of one store with two others; labelling stopped after one month and the planned campaign never ran; response "
       "rates 8.9% and 8.0% and about half kept at later surveys; the comparison city was likely contaminated by media coverage; recall asked "
       "after a question on noticing labels."),
   (0, "Not rated: one study."),
   (0, "Recall and knowledge, not drinking or cancer; drinkers buying at government liquor stores in two northern Canadian cities."),
   (0, "Recall: intervals wide but far from no effect. Knowledge: interval from a 30% decrease to a 50%–60% increase in odds, stated as not significant."),
   (0, "Not assessed for a single study."),
   "very-low",
   "A non-randomized real-world comparison starts low; one level off for risk of bias (labels stopped early, low response, losses between "
   "surveys, contamination of the comparison city), giving very low. Rated as worded: the recall difference is large and its interval excludes "
   "no effect; the knowledge difference is small and not significant, and the claim says so. Status single-study."),
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "Drafted by AI reader 1509 (v65 writer) from Hobin et al. (2020), read in full from the PMC full text; anchors ai-located."}],
 "verification": V(""),
}

# ---------------------------------------------------------------- 2. lower drink-drive limit (haghpanahan_2019)
SR_G = "PMC full text PMC6346081 (The Lancet), all sections and Tables 1 and 2 read as prepared text"
R = "haghpanahan_2019"
c2 = {
 "id": "cl_alc_drink_drive_limit",
 "substance": "alcohol",
 "section": 11,
 "statement": (
  "In Scotland, lowering the legal blood alcohol limit for drivers on 5 December 2014 (study conditions: from 0.08 to 0.05 g/dL), with no "
  "additional police enforcement and no random breath testing, was not followed by a detectable fall in road traffic accidents over the next two "
  "years, in a natural experiment using police records of accidents from 1 January 2013 to 31 December 2016, with England and Wales, where the "
  "limit did not change, as the comparison (Haghpanahan et al., 2019; The Lancet; observational comparative interrupted time series; funded by "
  "the UK National Institute for Health Research Public Health Research Programme; one author reports grants from the Scottish Government during "
  "the study). Within Scotland, weekly accident rates per traffic count did not change detectably after adjustment for season and underlying "
  "trend (rate ratio 1.01, 95% CI 0.94 to 1.08) or also for drivers' age, sex and deprivation (1.00, 0.96 to 1.06). Relative to England and "
  "Wales, Scotland's rate did not fall either: 1.07 (0.98 to 1.17; p = 0.10, not significant), and in the model also adjusted for drivers' "
  "characteristics a significant 7% relative increase (1.07, 1.02 to 1.13), while accident rates in England and Wales fell over the same time "
  "(0.94, 0.89 to 0.99). Outcomes the authors chose as more likely to result from drink driving showed no detectable change either: serious or "
  "fatal accident rates relative to England and Wales 1.04 (0.90 to 1.19), and single-vehicle night-time accident counts within Scotland 0.99 "
  "(0.87 to 1.15). Alcohol sold in bars and restaurants fell by 0.7% (−0.8 to −0.5), while alcohol sold in shops and supermarkets, about three "
  "quarters of sales (73% in 2017), did not change detectably (−0.3%, −1.7 to 1.1). The authors state that their 95% CIs exclude effects of the "
  "size reported by earlier studies, which they summarize (second-hand): after the same change in the early 1980s, falls of 7% in severe and 8% "
  "in fatal accidents in New South Wales and of 14% and 18% in Queensland, and, across 15 European countries in 1991–2003, a 7.4% fall in road "
  "deaths per distance driven with limits of 0.05 g/dL or lower, which shrank to 4.3% and lost significance once random breath testing was taken "
  "into account. Their most plausible explanation is that the lower limit was not enforced or publicised enough: English police data show 25% "
  "fewer breath tests in 2015 than in 2011, and Scotland's initial public education and media campaign was not kept up; they also suggest that "
  "most drink-driving accidents may be caused by people who ignore the law whatever the limit, and that large effects are harder to obtain now "
  "that roads are safer and drink driving is less socially acceptable. None of this says alcohol is harmless at the wheel: the paper's "
  "background cites a dose-response relation between blood alcohol and accidents, with the odds of fatal injury estimated to rise 1.74 times "
  "for every 0.02% increase in blood alcohol (second-hand). Limits: one country, two years, observational; the outcome was all police-recorded "
  "accidents, because alcohol-related accidents could not be counted reliably (only half of drivers in accidents are breath tested); not all "
  "accidents reach the police; traffic counters stand in for distance driven; weather and road quality were not adjusted for; and the result "
  "does not show what a lower limit with enforcement such as random breath testing would do. Certainty: low. Status: single study."),
 "plain": (
  "Does a lower drink-drive limit cut road crashes? Not on its own, in Scotland. When Scotland lowered its legal alcohol limit for drivers in "
  "December 2014, police-recorded road accidents did not fall over the next two years, compared with England and Wales, where the limit stayed "
  "the same. Serious and fatal crashes, and crashes of a single car at night, did not fall detectably either. People bought slightly less "
  "alcohol in bars, under 1% less. The change came without extra police checks or random breath tests, and the researchers think that is the "
  "most likely reason it did not work. Earlier studies elsewhere found fewer crashes after lower limits. Alcohol still raises the risk: the more "
  "alcohol in the blood, the higher the risk of a deadly crash. This was one country over two years, and the study could not count "
  "alcohol-related crashes separately."),
 "population": ("All road traffic accidents reported to the police in Scotland (34,578 in the study's driver table) and in England and Wales "
                "(527,068), weekly, 1 January 2013 to 31 December 2016; per-capita alcohol sales for adults aged 16 and older"),
 "exposure": ("Scotland's lower legal blood alcohol limit for drivers from 5 December 2014 (study conditions: 0.08 to 0.05 g/dL), without "
              "additional enforcement or random breath testing"),
 "comparator": "England and Wales, where the limit did not change, over the same weeks (a pseudo change at the same date)",
 "outcome": ("Weekly road traffic accident rates per automatic traffic count; serious or fatal accidents; single-vehicle night-time accidents; "
             "per-capita off-trade and on-trade alcohol sales"),
 "relation": "does-not-detectably-change",
 "magnitude": (
  "Table 2, Scotland: accident rates RR 1.01 (0.94 to 1.08; p = 0.77) and 1.00 (0.96 to 1.06; p = 0.73); against England and Wales 1.07 (0.98 "
  "to 1.17; p = 0.10) and, adjusted for driver characteristics, 1.07 (1.02 to 1.13; p = 0.007); England and Wales 0.94 (0.89 to 0.99) and 0.94 "
  "(0.92 to 0.96). Serious or fatal rates against England and Wales 1.04 (0.90 to 1.19; p = 0.59) and 1.04 (0.92 to 1.17; p = 0.54). "
  "Single-vehicle night-time counts, Scotland, 0.99 (0.87 to 1.15) and, adjusted, 0.99 (0.87 to 1.14). Alcohol sales, Scotland: off-trade "
  "−0.3% (−1.7 to 1.1; p = 0.71), on-trade −0.7% (−0.8 to −0.5; p < 0.0001)."),
 "evidence": [
  A(R, SR_G, "Methods > Study design, 1st paragraph; Introduction, 2nd paragraph; Methods > Procedures and outcomes, 1st paragraph; Acknowledgments (funding; declaration of interests)",
    "we used a comparative interrupted time-series design with data before and after",
    "Natural experiment with a comparative interrupted time-series design, using data before and after the lower limit came in on Dec 5, 2014: "
    "Scotland the interventional group, England and Wales, where the limit did not change, the control. Scotland reduced the limit for drivers "
    "from 0.08 g/dL to 0.05 g/dL; England and Wales kept 0.08 g/dL. Primary outcome: weekly rates of road traffic accidents reported to the "
    "police on the STATS19 form, with approximately 300 automatic traffic counters giving the denominator. Funded by the National Institute for "
    "Health Research Public Health Research Programme; one author (MR) reports grants from the Scottish Government during the conduct of the study."),
  A(R, SR_G, "Results, 3rd paragraph; Table 2, rows 'Model c' and 'Model d'",
    "was not associated with a significant change in weekly RTA rates in Scotland",
    "Between Jan 1, 2013, and Dec 31, 2016: in Scotland, weekly accident rates after the lower limit, adjusted for seasonality and trend, rate "
    "ratio 1.01 (95% CI 0.94 to 1.08; p = 0.77), and also for driver age, sex and deprivation 1.00 (0.96 to 1.06; p = 0.73). Relative to England "
    "and Wales: 1.07 (0.98 to 1.17; p = 0.10), and with driver characteristics a significant 7% increase, 1.07 (1.02 to 1.13; p = 0.007). England "
    "and Wales after the pseudo change: 0.94 (0.89 to 0.99; p = 0.02) and 0.94 (0.92 to 0.96)."),
  A(R, SR_G, "Results, 4th paragraph; Table 2, rows 'Model g', 'Model h', 'Model i' and 'Model j'; Methods > Procedures and outcomes, 2nd paragraph",
    "indicated no significant difference in the intervention effect for Scotland relative to England",
    "Serious or fatal accident rates, Scotland relative to England and Wales: 1.04 (95% CI 0.90 to 1.19; p = 0.59) adjusted for seasonality and "
    "trend, and 1.04 (0.92 to 1.17; p = 0.54) also for driver characteristics. Single-vehicle night-time accident counts in Scotland: 0.99 (0.87 "
    "to 1.15) in Table 2's model i and 0.99 (0.87 to 1.14) in model j; England and Wales 0.93 (0.88 to 0.99). The authors chose serious or fatal "
    "and single-vehicle night-time accidents as outcomes more likely to result from drink driving."),
  A(R, SR_G, "Results, 5th paragraph; Table 2, rows 'Model k (off-trade)' and 'Model l (on-trade)'; Discussion, 1st paragraph",
    "associated with no significant change in per-capita off-trade sales",
    "The change in Scotland was associated with no significant change in per-capita off-trade sales (shops and supermarkets): −0.3% (95% CI "
    "−1.7 to 1.1; p = 0.71), and a 0.7% decrease in per-capita on-trade sales (bars and restaurants): −0.7% (−0.8 to −0.5; p < 0.0001). "
    "Off-trade sales were 73% of total alcohol sales in Scotland in 2017."),
  A(R, SR_G, "Discussion, 1st paragraph; Introduction, 5th paragraph",
    "The 95% CIs of our results (table 2) do not include effect sizes",
    "The authors state that their 95% CIs do not include effect sizes of the magnitude reported by Henstridge and colleagues or Albalate. As they "
    "summarize them (second-hand): after lowering the limit from 0.08 to 0.05 g/dL, New South Wales (December, 1980) saw reductions of 7% in "
    "severe and 8% in fatal accidents and Queensland (December, 1982) 14% and 18%; across 15 European countries in 1991–2003, a limit of 0.05 g/dL "
    "or lower was associated with a 7.4% reduction in road fatality rates per distance driven (4.5% with population denominators), reduced to "
    "4.3% (3.4%) and no longer statistically significant after adjusting for random breath testing.", role="qualifies"),
  A(R, SR_G, "Discussion, 4th paragraph; Introduction, 3rd paragraph (Research in context)",
    "The most plausible explanation of our finding of no effect of the reduced",
    "The authors' most plausible explanation is that the limit was insufficiently enforced or publicised or both; the change came without "
    "additional police enforcement and without random breath testing. English police force data show 25% fewer breath tests in 2015 compared with "
    "2011, and in Scotland the initial public education and media campaign of December, 2014 was not maintained. Other explanations they give: "
    "most drink-driving accidents may be caused by people who continue to ignore the law, and larger effects seen historically may be harder to "
    "achieve now that road safety has improved and drink driving is increasingly socially unacceptable.", role="qualifies"),
  A(R, SR_G, "Introduction, 1st paragraph",
    "It has been estimated that the odds of fatal injury increase by",
    "As background (second-hand): driving under the influence of alcohol is a major risk factor for road traffic accidents, with a dose-response "
    "relation between blood alcohol concentration and accidents; the odds of fatal injury have been estimated to increase by 1.74 for every 0.02% "
    "increase in blood alcohol. In the UK in 2016 at least 6070 accidents involved a driver over the legal limit.", role="qualifies"),
  A(R, SR_G, "Discussion, 3rd paragraph",
    "we were unable to use alcohol-related RTAs as an outcome measure",
    "Limitations: alcohol-related accidents could not be used as the outcome, because blood alcohol in drivers involved is often unavailable or "
    "unreliable (in the UK only half of drivers or riders in accidents are breath tested); weather and road quality were not adjusted for; not all "
    "accidents become known to the police; traffic counters are a proxy for distance travelled, with data quality issues handled by multiple "
    "imputation.", role="qualifies"),
 ],
 "grade": G("low",
   (0, "A controlled interrupted time series with a neighbouring comparison, the same data sources on both sides and similar driver profiles; "
       "weather and road quality not adjusted for, which the authors judge unlikely to differ."),
   (0, "Not rated: one study."),
   (0, "All police-recorded accidents stand in for alcohol-related accidents, which could not be counted; the claim says so."),
   (0, "Large national data with two years either side; the intervals exclude the effects reported in earlier studies."),
   (0, "Not assessed for a single study."),
   "low",
   "An observational natural experiment starts low; no level off, as the design has a concurrent comparison and long weekly series, giving low. "
   "Rated as worded: no detectable fall in accidents after a lower limit introduced without extra enforcement, in one country over two years; "
   "not a finding that lower limits cannot work, nor that alcohol does not raise crash risk. Status single-study."),
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "Drafted by AI reader 1509 (v65 writer) from Haghpanahan et al. (2019), read in full from the PMC full text; anchors ai-located."}],
 "verification": V(""),
}

# ---------------------------------------------------------------- 3. caffeine withdrawal and belief (mills_2017)
SR_M = "PMC full text PMC5566379 (Scientific Reports), all sections and Table 1 read as prepared text"
R = "mills_2017"
c3 = {
 "id": "cl_caf_withdrawal_belief",
 "substance": "caffeine",
 "section": 8,
 "statement": (
  "In regular coffee drinkers in Sydney, Australia (93 recruited, 80 analysed after 13 were excluded for suspecting the genetic test or the "
  "stated caffeine content; average age 29.9; study conditions: at least 270 mg of caffeine a day, about three cups of coffee, mean 296.9 mg), "
  "who went without caffeine for 24 hours and were then all given a cup of decaffeinated coffee, being told the coffee was caffeinated, compared "
  "with being told truthfully that it was decaf (assigned at random; 40 in each group), went with a larger fall in self-reported withdrawal "
  "symptoms 45 minutes later: 14.6 points more on average on a 32-item caffeine withdrawal questionnaire scored 0 to 128 (F = 22.86, p < 0.001; "
  "means from 48.28 to 28.13 in the 'told caffeine' group and from 41.98 to 34.63 in the 'told decaf' group) (Mills et al., 2017; Scientific "
  "Reports; funded by the Australian Research Council; no conflicts of interest). The more strongly people believed their coffee was "
  "caffeinated, the larger the fall (3.77 points per step on a 7-point belief scale, p < 0.001). A fake genetic test made no difference: people "
  "told by phone that they carried a gene variant linked to worse withdrawal reported almost the same symptoms after 24 hours without caffeine "
  "as those told they did not (44.8 against 45.45; Bayes factor 4.87 in favour of no difference, printed as 4.78 in the Discussion). Blood "
  "pressure and a concentration test showed no effects. The paper describes caffeine withdrawal as an established syndrome; this study does not "
  "test whether withdrawal is real (the site's other answers on caffeine withdrawal cover that). Limits: one laboratory study, small groups, "
  "symptoms self-reported once, 45 minutes after a single cup; nobody was given real caffeine, so the study cannot say how belief compares with "
  "caffeine itself; symptoms also fell in the group told the truth, so part of the fall may reflect time passing or drinking a coffee at all; "
  "the decaf held trace caffeine (4 mg or less per cup, which the authors judge too little to matter); before the coffee the two groups' scores "
  "differed by chance (48.28 against 41.98, not significant); participants were misled about the study's purpose and debriefed afterwards. "
  "The authors report that an earlier study of theirs found the same effect of being told about caffeine (not read here). Certainty: low. "
  "Status: single study."),
 "plain": (
  "Does coffee ease caffeine withdrawal only because of its caffeine? Not only, in one experiment. In Sydney, 80 regular coffee drinkers went "
  "a day without caffeine, then everyone drank decaf. Those told it was normal coffee said their withdrawal symptoms, such as tiredness and "
  "headache, eased much more than those told the truth. The surer people were that the cup held caffeine, the better they said they felt. Being "
  "told they had a 'withdrawal gene', by a fake test, changed nothing. Caffeine withdrawal is real, and this study gave nobody real caffeine, so "
  "it cannot say how much the caffeine itself helps. It was one small lab study, with symptoms people reported themselves, 45 minutes after one cup."),
 "population": ("80 regular coffee drinkers in Sydney, Australia (of 93 recruited; aged 18 to 64, average 29.9), recruited through an online "
                "classifieds website and a University of Sydney careers website"),
 "exposure": "Being told that a cup of decaffeinated coffee was caffeinated, after 24 hours without caffeine",
 "comparator": "Being told truthfully that the same decaffeinated coffee was decaf",
 "outcome": "Self-reported caffeine withdrawal symptoms (Caffeine Withdrawal Symptom Questionnaire, 0 to 128) before and 45 minutes after the coffee; blood pressure; a concentration test",
 "relation": "is-associated-with",
 "magnitude": (
  "Caffeine information × time F = 22.86, p < 0.001 (partial eta squared 0.244): fall 14.6 points greater when told caffeinated; Table 1 means "
  "told caffeine 48.28 (SD 15.5) to 28.13 (SD 11.0), told decaf 41.98 (SD 17.2) to 34.63 (SD 18.4), n = 40 each. Belief: b = 3.77 (SE 0.723), "
  "t = 5.209, p < 0.001. Fake gene result before the coffee: 44.8 (SD 18.42) against 45.45 (SD 14.74), F = 0.004, p = 0.950; Bayes factor "
  "4.87 (Results) or 4.78 (Discussion). Overall fall 13.75 points."),
 "evidence": [
  A(R, SR_M, "Methods > Participants, 1st paragraph; Methods > Design, 1st paragraph; Results > Participant Characteristics, 1st paragraph; Acknowledgments",
    "Ninety-three regular coffee drinkers (38 male; average age = 29.9; range = 18–64)",
    "93 regular coffee drinkers (38 male; average age 29.9, range 18–64), paid $50, included if they consumed at least 270 mg of caffeine a day "
    "(about three 180 ml cups of coffee). 2 × 2 × (2) mixed design: genetic information (told gene-positive or gene-negative) and caffeine "
    "information (told caffeine or told decaf) between subjects, time (after 24 hours without caffeine, and 45 minutes after a cup of decaf) "
    "within subjects; primary outcome self-reported caffeine withdrawal symptoms. Mean daily caffeine 296.9 mg (SD 120.5), mostly from coffee, "
    "3.1 cups a day. No conflicts of interest; supported by Australian Research Council grants."),
  A(R, SR_M, "Results > Exclusions, 1st paragraph",
    "This left 80 participants upon whose data analyses were performed",
    "13 participants were excluded for suspicions about the genetic test or about the stated caffeine content of their drink for reasons other "
    "than their symptoms, leaving 80 (20 in each of the four groups). Six of them believed the caffeine content differed from what they were told "
    "(4 of 40 told caffeine, 2 of 40 told decaf), citing how they felt, and were analysed as allocated.", role="qualifies"),
  A(R, SR_M, "Methods > Procedure > Test Session, 1st paragraph; Methods > Materials and Measures > Beverages, 1st paragraph",
    "Prior to this session they were randomly allocated to either the Told Caffeine",
    "Participants were randomly allocated to the told-caffeine or told-decaf condition. All received decaffeinated coffee (beans with about 4% "
    "of the caffeine of regular beans, 4 mg or less per cup of about 180 ml), made in front of them from beans shown in their own or in decoy "
    "packaging of a caffeinated blend; the told-decaf group was told it was a control condition. Tests were repeated after a 45-minute "
    "'absorption period'. Participants were debriefed on the study's true nature."),
  A(R, SR_M, "Results > Effect of Information About Caffeine Content of Beverage, 1st paragraph; Table 1, rows 'Told Caffeine/Pre', 'Told Decaf/Pre', 'Told Caffeine/Post' and 'Told Decaf/Post'; Methods > Materials and Measures > Caffeine Withdrawal Symptom Questionnaire, 1st paragraph",
    "experiencing a reduction in CWSQ score from Pre- to Post-Beverage that was 14.6 points",
    "The interaction of caffeine information and time was significant (F = 22.86, p < 0.001, partial eta squared 0.244): the fall in "
    "withdrawal score from before to after the coffee was 14.6 points greater on average in the told-caffeine group. Means: told caffeine 48.28 "
    "(SD 15.5) before and 28.13 (SD 11.0) after; told decaf 41.98 (SD 17.2) and 34.63 (SD 18.4); n = 40 each. The questionnaire has 32 items "
    "rated 0 to 4, maximum 128."),
  A(R, SR_M, "Results > Effects of Belief in Caffeine Content of Beverage on CWSQ Difference Scores, 1st paragraph",
    "every 1-point increase in likelihood that beverage was caffeinated predicted a 3.77-point decrease",
    "With five covariates controlled, the strength of belief that the coffee was caffeinated, rated 1 (certainly decaffeinated) to 7 (certainly "
    "caffeinated), predicted the size of the fall in withdrawal score (t = 5.209, b = 3.77, SE 0.723, p < 0.001): each 1-point rise predicted "
    "a 3.77-point greater fall."),
  A(R, SR_M, "Results > Effect of Priming, 1st paragraph; Discussion, 4th paragraph; Methods > Procedure > Delivery of 'Results' of Genetic Test, 1st paragraph",
    "Mean Pre-Beverage CWSQ score was 44.8 (SD = 18.42) in the Gene + group",
    "Participants were told by phone, at random, that they had tested positive or negative for a gene variant (the A1 allele of DRD2) said to "
    "heighten caffeine withdrawal; the swabs were never analysed. After 24 hours without caffeine, mean withdrawal score 44.8 (SD 18.42) in those "
    "told gene-positive and 45.45 (SD 14.74) in those told gene-negative, a non-significant difference of 0.65 points (p = 0.950); Bayes factor "
    "4.87 in favour of no difference (printed as 4.78 in the Discussion).", role="qualifies"),
  A(R, SR_M, "Results > Effect of Time, 1st paragraph; Table 1, row 'Pre-Beverage'; Results > Post-Hoc Tests, 1st paragraph; Results > Secondary Outcomes: Blood Pressure and Concentration, 1st paragraph",
    "participants experiencing a 13.75-point reduction in withdrawal symptoms on average",
    "Across all participants withdrawal scores fell by 13.75 points on average from before to after the coffee (p = 0.015); mean before the "
    "coffee 45.13 (SD 16.6). Before the coffee there was no significant difference by caffeine information (p = 0.088); after it, scores were "
    "significantly lower in those told caffeine (p = 0.019). No significant effects on blood pressure or the concentration test (RVIP).",
    role="qualifies"),
  A(R, SR_M, "Discussion, 6th paragraph",
    "the decaffeinated coffee used in the study does contain trace amounts of caffeine",
    "Limits the authors state: a stronger genetic prime might have had an effect; expectancies of withdrawal before and after the genetic "
    "information were not measured; the decaf held trace caffeine (4 mg or less per 180-ml cup, against 85–100 mg in caffeinated coffee), which "
    "they judge unlikely to have made a notable difference in people taking at least 270 mg a day.", role="qualifies"),
  A(R, SR_M, "Introduction, 5th and 6th paragraphs; Discussion, 1st paragraph",
    "we found that abstinent coffee drinkers who were given a cup of decaffeinated coffee",
    "The authors report an earlier study of theirs in which abstinent coffee drinkers given decaf reported a greater fall in withdrawal "
    "symptoms when told it was caffeinated (not read here), and say the present results confirm it. They describe caffeine as an addictive drug "
    "with an established withdrawal syndrome, consumed by 80–90% of adults, and its withdrawal as relatively mild.", role="qualifies"),
 ],
 "grade": G("high",
   (1, "Self-reported symptoms; 13 of 93 excluded after allocation for suspicion; groups differed by chance before the coffee; deception-based design."),
   (0, "Not rated: one study."),
   (0, "Addresses the myth directly for one cup of decaf after a day off caffeine; no group got real caffeine, which the claim states."),
   (1, "80 people, 40 per comparison; one study."),
   (0, "Not assessed for a single study."),
   "low",
   "Random allocation to what people were told starts high; one level off for risk of bias (self-report, exclusions after allocation, chance "
   "imbalance before the coffee) and one for imprecision (80 people in one laboratory), giving low. Rated as worded: belief about caffeine went "
   "with a larger reported fall in withdrawal symptoms; not that caffeine itself does nothing. Status single-study: the authors' earlier study is "
   "from the same team and was not read."),
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "Drafted by AI reader 1509 (v65 writer) from Mills et al. (2017), read in full from the PMC full text; anchors ai-located."}],
 "verification": V(""),
}

claims = [c1, c2, c3]
(ROOT / "data/claims/_incoming/v65_w1509.json").write_text(json.dumps(claims, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- slim cards
def card(ref, sub, design, detail, can, cannot, sample, exposure, comparison, outcomes, analysis, gap, repl, funding, settle, rob, kf, sr):
    return {"id": "sc_" + ref, "substance": sub, "reference": ref, "design": design, "design_detail": detail, "can_establish": can,
            "cannot_establish": cannot, "sample": sample, "exposure": exposure, "comparison": comparison, "outcomes": outcomes,
            "analysis": analysis, "interpretation_gap": gap, "replication": repl, "funding": funding, "what_would_settle_it": settle,
            "risk_of_bias": rob, "key_findings": kf,
            "verification": {"status": "first-pass", "first_pass_by": W, "first_pass_on": D, "source_read": sr}}


cards = {
 "alcohol/sc_hobin_2020.json": card(
  "hobin_2020", "alcohol", "prospective-cohort",
  "Real-world pre–post quasi-experiment with a comparison site: cohort surveys of drinkers at liquor stores in Whitehorse (labels) and Yellowknife (no change), 4 months before and 2 and 6 months after a one-month cancer label; GEE difference-in-difference models.",
  "Whether drinkers exposed to cancer labels recalled the warning and knew alcohol causes cancer more than a comparison site.",
  "Effects on drinking or cancer; effects of a full-length labelling programme; effects of the cancer label apart from the other labels.",
  {"n_total": 2049, "recruitment": "Intercept recruitment of customers leaving government liquor stores, replenished at later waves.",
   "inclusion_exclusion": "Adults 19 or older, residents, drank in the past 30 days, buying alcohol at the store, not pregnant or breastfeeding.",
   "demographics": "1,233 intervention, 816 comparison; 1,056 male; intervention site older (mean 47.4 against 41.2).",
   "selection_effects": "Response rates 8.9% and 8.0%; 53.2% and 47.5% retained at later waves; liquor-store buyers, biased toward heavier drinkers."},
  {"measurement": "Cancer warning and drinking-guidelines labels on containers in one store, 20 November 2017 for one month (about 47,000 cancer labels).",
   "dose_frequency_duration_route": "Not applicable.", "purity_known": False, "polysubstance": "Not applicable.", "abstinence_at_testing": "Not applicable."},
  {"controls": "Two Yellowknife government liquor stores with usual labels.", "matching": "None; adjusted for age, ethnicity, sex, education, alcohol use, time in sample.",
   "unmeasured_premorbid": "Media coverage of the industry's actions likely raised knowledge at the comparison site.", "controls_other_drug_use": "Not applicable."},
  {"instruments": "Survey items on noticing labels, unprompted and prompted recall, and knowledge (can alcohol cause breast cancer).",
   "operationalization": "Recall coded from open answers and a checklist; knowledge one yes/no/don't know item.", "n_outcomes_tested": 3,
   "multiplicity_correction": "None reported."},
  {"effect_sizes": "Unprompted recall AOR 32.7 (5.4 to 197.7) at 2 months; prompted 6.2 (3.6 to 10.9); knowledge 1.1 (0.7 to 1.5).", "preregistration": "registered"},
  {"results_show": "Recall of the cancer warning rose far more at the label site; knowledge rose in both sites, not significantly more at the label site.",
   "claimed": "Cancer warning labels get noticed and increase knowledge that alcohol can cause cancer (Abstract, Conclusions).",
   "gap_assessment": "minor"},
  {"status": "not-attempted", "where_it_stands": "The authors call it the first real-world test of cancer labels on alcohol."},
  {"funder": "Health Canada Substance Use and Addictions Program; one author supported by the US National Institute on Alcohol Abuse and Alcoholism.",
   "declared_conflicts": "None stated in the prepared text."},
  "A longer, uninterrupted labelling programme in several places, with drinking measured as an outcome.",
  {"instrument": "ROBINS-I", "domains": [
    {"domain": "Confounding", "judgment": "serious", "note": "One store against two; media coverage contaminated the comparison site."},
    {"domain": "Deviations from intended intervention", "judgment": "serious", "note": "Labels stopped after one of eight months; campaign never ran."},
    {"domain": "Missing data", "judgment": "serious", "note": "About half lost at later waves; low response rates."}],
   "overall": "serious", "reasoning": "A useful real-world test cut short by industry pressure, with a non-randomized comparison and heavy losses."},
  [{"finding": "Unprompted recall +24.2 against +0.6 points at 2 months (AOR 32.7); prompted +35.7 against +4.1 (AOR 6.2).", "page": "PMC HTML", "locator": "Results, 3rd paragraph; Table 3"},
   {"finding": "Knowledge 25.6% and 23.0% at baseline; +12.1 against +11.6 points, AOR 1.1 (0.7 to 1.5), not significant.", "page": "PMC HTML", "locator": "Results, 4th paragraph; Discussion > Limitations, 1st paragraph"},
   {"finding": "Labels halted after one month owing to pressure from Canada's national alcohol producers.", "page": "PMC HTML", "locator": "Method > Timing of data collections, 1st paragraph"}],
  SR_H),
 "alcohol/sc_haghpanahan_2019.json": card(
  "haghpanahan_2019", "alcohol", "registry",
  "Natural experiment: comparative interrupted time series of weekly police-recorded road accidents (STATS19) and market-research alcohol sales, Scotland against England and Wales, 2013 to 2016.",
  "Whether road accident rates and alcohol sales in Scotland changed after the lower drink-drive limit, relative to England and Wales.",
  "Effects on alcohol-related accidents specifically; what a lower limit with stronger enforcement would do; effects beyond two years.",
  {"n_total": None, "recruitment": "All police-recorded road accidents (34,578 Scotland, 527,068 England and Wales) and national sales data.",
   "inclusion_exclusion": "Accidents on public roads reported to the police, 1 January 2013 to 31 December 2016.",
   "demographics": "Drivers' age, sex and deprivation similar between the two groups (Table 1).",
   "selection_effects": "Not all accidents reach the police; alcohol-related accidents could not be identified."},
  {"measurement": "Scotland's limit lowered on 5 December 2014 (study conditions: 0.08 to 0.05 g/dL), without additional enforcement.",
   "dose_frequency_duration_route": "Not applicable.", "purity_known": False, "polysubstance": "Not applicable.", "abstinence_at_testing": "Not applicable."},
  {"controls": "England and Wales, limit unchanged (pseudo change at the same date).", "matching": "Adjusted for season, trend and drivers' age, sex and deprivation.",
   "unmeasured_premorbid": "Weather and road quality not adjusted for.", "controls_other_drug_use": "Not applicable."},
  {"instruments": "STATS19 police accident records; about 300 automatic traffic counters as denominators; Nielsen sales data.",
   "operationalization": "Weekly accident rates; serious or fatal; single-vehicle night-time counts; per-capita off-trade and on-trade sales.",
   "n_outcomes_tested": 5, "multiplicity_correction": "None reported."},
  {"effect_sizes": "Scotland RR 1.01 (0.94 to 1.08); against England and Wales 1.07 (0.98 to 1.17) and, adjusted, 1.07 (1.02 to 1.13); on-trade sales −0.7%.", "preregistration": "registered"},
  {"results_show": "No detectable fall in accidents in Scotland after the lower limit; a small fall in bar sales.",
   "claimed": "Changing the legal limit in isolation does not improve road accident outcomes (Abstract, Interpretation).",
   "gap_assessment": "minor"},
  {"status": "mixed", "where_it_stands": "Earlier studies in Australia and Europe, summarized by the authors, found falls, some confounded by random breath testing."},
  {"funder": "UK National Institute for Health Research Public Health Research Programme.",
   "declared_conflicts": "One author reports grants from the Scottish Government during the study; another personal fees from WHO Europe outside it."},
  "Evaluations of lower limits introduced with and without random breath testing, counting alcohol-related accidents.",
  {"instrument": "ROBINS-I", "domains": [
    {"domain": "Confounding", "judgment": "moderate", "note": "Concurrent comparison and long series; weather and road quality not adjusted for."},
    {"domain": "Measurement of outcomes", "judgment": "moderate", "note": "All police-recorded accidents, not alcohol-related ones; traffic counters as proxy denominator."}],
   "overall": "moderate", "reasoning": "A strong natural-experiment design with routine data that cannot isolate alcohol-related accidents."},
  [{"finding": "Weekly accident rates in Scotland RR 1.01 (0.94 to 1.08); against England and Wales 1.07 (0.98 to 1.17) and 1.07 (1.02 to 1.13).", "page": "PMC HTML", "locator": "Results, 3rd paragraph; Table 2"},
   {"finding": "Serious or fatal relative 1.04 (0.90 to 1.19); single-vehicle night-time counts 0.99.", "page": "PMC HTML", "locator": "Results, 4th paragraph; Table 2"},
   {"finding": "On-trade sales −0.7%; off-trade −0.3% (not significant).", "page": "PMC HTML", "locator": "Results, 5th paragraph"},
   {"finding": "Most plausible explanation: limit not enforced or publicised enough; 25% fewer breath tests in England 2015 against 2011.", "page": "PMC HTML", "locator": "Discussion, 4th paragraph"}],
  SR_G),
 "caffeine/sc_mills_2017.json": card(
  "mills_2017", "caffeine", "human-laboratory",
  "Laboratory experiment, 2 × 2 × (2) mixed design: random allocation to a bogus gene-positive or gene-negative result and to being told decaf was caffeinated or decaf; all drank decaf after 24 hours without caffeine.",
  "Whether being told decaf held caffeine changed self-reported withdrawal symptoms, and whether a fake genetic result did.",
  "How belief compares with real caffeine; effects beyond 45 minutes; objective withdrawal measures.",
  {"n_total": 80, "recruitment": "Online classifieds and a University of Sydney careers website; 93 recruited.",
   "inclusion_exclusion": "At least 270 mg of caffeine a day, 18 or older, adequate English; 13 excluded for suspicion.",
   "demographics": "38 of 93 male; average age 29.9 (18 to 64); mean 296.9 mg caffeine a day.",
   "selection_effects": "Exclusion after allocation of those who suspected the deception."},
  {"measurement": "A cup of decaffeinated coffee (4 mg or less of caffeine), described as caffeinated or as decaf.",
   "dose_frequency_duration_route": "Not extracted (study conditions only).", "purity_known": True, "polysubstance": "Not reported.",
   "abstinence_at_testing": "24 hours without caffeine, asked of participants with a bogus saliva check."},
  {"controls": "Told decaf (truthfully); gene-negative result.", "matching": "Random allocation; covariates for intake, quit attempts, years of use, baseline score and days since results.",
   "unmeasured_premorbid": "Not applicable.", "controls_other_drug_use": "Not reported."},
  {"instruments": "Caffeine Withdrawal Symptom Questionnaire (32 items, 0 to 128); RVIP concentration task; blood pressure.",
   "operationalization": "Total questionnaire score before and 45 minutes after the coffee.", "n_outcomes_tested": 3,
   "multiplicity_correction": "Scheffe procedure for post-hoc pairwise tests."},
  {"effect_sizes": "Fall 14.6 points greater when told caffeine (F = 22.86, partial eta squared 0.244); gene result 0.65 points, Bayes factor 4.87.", "preregistration": "none"},
  {"results_show": "Being told decaf held caffeine went with a larger reported fall in withdrawal symptoms; a fake gene result made no difference.",
   "claimed": "Information about the dose of caffeine can influence withdrawal symptoms (Abstract).",
   "gap_assessment": "minor"},
  {"status": "replicated", "where_it_stands": "The authors report their own earlier study found the same (same team; not read here)."},
  {"funder": "Australian Research Council (two Discovery Projects and an Early Career Research Award).", "declared_conflicts": "None."},
  "A trial with real caffeine, decaf and told/not-told groups crossed, measuring withdrawal over hours.",
  {"instrument": "RoB 2", "domains": [
    {"domain": "Missing outcome data", "judgment": "some-concerns", "note": "13 of 93 excluded after allocation for suspicion."},
    {"domain": "Measurement of the outcome", "judgment": "some-concerns", "note": "Self-reported symptoms by design."}],
   "overall": "some-concerns", "reasoning": "Randomized information with self-reported outcomes and exclusions after allocation."},
  [{"finding": "Fall in withdrawal score 14.6 points greater when told caffeinated; told caffeine 48.28 to 28.13, told decaf 41.98 to 34.63.", "page": "PMC HTML", "locator": "Results > Effect of Information About Caffeine Content of Beverage, 1st paragraph; Table 1"},
   {"finding": "Belief strength predicted the fall: 3.77 points per scale point.", "page": "PMC HTML", "locator": "Results > Effects of Belief in Caffeine Content of Beverage on CWSQ Difference Scores, 1st paragraph"},
   {"finding": "Fake gene result: 44.8 against 45.45, Bayes factor 4.87 for no difference.", "page": "PMC HTML", "locator": "Results > Effect of Priming, 1st paragraph"}],
  SR_M),
}
for rel, c in cards.items():
    p = ROOT / "data/study-cards/_incoming" / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(c, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- plain lines and myth-or-fact cards
simple = {"claims": {
 "cl_alc_cancer_warning_labels": {
  "q": "Would a cancer warning on alcohol bottles make any difference?",
  "ways": ["Do cancer warnings on alcohol labels actually work?", "Would people notice a cancer label on beer and wine?",
           "Does anyone remember health warnings on booze bottles?"],
  "topic": "Myths and facts", "myth_section": "m-policy", "pages": ["alcohol"],
  "short": "Yes, for remembering it. Two months after one month of labels in a Canadian liquor store, about 1 in 4 shoppers recalled the cancer warning unprompted, far more than elsewhere.",
  "but": "Knowing that alcohol can cause cancer rose only slightly more than in the city without labels, not a clear difference, and the study did not measure drinking.",
  "how": ["Pressure from Canada's national alcohol producers stopped the labels after one month of a planned eight; about 47,000 cancer labels had gone on.",
          "Six months after, fewer remembered the warning than at two months, but still far more than in the city without the labels.",
          "Knowing alcohol can cause breast cancer rose in both cities from about 1 in 4; news of the industry's push may explain the rise in both.",
          "The paper states that alcohol is a proven cause of cancer in at least seven body sites, including the bowel and breast."],
  "how_src": [["hobin_2020"], ["hobin_2020"], ["hobin_2020"], ["hobin_2020"]],
  "rate": "One real-world study in two cities, without chance deciding who got labels; the labels ran one month alongside a drinking-guidelines label, few people answered the survey, and recall was measured, not drinking."},
 "cl_alc_drink_drive_limit": {
  "q": "Does a lower drink-drive limit cut road crashes?",
  "ways": ["Did Scotland's lower drink-driving limit reduce accidents?", "Would lowering the legal alcohol limit for drivers stop crashes?",
           "Do stricter drink-driving limits mean fewer car accidents?"],
  "topic": "Myths and facts", "myth_section": "m-policy", "pages": ["alcohol"],
  "short": "Not on its own. When Scotland lowered its limit in 2014 without extra police checks, police-recorded road accidents did not fall over two years, compared with England and Wales.",
  "but": "The lower limit came with no extra enforcement or random breath tests; earlier studies elsewhere found fewer crashes, and the authors think enforcement is what was missing.",
  "how": ["Serious or fatal crashes, and single-car crashes at night, did not fall detectably either.",
          "Alcohol sold in bars fell by under 1%; alcohol from shops, about three quarters of sales, did not change detectably.",
          "Alcohol still raises the risk: the paper cites an estimate that the odds of a deadly crash rise with every step up in blood alcohol.",
          "The study counted all police-recorded accidents, because alcohol-related ones could not be picked out reliably."],
  "how_src": [["haghpanahan_2019"], ["haghpanahan_2019"], ["haghpanahan_2019"], ["haghpanahan_2019"]],
  "rate": "A careful comparison of neighbouring countries over two years, using police records. It could not count alcohol-related crashes separately, and it cannot say what a lower limit with more breath testing would do."},
 "cl_caf_withdrawal_belief": {
  "q": "Does coffee ease withdrawal only because of its caffeine?",
  "ways": ["Can decaf ease caffeine withdrawal if you think it is real coffee?", "Is caffeine withdrawal partly in your head?",
           "Does believing you had caffeine make withdrawal feel better?"],
  "topic": "Myths and facts", "myth_section": "m-everyday", "pages": ["caffeine"],
  "short": "Not only. In a Sydney experiment, 80 coffee drinkers a day off caffeine all got decaf; those told it was regular coffee reported withdrawal easing far more.",
  "but": "Nobody got real caffeine, so the study cannot say how belief compares with caffeine itself; symptoms were self-reported, after one cup.",
  "how": ["Told 'caffeinated': scores fell from about 48 to 28 out of 128. Told 'decaf': from about 42 to 35.",
          "The surer people were that the cup held caffeine, the more their symptoms eased.",
          "A fake gene test saying they were prone to bad withdrawal changed nothing.",
          "Caffeine withdrawal is real: the paper calls it an established syndrome, and this study did not test that."],
  "how_src": [["mills_2017"], ["mills_2017"], ["mills_2017"], ["mills_2017"]],
  "rate": "One small lab experiment where chance decided who was told what; people rated their own symptoms once, after a single cup, and no one got real caffeine for comparison."},
},
 "tf": {
  "alcohol": [
   {"claim": "cl_alc_cancer_warning_labels", "statement": "After one month of cancer warning labels in a Canadian liquor store, its shoppers recalled the warning far more often than shoppers elsewhere.",
    "answer": True, "why": "Two and six months later, recall of the cancer warning had risen much more there than in a city without the labels."},
   {"claim": "cl_alc_cancer_warning_labels", "statement": "The Canadian cancer-label study showed that the labels made people drink less.",
    "answer": False, "why": "It measured whether people recalled the warning and knew alcohol can cause cancer, not how much they drank."},
   {"claim": "cl_alc_drink_drive_limit", "statement": "When Scotland lowered its drink-drive limit, road accidents did not fall over the next two years compared with England and Wales.",
    "answer": True, "why": "Police-recorded accident rates showed no detectable fall; the lower limit came with no extra police checks or random breath tests."},
   {"claim": "cl_alc_drink_drive_limit", "statement": "The Scottish study shows that drinking before driving does not raise crash risk.",
    "answer": False, "why": "It tested a change in the law, not alcohol itself; the paper cites evidence that more alcohol in the blood means a higher risk of a deadly crash."},
  ],
  "caffeine": [
   {"claim": "cl_caf_withdrawal_belief", "statement": "In one experiment, decaf eased caffeine withdrawal more when people were told it was regular coffee.",
    "answer": True, "why": "Coffee drinkers a day off caffeine all got decaf; those told it held caffeine reported their symptoms easing far more."},
   {"claim": "cl_caf_withdrawal_belief", "statement": "Being told you carry a 'withdrawal gene' made caffeine withdrawal feel worse in this study.",
    "answer": False, "why": "People told they had the gene, by a fake test, reported almost the same withdrawal as those told they did not."},
  ]}}
(ROOT / "data/verification/v65/h33/w1509_simple.json").write_text(json.dumps(simple, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("written")
