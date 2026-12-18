#!/usr/bin/env python3
"""Writer 1553, batch h34: builds v65_w1553.json (claims), w1553_simple.json (lines) and four slim cards.
Run: python3 -I data/verification/v65/h34/w1553_make.py (from the repository root)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
D = "2026-12-18"
BY = "AI reader 1553 (v65 writer), from the PMC full text"
SRC = {
    "barbosa_2018": "PMC full text PMC5928846 (open access; all sections and Tables 1 to 6), read in full",
    "zupan_2017": "PMC full text PMC5728305 (open access; all sections; Figure 1 not read for values), read in full",
    "pechey_2016": "PMC full text PMC4896022 (open access; all sections and Tables 1 and 2; Figure 2 not read for values), read in full",
    "brunson_2023": "PMC full text PMC10582796 (open access; all sections and Tables 1 and 2; Figures 2 and 3 and the supplements not read), read in full",
}


def A(ref, locator, locate, extracted, role="supports", quote=None):
    a = {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate,
         "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": BY, "located_on": D,
         "source_read": SRC[ref]}
    if quote: a["quote"] = quote
    return a


def V():
    return {"status": "draft", "drafted_by": "AI reader 1553 (v65 writer)", "drafted_on": D}


def G(levels_rob, notes, certainty, reasoning, start="low", imp=(0, "Not serious."), ind=(0, "Rated as worded."),
      inc=(0, "One study."), pub=(0, "Not assessable with one study.")):
    return {"starting_level": start, "domains": {
        "risk_of_bias": {"levels": levels_rob, "note": notes},
        "inconsistency": {"levels": inc[0], "note": inc[1]},
        "indirectness": {"levels": ind[0], "note": ind[1]},
        "imprecision": {"levels": imp[0], "note": imp[1]},
        "publication_bias": {"levels": pub[0], "note": pub[1]},
        "large_effect": {"levels": 0}, "dose_response": {"levels": 0}, "plausible_confounding": {"levels": 0}},
        "certainty": certainty, "reasoning": reasoning}


# ------------------------------------------------------------------ claim 1: ayahuasca church, alcohol and tobacco
B = "barbosa_2018"
c1 = {
 "id": "cl_aya_church_alcohol_tobacco",
 "substance": "dmt-ayahuasca",
 "section": 10,
 "statement": (
  "Members of a Brazilian church that drinks ayahuasca in its rituals had alcohol and tobacco use disorders several times less "
  "often than people in a national survey, although more of them had ever drunk or smoked; the survey shows a link, not that the "
  "brew caused it. In a cross-sectional survey of 1,947 volunteer members aged 18 and over of the União do Vegetal (UDV), a church "
  "that holds ayahuasca rituals twice a month and is especially restrictive about alcohol, tobacco and illicit drugs, in 35 temples "
  "in 10 Brazilian states from March 2009 to August 2011 (Barbosa et al., 2018, Frontiers in Psychiatry; the church's leadership "
  "and Scientific Committee authorized the study and helped recruit; funded by the Brazilian research council CNPq, a Fulbright "
  "Fellowship and a university grant; no conflicts declared; mean age 39.85; on average 9.4 years of membership and 35 ceremonies "
  "in the past year), the share meeting the survey's criteria for a current use disorder (two or more of six SAMHSA-based "
  "questions) was lower than in a 2005 Brazilian household survey of 7,939 people, used as national norms, in every age band: "
  "alcohol 4.9 against 19.2 in 100 at 18 to 24, 2.3 against 14.7 at 25 to 34 and 1.0 against 10.4 at 35 and over; tobacco "
  "2.4 against 9.4, 2.5 against 9.4 and 0.9 against 12.2 (all p < 0.001); in members of more than 3 years the shares were lower "
  "still (alcohol 3.4, 0.5 and 0.2; tobacco 1.6, 1.1 and 0.4). Yet more members than in the national survey had ever drunk "
  "alcohol at 25 to 34 (86.6 against 79.5 in 100) and at 35 and over (87.7 against 75.0), and more had ever used tobacco "
  "(52.8 against 40.8; 61.3 against 52.6); at 18 to 24 fewer members had ever drunk (72.2 against 78.6, p = 0.029, by the "
  "table; the text says all lifetime differences but one had p < 0.001) and tobacco showed no clear difference (34.9 against "
  "39.5, p = 0.126). Within the church, after age, sex and education, each extra ceremony in the past year went with lower odds "
  "of an alcohol use disorder (odds ratio 0.946, 95% CI 0.904 to 0.991) and of a tobacco use disorder (0.950, 0.908 to 0.995), "
  "and membership of more than 3 years with much lower odds (alcohol 0.169, 0.062 to 0.464; tobacco 0.258, 0.100 to 0.667), and "
  "both went with lower odds of any drinking or smoking in the past 12 months and 30 days; these models rested on 23 members "
  "with an alcohol use disorder and 21 with a tobacco use disorder, and about 9 in 100 members had drunk any alcohol and about "
  "3 in 100 had used tobacco in the past 12 months, of the about 1,575 members in these models (editors' calculations from Tables 5 and 6). Limits: a one-time survey of "
  "volunteers who were still attending, open to self-selection and recall bias, as the authors say; the comparison with national "
  "norms collected some four to six years earlier is by age band only, with nothing else taken into account, and the norms' "
  "age bands in the Methods (18 to 25, 26 to 34, over 34) differ from those in the tables; all answers are self-reports; the "
  "authors say the design cannot separate the church's religious life, its strict rules on alcohol and tobacco (which may "
  "include temporarily barring advanced members who misuse them) and its social support from the drug itself; they suggest "
  "that members' outreach may draw people with drink or tobacco problems into the church, and that members may overstate "
  "past problems to show their religion works. The authors read the results as strong support for ayahuasca's therapeutic "
  "effects and the rituals as 'likely the causal factors', which a cross-sectional survey cannot show, as they also say. "
  "People who had left the church were not surveyed, and no harm of ayahuasca was asked about or reported. A wider review of "
  "ayahuasca and drug dependence stands in the site's answer on that question (cl_aya_addiction). Certainty: very low. "
  "Status: single study."),
 "population": "1,947 volunteer adult members (18 and over) of the União do Vegetal ayahuasca church in 35 temples in 10 Brazilian states, surveyed 2009 to 2011; national norms from a 2005 Brazilian household survey of 7,939 people",
 "exposure": "Membership of the UDV and ritual ayahuasca drinking (number of ceremonies in the past 12 months; years of membership, more than 3 against 3 or fewer)",
 "comparator": "Brazilian national household survey norms by age band (2005); within the church, fewer ceremonies and shorter membership",
 "outcome": "Self-reported lifetime use of alcohol and tobacco; current alcohol and tobacco use disorder (two or more of six SAMHSA-based criteria); drinking and smoking in the past 12 months and 30 days",
 "relation": "is-associated-with",
 "magnitude": ("Current use disorder, UDV against national norms (Table 4): alcohol 4.9 vs 19.2% (18-24), 2.3 vs 14.7% (25-34), 1.0 vs 10.4% "
               "(35+); tobacco 2.4 vs 9.4%, 2.5 vs 9.4%, 0.9 vs 12.2%; all p < 0.001; members of more than 3 years alcohol 3.4, 0.5, 0.2%, "
               "tobacco 1.6, 1.1, 0.4%. Lifetime use (Table 3): alcohol 72.2 vs 78.6% (18-24, p = 0.029), 86.6 vs 79.5% (25-34), 87.7 vs "
               "75.0% (35+); tobacco 34.9 vs 39.5% (p = 0.126), 52.8 vs 40.8%, 61.3 vs 52.6%. Within the church, Model 2 (Tables 5 and 6): "
               "per ceremony in the past year, alcohol use disorder OR 0.946 (0.904-0.991), tobacco use disorder OR 0.950 (0.908-0.995); "
               "membership > 3 years, alcohol use disorder OR 0.169 (0.062-0.464), tobacco use disorder OR 0.258 (0.100-0.667); 23 and 21 "
               "cases. Drinking in the past 12 months 149 of 1,575 (about 9%), tobacco 45 of 1,581 (about 3%) (editors' calculations)."),
 "evidence": [
  A(B, "Methods > Design, 1st paragraph; Methods > Recruitment procedures, 1st paragraph",
    "A cross-sectional study surveyed 1,947 UDV volunteers between March 2009 and August 2011",
    "Cross-sectional survey of 1,947 UDV volunteers from March 2009 to August 2011, recruited from 35 UDV temples in 10 Brazilian "
    "states; efforts were made to survey exhaustively the members attending the church on a single day at each place. The UDV "
    "central leadership authorized the survey and its Scientific Committee approved it; the Scientific Committee and the Medical "
    "Scientific Department contacted the temples and gathered a list of volunteers; participation was voluntary, on paper or online."),
  A(B, "Introduction > Background information: União do Vegetal, 1st and 2nd paragraphs",
    "The UDV is especially restrictive regarding the use of alcohol, tobacco, and illicit substances",
    "The UDV is especially restrictive regarding the use of alcohol, tobacco and illicit substances; its Scientific Commission "
    "authorizes and gives logistic support to studies done in the institution, as in this study; regular ayahuasca sessions are held "
    "twice a month, and higher-ranking members may drink it more often; religious use of ayahuasca is legal in Brazil.", role="qualifies"),
  A(B, "Methods > Instruments > SAMHSA-assessed substance use disorder and WHO criteria, 1st paragraph",
    "This household survey assessed a sample of 7,939 subjects throughout Brazil",
    "The comparison group is the II Household Survey on the use of psychotropic drugs in Brazil, 2005 (CEBRID and SENAD), a sample of "
    "7,939 people throughout Brazil, in four age ranges: 12-17, 18-25, 26-34 and over 34. Substance use disorder was assessed with a "
    "Brazilian version of a SAMHSA questionnaire of six questions; two or more positive answers indicate a disorder."),
  A(B, "Results > Sociodemographic profile, 1st paragraph; Table 1; Table 2",
    "They had a mean of 9.44 years of UDV membership",
    "Respondents had a mean age of 39.85 (range 18-81), 50.8% men and 49.2% women, 68.4% married or in a stable relationship; a mean "
    "of 9.44 years of UDV membership (Table 2: 372, 21.1%, with 3 years or less; 1,393, 78.9%, with more than 3 years) and a mean of "
    "34.99 ceremonies in the past 12 months."),
  A(B, "Results > Comparison between UDV sample and brazilian norms for lifetime use of alcohol and tobacco, 1st paragraph; Table 3",
    "lifetime use of alcohol and tobacco was higher in the UDV sample",
    "Lifetime use, UDV against Brazil (Table 3): alcohol 18-24 72.2 vs 78.6% (p 0.029, OR 0.71); 25-34 86.6 vs 79.5% (p < 0.001, OR "
    "1.66); 35 and over 87.7 vs 75.0% (p < 0.001, OR 2.39); tobacco 18-24 34.9 vs 39.5% (p 0.126, OR 0.82); 25-34 52.8 vs 40.8% "
    "(p < 0.001, OR 1.62); 35 and over 61.3 vs 52.6% (p < 0.001, OR 1.43). The text says use was higher at 25-34 and over 34 but not "
    "at 18-24, and that all differences had p < 0.001 except tobacco at 18-24; the table gives p 0.029 for alcohol at 18-24, where "
    "members' lifetime use was lower."),
  A(B, "Results > Comparison between the UDV sample and the brazilian norms for current alcohol and tobacco use disorder, 1st paragraph; Table 4",
    "UDV sample showed significantly lower prevalence of alcohol and tobacco use disorder",
    "Current use disorder, UDV against Brazil (Table 4), all p < 0.001: alcohol 18-24 4.9 vs 19.2% (OR 0.22), 25-34 2.3 vs 14.7% "
    "(OR 0.14), 35 and over 1.0 vs 10.4% (OR 0.08); members of more than 3 years 3.4, 0,5 (so printed) and 0.2% (OR 0.15, 0.03, "
    "0.02); tobacco 2.4 vs 9.4% (OR 0.24), 2.5 vs 9.4% (OR 0.24), 0.9 vs 12.2% (OR 0.06); members of more than 3 years 1.6, 1.1 and "
    "0.4% (OR 0.16, 0.10, 0.03). The differences were larger for members of more than 3 years."),
  A(B, "Results > Hierarchical logistic regressions for alcohol use, 2nd paragraph; Table 5",
    "The more the members attended UDV sessions during the previous 12 months, the less likely",
    "Adjusted for age, gender and education (Model 2): the more ceremonies in the previous 12 months, the lower the odds of alcohol "
    "use in the previous 12 months (OR 0.936, 95% CI 0.917-0.954), previous 30 days (0.907, 0.880-0.936) and of alcohol use disorder "
    "(0.946, 0.904-0.991; p 0.018); more than 3 years of membership against 3 or fewer: 0.226 (0.154-0.332), 0.401 (0.221-0.727) and "
    "0.169 (0.062-0.464). Table 5 counts: alcohol use in the previous 12 months, Yes = 149 of N = 1,575 (Model 1); alcohol use "
    "disorder, Yes = 23 of N = 1,559. Editors' calculation: 149 of 1,575 is about 9 in 100."),
  A(B, "Results > Hierarchical logistic regressions for tobacco use, 1st paragraph; Table 6",
    "Members with more than 3 years of UDV membership were less likely",
    "Model 2: ceremonies in the previous 12 months went with lower odds of tobacco use in the previous 12 months (OR 0.944, 95% CI "
    "0.914-0.975), previous 30 days (0.951, 0.908-0.996) and tobacco use disorder (0.950, 0.908-0.995); more than 3 years of "
    "membership: 0.279 (0.145-0.536), 0.308 (0.118-0.809) and 0.258 (0.100-0.667). Table 6 counts: tobacco use in the previous 12 "
    "months, Yes = 45 of N = 1,581; tobacco use disorder, Yes = 21 of N = 1,573. Editors' calculation: 45 of 1,581 is about 3 in 100."),
  A(B, "Discussion, 3rd and 4th paragraphs",
    "The design of the current research does not allow for analyses the separate the effects",
    "The authors write that the design does not allow the effects of religious attendance to be separated from the pharmacological "
    "effects of ayahuasca, while citing earlier studies, one in mice, as suggesting a pharmacological contribution; religious "
    "variables are widely known for protective effects on drug use. The UDV has a very restrictive attitude toward alcohol and "
    "tobacco use, which may involve temporary interdiction of more advanced members who abuse them; church membership gives social "
    "support.", role="qualifies"),
  A(B, "Discussion > Set and setting: context effects in addressing dependence, 3rd and 4th paragraphs",
    "their desire to emphasize the effectiveness of their religious activity by overstating prior dependencies",
    "The authors suggest that members' outreach to people in their social network with dependencies may account for the relatively "
    "high rates of earlier alcohol and tobacco use, and that members may overstate prior dependencies to emphasize the effectiveness "
    "of their religious activity; the group interaction gives social support for sobriety and social condemnation for lapses.",
    role="qualifies"),
  A(B, "Discussion, 2nd paragraph; Conclusions, 1st and 2nd paragraphs",
    "The cross-sectional design of the present study limits our ability to establish a causal relationship",
    "The authors write that the results strongly support the hypothesis that ritual ayahuasca use can have powerful therapeutic "
    "effects on drug dependence, and that attendance and ayahuasca were likely the causal factors; they also state that the "
    "cross-sectional design limits their ability to establish a causal relationship and that the design is vulnerable to "
    "self-selection and recall biases.", role="qualifies"),
  A(B, "Conflict of interest statement; Funding note",
    "Funding for this study was also provided by grants to PR from the Conselho Nacional",
    "No commercial or financial relationships that could be a conflict of interest. Funding: a Fulbright Fellowship (in part, for "
    "MW), grants to PR from the Conselho Nacional de Desenvolvimento Científico e Tecnológico (CNPq) and an internal grant from "
    "Universidade Estadual de Santa Cruz.", role="qualifies"),
 ],
 "grade": G(1, "Volunteers surveyed once in a church they chose to stay in; crude comparison with national norms from earlier years by "
               "age band only; self-reports; the church's rules and support cannot be told apart from the brew; the church helped recruit.",
            "very-low",
            "A cross-sectional survey starts low; rated down once for self-selection, the unadjusted comparison with older norms and "
            "self-report: very low. The answer states a link between church membership and fewer drink and tobacco problems, not that "
            "ayahuasca caused it.",
            imp=(0, "Large gaps; the within-church models rest on 21 to 23 cases, with wide intervals for membership."),
            ind=(0, "Rated as worded: members of one church, not people who drink ayahuasca elsewhere.")),
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "New answer drafted from the PMC full text of Barbosa et al. (2018) by the v65 writer (batch h34)."}],
 "plain": ("Do people in churches that drink ayahuasca end up with more drink and smoking problems? In one large Brazilian survey, the "
           "opposite. Among 1,947 members of the União do Vegetal church, alcohol and tobacco problems were several times rarer than in a "
           "national survey: under 5 in 100 members had a drink problem in any age group, against 10 to 19 in 100 nationally. Members "
           "over 25 were more likely than other Brazilians to have ever drunk or smoked, but fewer had a problem now. Inside the church, "
           "people who went to more ceremonies or had belonged longer had fewer problems. But this is a link, not proof that the brew "
           "helps. The church is strict about drinking and smoking and gives members strong support, and the survey cannot tell these apart "
           "from ayahuasca. Only members who stayed were asked, the national figures were from a few years earlier, nothing else was "
           "taken into account, and everything rests on what people said about themselves. The survey did not look at any harms of ayahuasca."),
 "verification": V(),
}

# ------------------------------------------------------------------ claim 2: wine glass size
Z, P = "zupan_2017", "pechey_2016"
c2 = {
 "id": "cl_alc_wine_glass_size",
 "substance": "alcohol",
 "section": 10,
 "statement": (
  "Serving the same measure of wine in a bigger glass was linked with more wine sold in one English bar-restaurant, and wine glasses "
  "in England have grown about sevenfold over 300 years; whether bigger glasses make people drink more in general is not settled. "
  "In an independent bar-restaurant in Cambridge, England, from mid-March to early July 2015 (Pechey et al., 2016, BMC Public Health; "
  "registered ISRCTN12018175; funded by the Department of Health Policy Research Programme; no competing interests declared), the "
  "glass changed every fortnight over eight fortnights (standard 300 mL, larger 370 mL and smaller 250 mL glasses of the same design, "
  "each of the larger and smaller used for two fortnights, in a fixed order, not at random), while the measures served (125 or "
  "175 mL by the glass, or bottles and carafes), the menu and the prices stayed the same. Adjusted for day of the week, the day's "
  "other sales (a stand-in for how busy it was) and the day's top temperature, the daily volume of wine sold was 9.4% higher "
  "(95% CI 1.9 to 17.5) in the larger-glass fortnights than with the standard glass; in the bar area, where 93% of wine was sold by "
  "the glass, 14.4% higher (3.3 to 26.7); in the restaurant area, where 63% was, 8.2%, an interval that included no difference "
  "(−2.5 to 20.1). Results for the smaller glass were inconclusive. The design is at higher risk of bias than a randomized experiment, "
  "as the authors say; it counted sales, not drinking; it was one venue in a relatively affluent city; the first larger-glass "
  "fortnight overlapped the Easter weekend (unadjusted daily means 18,993 mL with larger glasses, 16,624 with standard and 16,681 "
  "with smaller); and the authors call for replication and call their results initial evidence. Over a longer time, measurements of "
  "411 wine glasses used or sold in England from 1700 to 2017, from the Ashmolean Museum in Oxford, the Royal Household, eBay, "
  "the catalogues of the glassmaker Dartington Crystal and the John Lewis store (Zupan et al., 2017, BMJ; two authors shared with the bar study; "
  "funded by a National Institute for Health Research award), show the average capacity of the bowl rising from 66 mL in the 1700s "
  "to 417 mL in the 2000s and 449 mL in 2016-17, gradually until the 1990s and more steeply since; the paper calls it sevenfold "
  "(449 is about 6.8 times 66, editors' calculation). Capacity is not what is poured; the authors do not know how representative the "
  "glasses were, had no sales data, and say they cannot infer that larger glasses caused the rise in wine drinking or that smaller "
  "glasses would cut it. They report that the bar effect was repeated in one of two further bars (a further study they cite, not read "
  "here). Certainty: very low. Status: single study."),
 "population": "Customers of one independent bar-restaurant in Cambridge, England (sales records, March to July 2015); 411 wine glasses used or sold in England from 1700 to 2017",
 "exposure": "Wine served in a larger (370 mL) or smaller (250 mL) glass with the same measures; wine glass capacity over time",
 "comparator": "The venue's standard 300 mL glass in alternating fortnights; glasses of earlier periods",
 "outcome": "Daily volume of wine sold for drinking on site; bowl capacity of wine glasses",
 "relation": "is-associated-with",
 "magnitude": ("Pechey 2016 (Table 2 and Results): larger vs standard glass, daily wine volume +9.4% (95% CI 1.9 to 17.5); bar +14.4% "
               "(3.3 to 26.7); restaurant +8.2% (−2.5 to 20.1); smaller vs standard inconclusive (coefficient −0.021, −0.108 to 0.066). "
               "Unadjusted daily means (Table 1): 16,681 mL smaller, 16,624 standard, 18,993 larger. Zupan 2017: mean capacity 66 mL "
               "(SD 21.69) in the 1700s, 417 mL (SD 170) in the 2000s, 449 mL (SD 161) in 2016-17; 'sevenfold' in the paper, 6.8 times "
               "by the editors' calculation."),
 "evidence": [
  A(P, "Methods > Setting, 1st paragraph",
    "The study was conducted in an independent eating and drinking establishment in Cambridge",
    "One independent eating and drinking establishment in Cambridge, England, mid-March to early July 2015, with separate bar and "
    "restaurant areas; wine by the glass (125 ml or 175 ml), bottle (750 ml) or carafe (500 ml or 1000 ml), usually served in the "
    "standard 300 ml glass; sales by the glass about 78% of wine transactions."),
  A(P, "Methods > Design, 1st to 10th paragraphs; Methods > Procedure, 1st and 2nd paragraphs; Abstract (Trial registration)",
    "The glasses were used both when serving wine by the glass and when providing glasses",
    "Registered ISRCTN12018175 on 12 May 2015. Eight consecutive two-week periods in the order A B A C B A C A: A standard 300 ml glass, B larger 370 ml glass, C smaller 250 ml "
    "glass, all of the same design. The glasses were used for wine by the glass and for bottles and carafes, without changing portion "
    "sizes; wine by the glass was measured with thimbles of 125 ml or 175 ml; other glasses were removed from the shelves; there were "
    "no changes to the wine menu or pricing. Primary outcome: daily volume of wine purchased."),
  A(P, "Methods > Analysis, 1st and 2nd paragraphs",
    "Analyses included dummy variables as covariates for day of the week",
    "Regression of daily wine volume on glass size, adjusted for day of the week, overall sales excluding wine each day (a proxy for "
    "the number of customers) and maximum daily temperature in Cambridge; analyses also run separately for the bar (93% of wine sales "
    "by the glass) and the restaurant (63%)."),
  A(P, "Results, 2nd paragraph; Table 2",
    "with increases in daily wine sales of 9.4 % (95 % CI: 1.9, 17.5)",
    "Larger against standard glasses: daily wine sales 9.4% higher (95% CI 1.9 to 17.5) overall and 14.4% (3.3 to 26.7) in the bar; in "
    "the restaurant 8.2% (−2.5 to 20.1), not significant. Findings were inconclusive for smaller against standard glasses (Table 2, "
    "small glass −0.021, −0.108 to 0.066, p 0.632)."),
  A(P, "Results, 1st paragraph; Table 1",
    "the first fortnight when larger glasses were used overlapping with the Easter weekend",
    "Unadjusted mean daily volume sold (Table 1): small 16,681 ml, standard 16,624, large 18,993 overall; the raw data do not control "
    "for confounders such as how busy the establishment was, and the first larger-glass fortnight overlapped the Easter weekend.",
    role="qualifies"),
  A(P, "Discussion > Strengths and limitations, 2nd paragraph",
    "the multiple treatment reversal design has a higher risk of bias than an experimental design",
    "Limitations stated: the multiple treatment reversal design has a higher risk of bias than an experimental design; sales by the "
    "bottle could not be examined robustly; one establishment in a relatively affluent English city; the outcome was sales for "
    "on-site consumption, not consumption itself.", role="qualifies"),
  A(P, "Discussion > Implications for research and policy, 1st paragraph",
    "Replication of the current intervention is needed. Further field studies could reduce",
    "The authors say replication is needed, in more settings including less affluent areas, and that the results offer initial "
    "evidence that reducing the use of larger glasses may reduce alcohol consumption.", role="qualifies"),
  A(P, "Acknowledgments (Funding); Competing interests note",
    "commissioned and funded by the Department of Health Policy Research Programme",
    "Funded by the Department of Health Policy Research Programme (Policy Research Unit in Behaviour and Health); the authors declare "
    "no competing interests.", role="qualifies"),
  A(Z, "The wine glasses studied, 1st to 3rd paragraphs (with the list of sources)",
    "We obtained measurements of 411 glasses from five sources",
    "Capacity of glasses for unfortified, non-sparkling wine with a stem and foot, available or sold in England from 1700 to 2017: 411 "
    "glasses from the Ashmolean Museum (1700-1800; n=43), the Royal Household (1808-1947; n=24), eBay (1840-2016; n=65), Dartington "
    "Crystal catalogues (1967-2017; n=180) and John Lewis (2016; n=99). Total capacity of the bowl was recorded."),
  A(Z, "The wine glasses studied > Wine glass capacity since 1700, 1st paragraph; Abstract",
    "Wine glass capacity increased from 66 mL (standard deviation 21.69) in the 1700s",
    "Mean capacity rose from 66 mL (SD 21.69) in the 1700s to 417 mL (SD 170) in the 2000s; the mean in 2016-17 was 449 mL (SD 161); "
    "the increase was gradual until the 1990s, when it became more marked. The abstract says capacity increased sevenfold in 300 years. "
    "Editors' calculation: 449 divided by 66 is about 6.8."),
  A(Z, "The wine glasses studied > Increasing glass sizes, 2nd paragraph",
    "We do not know how representative of their periods the glasses we observed are",
    "The authors do not know how representative the glasses were of their periods in range or popularity, could not obtain sales "
    "data, and do not know whether the trend holds in other countries.", role="qualifies"),
  A(Z, "Glass size and consumption, 1st paragraph",
    "We cannot infer that the increase in glass size and the rise in wine consumption",
    "The authors cannot infer that the increase in glass size and the rise in wine consumption in England are causally linked, nor "
    "that reducing glass size would cut drinking; larger glasses may have contributed along with lower prices, availability and "
    "marketing.", role="qualifies"),
  A(Z, "Glass size and consumption > Wine sales, 1st paragraph",
    "This effect was replicated in one of two additional bars studied.",
    "The authors' own earlier study found that serving wine in larger glasses increased sales by almost 10% against smaller glasses; "
    "the effect was replicated in one of two additional bars studied (a further study, cited, not read here).", role="qualifies"),
  A(Z, "Funding note",
    "funded by the National Institute of Health Research Senior Investigator Award",
    "Funded by a National Institute of Health Research Senior Investigator Award to TMM; the funder had no role in the study; no "
    "competing interests declared.", role="qualifies"),
 ],
 "grade": G(1, "Glass sizes switched in a fixed order, not at random, in one venue, with Easter in one larger-glass fortnight; sales, "
               "not drinking; the 300-year series is a convenience collection of glasses with no sales data.",
            "very-low",
            "A non-randomized field study and a descriptive series start low; rated down once for the design and the one venue: very low. "
            "The answer states a link between bigger glasses and more wine sold in one place, and that glasses grew, not that bigger "
            "glasses cause more drinking.",
            imp=(0, "The overall interval excludes no difference only narrowly (1.9 to 17.5); the restaurant and smaller-glass results are imprecise, which the answer says."),
            ind=(0, "Rated as worded: sales in one venue, not drinking at home or elsewhere.")),
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "New answer drafted from the PMC full texts of Pechey et al. (2016) and Zupan et al. (2017) by the v65 writer (batch h34)."}],
 "plain": ("Does a bigger wine glass make you drink more, even if the pour is the same? In one bar-restaurant in Cambridge, England, it "
           "seemed to. Researchers swapped the glasses every two weeks while the measures, menu and prices stayed the same. In the weeks "
           "with bigger glasses, about 9 in 100 more wine was sold than with the usual glass, and about 14 in 100 more in the bar, where "
           "almost all wine was sold by the glass. Smaller glasses made no clear difference. In a second study, some of the same researchers measured 411 English wine "
           "glasses from 1700 to 2017 and found they now hold about seven times as much, most of the growth since the 1990s. But this "
           "was one venue, the glasses were not switched at random, one big-glass fortnight fell at Easter, and the study counted sales, "
           "not what people drank. The researchers say it needs repeating, and that the growth of glasses does not show they caused "
           "more drinking."),
 "verification": V(),
}

# ------------------------------------------------------------------ claim 3: race and pain relief in ambulances
R = "brunson_2023"
c3 = {
 "id": "cl_opi_ambulance_race_pain",
 "substance": "prescription-opioids",
 "section": 12,
 "statement": (
  "In US ambulance records, Black patients in severe pain from an injury were much less often given an opioid or ketamine than white "
  "patients, although their pain was recorded almost as often; the records show the gap, not its cause. In 4,781,396 emergency "
  "(911) calls in 2019 to 2021 for acute painful injuries such as fractures and burns, in patients aged 14 to 99 treated and taken to "
  "hospital by road by advanced life support paramedics (National EMS Information System records; Brunson et al., 2023, JAMA "
  "Network Open; observational cohort with a registered analysis plan), a pain score was recorded for 68.5%; 1,304,783 patients had "
  "a high score (7 to 10 out of 10), and 36.8% of them were given a non-oral opioid or ketamine (ketamine counted only at amounts the "
  "authors took as used for pain), so 63.2% were not, which the authors call inconsistent with guidelines. Adjusted for age, gender, "
  "time with the paramedic, agency size, urban or rural setting, region, year, the pain score and the agency, Black patients with "
  "high pain had about half the odds of white patients of being given an opioid or ketamine (adjusted odds ratio 0.53, 95% CI 0.52 "
  "to 0.54; the paper's words, 'about half as likely', describe odds, and with treatment this common the gap in chances is smaller "
  "than in odds, editors' note), while their odds of having a pain score recorded were close to white patients' (0.96, 0.95 to "
  "0.97). American Indian or Alaska Native patients also had about half the odds of medicine (0.53, 0.50 to 0.56) and the lowest "
  "odds of a recorded pain score (0.74, 0.71 to 0.76); every other group had lower adjusted odds on both, with marginal evidence for "
  "people of more than one race. Limits: records show associations, not causes, as the authors say; they cannot show what crews "
  "thought, whether patients asked for or turned down medicine, or whether another unit at the scene gave it; race and ethnicity "
  "were missing for 15.6% of calls (4.1% to 48.7% by region), with some sign that this was not at random, and the record cannot say "
  "whether race was self-reported or judged by the crew; insurance and other factors could not be adjusted for; agencies that never "
  "recorded a pain score or never gave an opioid or ketamine were left out; limiting the study to injuries may make the gaps look "
  "smaller than elsewhere, the authors suggest. As possible causes they could not test, the authors name people declining opioids "
  "for fear of addiction or overstating pain to get them, agencies' record-keeping, and implicit or explicit bias among paramedics. "
  "Certainty: very low. Status: single study."),
 "population": "4,781,396 US emergency (911) ambulance calls, 2019-2021, for acute painful injuries in patients aged 14 to 99 treated and transported by advanced life support paramedics; 1,304,783 with a recorded pain score of 7 to 10",
 "exposure": "Patient race and ethnicity as recorded (Black, American Indian or Alaska Native, Asian, Hispanic or Latino, Native Hawaiian or other Pacific Islander, multiple races)",
 "comparator": "White patients",
 "outcome": "A recorded pain score; for patients with a pain score of 7 to 10, being given a non-oral opioid or ketamine",
 "relation": "is-associated-with",
 "magnitude": ("Analgesia with high pain (7-10), adjusted odds ratio against white patients: Black 0.53 (0.52-0.54); American Indian or "
               "Alaska Native 0.53 (0.50-0.56); other groups 7% to 20% lower. Pain score recorded: American Indian or Alaska Native 0.74 "
               "(0.71-0.76), Asian 0.79 (0.77-0.81), Black 0.96 (0.95-0.97). Overall (Table 1): pain score recorded 68.5%; high pain "
               "39.8% of those; analgesia given 36.8% of high-pain patients (63.2% not)."),
 "evidence": [
  A(R, "Methods > Analytic Cohort, 1st and 2nd paragraphs",
    "We selected individual activations from the years 2019 to 2021",
    "Activations from 2019 to 2021, patients aged 14 to 99 in the 50 US states and territories; 911 scene responses by advanced life "
    "support (ALS) paramedics who treated and transported the patient by ground; acute traumatic injuries such as bone fractures or "
    "burns (ICD-10 codes); activations of 5 minutes or less and over 4 hours excluded; only the transporting agency kept; activations "
    "removed from agencies that never recorded a pain score or never gave opioid or ketamine analgesia to a trauma patient."),
  A(R, "Methods > Defining Key Variables, 1st paragraph",
    "we only counted ketamine as analgesia if the dose was 100 mg or less",
    "Pain scored 0 to 10, the highest recorded score used; ketamine counted as analgesia only at doses of 100 mg or less, as doses for "
    "pain are smaller than for other uses; race and ethnicity combined into one variable; recorded by self-report, observer report or "
    "unknown."),
  A(R, "Methods > Statistical Analysis, 1st paragraph",
    "We accounted for agency-level intraclass correlations by fitting a random effect for agency",
    "Multivariable logistic regression with race and ethnicity, age, gender, time spent with the paramedic, agency trauma call volume, "
    "urbanicity, census division and year, with a random effect for agency; for the second aim, patients with a pain score of 7 or "
    "higher, with the exact pain score added as a control."),
  A(R, "Results, 1st paragraph; Table 1",
    "Race and ethnicity were unknown or missing in 744 145 EMS activations",
    "4 781 396 activations met the criteria (median age 59; 52.2% female; Black 742 931, 15.5%; Hispanic or Latino 411 934, 8.6%; White "
    "2 764 499, 57.8%; American Indian or Alaska Native 31 266, 0.7%); race and ethnicity unknown or missing in 744 145, 15.6%. "
    "Table 1: pain score available 3 276 692 (68.5%); high pain (7-10) 1 304 783 (39.8%); among them pain medication given 479 694 "
    "(36.8%), not given 825 089 (63.2%)."),
  A(R, "Results, 2nd paragraph",
    "The largest disparities were seen in American Indian or Alaskan Native (AOR, 0.74",
    "A pain score was recorded in 68.5% of transports. Adjusting for all other factors, every race and ethnicity group had lower odds "
    "of a recorded pain score than White patients: American Indian or Alaskan Native AOR 0.74 (95% CI 0.71-0.76), Asian 0.79 "
    "(0.77-0.81), Black 0.96 (0.95-0.97)."),
  A(R, "Results, 3rd paragraph",
    "Black patients (AOR, 0.53; 95% CI, 0.52-0.54) and American Indian and Alaskan Native",
    "Among patients with high pain, 36.8% received opioid or ketamine analgesia. All racial and ethnic minority groups were less likely "
    "to receive pain medication than White patients after adjustment: Black AOR 0.53 (95% CI 0.52-0.54) and American Indian and "
    "Alaskan Native 0.53 (0.50-0.56), described as only about half as likely; other groups between 7% and 20% less likely."),
  A(R, "Discussion, 3rd and 5th paragraphs",
    "we found that 63.2% of patients reporting high pain were not administered opioids",
    "63.2% of patients reporting high pain were not given opioid or ketamine analgesia, which the authors call inconsistent with "
    "recommended guidelines; there was marginal evidence of a disparity for people of multiple races. Black patients were nearly as "
    "likely as White patients to have a pain score recorded (AOR 0.96), yet with high pain much less likely to receive medication "
    "(AOR 0.53), the largest difference between the two models of any group."),
  A(R, "Discussion, 6th paragraph",
    "The causes of the disparities we observed in pain score recording and analgesia administration",
    "The causes cannot be fully understood from the data. Possible dynamics the authors name: the opioid epidemic, which can lead people "
    "to decline opioids for fear of addiction or to inflate their pain score; states' and agencies' norms on data collection and "
    "reporting, with differential recording of race by region; and implicit or explicit bias among EMS practitioners.", role="qualifies"),
  A(R, "Discussion > Limitations, 1st to 3rd paragraphs; Table 2",
    "The biggest threat to validity, in our view, is that 15.6% of cases",
    "Race and ethnicity were missing for 15.6% of cases, with some evidence of missingness not at random for some groups (Table 2: "
    "from 4.1% in West South Central to 48.7% in New England); medication from another unit excluded from the analysis cannot be seen; "
    "some confounders such as insurance status could not be controlled for.", role="qualifies"),
  A(R, "Discussion > Limitations, 4th paragraph; Discussion, 1st paragraph",
    "The NEMSIS data cannot ascertain whether the race and ethnicity of patients was self-identified",
    "Whether race and ethnicity were self-identified or perceived by EMS practitioners cannot be told; as in all observational research, "
    "only associations, not causal relationships, can be detected. Limiting the study to traumatic injuries may bias results toward "
    "the null, as disparities seem less apparent with clearly painful conditions.", role="qualifies"),
 ],
 "grade": G(1, "Missing race for 15.6% of calls, possibly not at random; race may be the crew's judgement; insurance and patients' "
               "wishes unmeasured.",
            "very-low",
            "National records start low; rated down once for missing and possibly misrecorded race and unmeasured factors: very low. "
            "The answer states that the gap exists in the records, not why.",
            imp=(0, "Over a million calls; narrow intervals."),
            ind=(0, "Rated as worded: US ambulance crews and injuries, 2019-2021.")),
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "New answer drafted from the PMC full text of Brunson et al. (2023) by the v65 writer (batch h34)."}],
 "plain": ("Do Black and white people in severe pain get the same strong painkillers in an ambulance? In US records, no. A study of "
           "about 4.8 million emergency ambulance calls for injuries such as broken bones and burns, from 2019 to 2021, looked at people "
           "who rated their pain 7 to 10 out of 10. Black patients had about half the odds of white patients of being given an opioid or "
           "ketamine, even after things like age, region and the pain score were taken into account, and even though paramedics recorded "
           "their pain almost as often. Native American and Alaska Native patients also got these medicines less often, and were the least "
           "likely to have their pain recorded at all. Overall, nearly 2 in 3 people in severe pain got neither medicine. These are records, "
           "so they show the gap, not its cause: they cannot show what crews thought or whether a patient turned the medicine down. Race "
           "was missing for about 1 in 6 calls, and insurance could not be taken into account."),
 "verification": V(),
}

claims = [c1, c2, c3]

# ------------------------------------------------------------------ lines and cards
TOPIC = "Myths and facts"
simple = {"claims": {
  c1["id"]: {
    "q": "Do ayahuasca church members end up with more drink and smoking problems?",
    "pages": ["dmt-ayahuasca", "alcohol", "nicotine"],
    "short": "No: in a survey of 1,947 members of a Brazilian ayahuasca church, alcohol and tobacco problems were several times rarer than in a national survey.",
    "but": "It shows a link, not a cure: the church is strict about drinking and smoking, and only members who stayed were asked.",
    "how": [
      "From age 25 on, more members than other Brazilians had ever drunk or smoked; fewer had a problem now.",
      "Members who went to more ceremonies, or had belonged more than 3 years, were less likely to have a drink or tobacco problem.",
      "About 1 in 10 members who answered said they had drunk any alcohol in the past year, and about 3 in 100 had used tobacco.",
      "The national figures were from a few years earlier, nothing else was taken into account, and harms of ayahuasca were not asked about.",
    ],
    "how_src": [[B], [B], [B], [B]],
    "rate": "Very low: one survey of volunteers who stayed in a strict church, compared with older national figures without taking other differences into account.",
    "topic": TOPIC, "myth_section": "m-psychedelics"},
  c2["id"]: {
    "q": "Does the size of your wine glass change how much you drink?",
    "pages": ["alcohol"],
    "short": "Possibly yes: in one English bar-restaurant, about 9 in 100 more wine was sold when the same pours came in bigger glasses.",
    "but": "It was one venue, it counted sales rather than drinking, and smaller glasses made no clear difference.",
    "how": [
      "In the bar, where almost all wine was sold by the glass, sales rose about 14 in 100; in the restaurant the rise was not clear.",
      "English wine glasses grew about sevenfold from the 1700s to 2017, most steeply since the 1990s.",
      "The 300-year study measured how much glasses hold, not how much was poured, and cannot show bigger glasses caused more drinking.",
      "The two studies share authors, and the bar study's authors say its result needs repeating.",
    ],
    "how_src": [[P], [Z], [Z], [P, Z]],
    "rate": "Very low: one venue, glasses switched every two weeks in a set order rather than at random, and sales counted rather than drinking.",
    "topic": TOPIC, "myth_section": "m-everyday"},
  c3["id"]: {
    "q": "In an ambulance, do Black and white patients get the same painkillers?",
    "pages": ["prescription-opioids", "ketamine", "general"],
    "short": "No: across 4.8 million US ambulance calls for injuries, Black patients in severe pain had about half the odds of white patients of getting an opioid or ketamine.",
    "but": "These are records, not causes: they cannot show what crews thought or whether patients turned the medicine down.",
    "how": [
      "Black patients' pain was recorded almost as often as white patients'; the gap came at the medicine.",
      "Native American and Alaska Native patients were the least likely to have their pain recorded, and also had about half the odds of medicine.",
      "Overall, nearly 2 in 3 people in severe pain got neither an opioid nor ketamine.",
      "Race was missing for about 1 in 6 calls, and insurance could not be taken into account.",
    ],
    "how_src": [[R], [R], [R], [R]],
    "rate": "Very low: one set of national records; race was missing or possibly judged by the crew in many calls, and patients' wishes and insurance were unknown.",
    "topic": TOPIC, "myth_section": "m-opioids"},
},
 "tf": {
  "dmt-ayahuasca": [
    {"claim": c1["id"], "statement": "In a big Brazilian survey, members of an ayahuasca church had drink problems far less often than people nationally.",
     "answer": True, "why": "Under 5 in 100 members in any age group, against 10 to 19 in 100 nationally. It shows a link, not that the brew caused it."},
    {"claim": c1["id"], "statement": "Members of that ayahuasca church were less likely than other Brazilians ever to have drunk or smoked.",
     "answer": False, "why": "From age 25 on, more members had ever drunk or smoked. Fewer had a problem now."},
  ],
  "alcohol": [
    {"claim": c1["id"], "statement": "In one Brazilian ayahuasca church, members who went to more ceremonies were less likely to have a drink problem.",
     "answer": True, "why": "That was the link inside the church. The church is strict about drinking, so its rules may explain part of it."},
    {"claim": c1["id"], "statement": "A survey of an ayahuasca church proved that ayahuasca treats drink problems.",
     "answer": False, "why": "It was a one-time survey of people who stayed in the church. It shows a link, not a cure."},
    {"claim": c2["id"], "statement": "In an English bar-restaurant, more wine was sold when the same pours were served in bigger glasses.",
     "answer": True, "why": "About 9 in 100 more wine was sold in the bigger-glass weeks. It was one venue, and it counted sales, not drinking."},
    {"claim": c2["id"], "statement": "In that bar-restaurant study, smaller wine glasses clearly cut the wine sold.",
     "answer": False, "why": "The results for the smaller glass were unclear either way."},
  ],
  "nicotine": [
    {"claim": c1["id"], "statement": "Tobacco problems were rarer in members of a Brazilian ayahuasca church than in a national survey.",
     "answer": True, "why": "Under 3 in 100 members in every age group, against 9 to 12 in 100 nationally. The national figures were from a few years earlier."},
    {"claim": c1["id"], "statement": "In that ayahuasca church, members who had belonged longer were more likely to smoke.",
     "answer": False, "why": "Members of more than 3 years were less likely to have smoked in the past year or to have a tobacco problem."},
  ],
  "prescription-opioids": [
    {"claim": c3["id"], "statement": "In US ambulance records, Black patients in severe pain were less often given an opioid or ketamine than white patients.",
     "answer": True, "why": "Their odds were about half those of white patients, after other factors were taken into account. Records show the gap, not its cause."},
    {"claim": c3["id"], "statement": "In that study, Black patients missed out on opioids mainly because paramedics did not record their pain.",
     "answer": False, "why": "Their pain was recorded almost as often as white patients'. The gap came when it was time for medicine."},
  ],
  "ketamine": [
    {"claim": c3["id"], "statement": "In US ambulances, most injured people in severe pain were given an opioid or ketamine.",
     "answer": False, "why": "Of people whose pain was recorded at 7 to 10 out of 10, about 63 in 100 got neither."},
    {"claim": c3["id"], "statement": "In US ambulance records, Black and white patients in severe pain had the same chance of getting ketamine or an opioid.",
     "answer": False, "why": "Black patients' odds were about half those of white patients, after other factors were taken into account."},
  ],
  "general": [
    {"claim": c3["id"], "statement": "Native American and Alaska Native patients were the least likely to have their pain recorded by US paramedics.",
     "answer": True, "why": "Their odds of a recorded pain score were about a quarter lower than white patients'. Small numbers and missing race records may play a part."},
    {"claim": c3["id"], "statement": "That US ambulance study shows why the gap in pain medicine happened.",
     "answer": False, "why": "Records cannot show what crews thought or whether patients turned medicine down. The authors name bias among several possible causes."},
  ],
 }}

# ------------------------------------------------------------------ slim cards
def card(ref, sub, design, detail, can, cannot, n, recruit, sel, meas, controls, premorbid, instr, oper, nout, eff, cov, prereg,
         shows, claimed, gap, rep, timeline, funder, coi, settle, rob, rob_overall, rob_reason, issues, kf):
    return {"id": "sc_" + ref, "substance": sub, "reference": ref, "design": design, "design_detail": detail,
            "can_establish": can, "cannot_establish": cannot,
            "sample": {"n_total": n, "recruitment": recruit, "selection_effects": sel},
            "exposure": {"measurement": meas, "polysubstance": "Not reported."},
            "comparison": {"controls": controls, "unmeasured_premorbid": premorbid},
            "outcomes": {"instruments": instr, "operationalization": oper, "n_outcomes_tested": nout, "multiplicity_correction": "None reported."},
            "analysis": {"effect_sizes": eff, "covariates": cov, "preregistration": prereg},
            "interpretation_gap": {"results_show": shows, "claimed": claimed, "gap_assessment": gap},
            "replication": {"status": rep, "timeline": timeline},
            "funding": {"funder": funder, "declared_conflicts": coi},
            "what_would_settle_it": settle,
            "risk_of_bias": {"instrument": "editors-qualitative", "domains": rob, "overall": rob_overall, "reasoning": rob_reason},
            "reporting_issues": issues,
            "key_findings": [{"finding": f, "page": "PMC HTML", "locator": l} for f, l in kf],
            "verification": {"status": "first-pass", "first_pass_by": "AI reader 1553 (v65 writer)", "first_pass_on": D, "source_read": SRC[ref]}}


cards = {
 ("dmt-ayahuasca", B): card(B, "dmt-ayahuasca", "cross-sectional",
   "One-time survey of UDV church members (2009-2011) compared with 2005 Brazilian household-survey norms; regressions within the church.",
   "Whether disorder rates in members differ from national norms, and links with ceremony attendance and membership length.",
   "That ayahuasca or the church caused fewer disorders; outcomes in people who left.",
   1947, "Volunteers among members attending 35 temples on one day each, via the church's Scientific Committee (Methods > Design; Recruitment).",
   "Self-selection of members who stayed; church helped recruit.", "Self-reported ceremonies in the past 12 months and years of membership.",
   "2005 national household survey norms (n = 7,939) by age band.", "Not measured; no adjustment in the norm comparison.",
   "SAMHSA-based six-question disorder screen; WHO-based use questionnaire.", "Disorder = two or more positive answers.", 12,
   "Alcohol use disorder 4.9/2.3/1.0% vs 19.2/14.7/10.4%; per-ceremony OR 0.946; membership > 3 years OR 0.169.",
   "Age, gender, education (within-church models only).", "none",
   "Members had fewer current alcohol and tobacco use disorders than national norms despite more lifetime use.",
   "Ritual ayahuasca likely caused the reduction; strong support for therapeutic effects.", "substantial",
   "partially-replicated", [{"year": 2018, "event": "Authors cite smaller earlier studies of ayahuasca church members with less recent alcohol use (not read)."}],
   "CNPq grants, Fulbright Fellowship, Universidade Estadual de Santa Cruz.", "None declared.",
   "A prospective study of new members and comparable non-members, with harms recorded.",
   [{"domain": "Selection", "judgment": "high", "note": "Volunteers who stayed in the church."},
    {"domain": "Comparison", "judgment": "high", "note": "Unadjusted comparison with older national norms; age bands differ between Methods and tables."}],
   "high", "Large sample but self-selected, self-reported and compared crudely with older norms.",
   [{"issue": "Methods give the norms' age bands as 18-25, 26-34, over 34; Tables 3 and 4 use 18-24, 25-34, 35 and over. Text says all lifetime differences but tobacco 18-24 had p < 0.001; Table 3 gives p 0.029 for alcohol 18-24.", "page": "PMC HTML"}],
   [("Current alcohol and tobacco use disorder lower than national norms in every age band.", "Results > current use disorder, 1st paragraph; Table 4"),
    ("More lifetime alcohol and tobacco use at 25 and over.", "Results > lifetime use, 1st paragraph; Table 3"),
    ("More ceremonies and > 3 years of membership linked with lower odds of disorders.", "Results > regressions; Tables 5 and 6")]),
 ("alcohol", Z): card(Z, "alcohol", "survey",
   "Descriptive series of the capacity of 411 English wine glasses, 1700-2017, from five sources, with non-parametric regression.",
   "How the capacity of the glasses measured changed over time.",
   "How much was poured or drunk; that glass size caused more drinking; representativeness.",
   411, "Museum, Royal Household, eBay, Dartington catalogues, John Lewis (The wine glasses studied).",
   "Convenience sources; smaller glasses may survive longer.", "Bowl capacity by weighing with water or from listings.",
   "Earlier periods.", "Not applicable.", "Capacity in mL.", "Mean by period.", 1,
   "66 mL in the 1700s to 417 mL in the 2000s; 449 mL in 2016-17.", "None.", "none",
   "Wine glass capacity rose about sevenfold, most steeply since the 1990s.",
   "Larger glasses may have contributed to more drinking; smaller glasses could reduce it.", "minor",
   "not-attempted", [], "National Institute of Health Research Senior Investigator Award.", "None declared.",
   "Representative sales data on glasses, with measured drinking.",
   [{"domain": "Sampling", "judgment": "some-concerns", "note": "Convenience sources, no sales data."}],
   "some-concerns", "A descriptive series; the authors state its limits.", [],
   [("Capacity 66 mL (1700s) to 417 mL (2000s) and 449 mL (2016-17).", "The wine glasses studied > Wine glass capacity since 1700, 1st paragraph")]),
 ("alcohol", P): card(P, "alcohol", "prospective-cohort",
   "Field study with a multiple treatment reversal design (ABACBACA, fortnightly) in one Cambridge bar-restaurant, 2015.",
   "Whether wine sales changed with glass size in this venue with portions unchanged.",
   "Effects on drinking itself, at home, or in other venues; randomized-level causal certainty.",
   None, "One independent establishment's till records (Methods > Setting).", "One affluent-city venue.",
   "Glass size in use each fortnight (300, 370, 250 ml).", "Standard-glass fortnights.", "Easter overlapped a larger-glass fortnight.",
   "Daily volume of wine sold (ml) from till records.", "Regression with day of week, other sales and temperature.", 3,
   "Larger vs standard +9.4% (1.9 to 17.5); bar +14.4%; restaurant +8.2% (−2.5 to 20.1); smaller inconclusive.",
   "Day of week, other daily sales, maximum temperature.", "registered",
   "Larger glasses went with more wine sold, mainly in the bar; smaller glasses inconclusive.",
   "Glass size can affect consumption; needs replication.", "minor",
   "partially-replicated", [{"year": 2017, "event": "Zupan et al. report the effect repeated in one of two further bars (not read)."}],
   "Department of Health Policy Research Programme.", "None declared.",
   "Randomized trials across many venues, measuring drinking.",
   [{"domain": "Design", "judgment": "high", "note": "Non-randomized reversal design; Easter overlap."}],
   "high", "The authors call the design at higher risk of bias than an experiment.", [],
   [("Larger glasses: daily wine sales +9.4% (1.9 to 17.5); bar +14.4% (3.3 to 26.7).", "Results, 2nd paragraph; Table 2")]),
 ("prescription-opioids", R): card(R, "prescription-opioids", "registry",
   "Retrospective cohort of US NEMSIS ambulance records, 2019-2021, injuries treated by ALS paramedics; mixed-effects logistic regression.",
   "Whether race and ethnicity were associated with recorded pain scores and with opioid or ketamine analgesia for high pain.",
   "Why the gaps exist; patients' wishes; medication by other units.",
   4781396, "All qualifying 911 activations in NEMSIS (Methods > Analytic Cohort).",
   "Agencies that never recorded pain or gave analgesia removed; race missing 15.6%.", "Race and ethnicity as recorded (self-report or observer).",
   "White patients.", "Insurance and other factors not measured.", "Pain score recorded; non-oral opioid or ketamine given.",
   "Binary outcomes; high pain = 7-10.", 2,
   "Analgesia with high pain: Black AOR 0.53 (0.52-0.54); AIAN 0.53. Pain score recorded: AIAN 0.74, Black 0.96.",
   "Age, gender, encounter time, agency volume, urbanicity, census division, year, pain score; agency random effect.", "registered",
   "Minority groups had lower adjusted odds of recorded pain and of analgesia for high pain.",
   "Pain is not treated equitably in the prehospital setting.", "minor",
   "not-attempted", [], "Not stated in the PMC text.", "Not stated in the PMC text.",
   "Studies with complete self-reported race, patients' requests and refusals, and insurance.",
   [{"domain": "Missing data", "judgment": "some-concerns", "note": "Race missing 15.6%, possibly not at random."},
    {"domain": "Confounding", "judgment": "some-concerns", "note": "Insurance and patient preference unmeasured."}],
   "some-concerns", "Very large national records with sensitivity analyses; missing race and unmeasured factors remain.", [],
   [("High pain: Black patients AOR 0.53 (0.52-0.54) for opioid or ketamine.", "Results, 3rd paragraph"),
    ("Pain score recorded: Black AOR 0.96; AIAN 0.74.", "Results, 2nd paragraph"),
    ("63.2% of high-pain patients got no opioid or ketamine.", "Table 1; Discussion, 3rd paragraph")]),
}

(ROOT / "data/claims/_incoming/v65_w1553.json").write_text(json.dumps(claims, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
(ROOT / "data/verification/v65/h34/w1553_simple.json").write_text(json.dumps(simple, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
for (folder, ref), c in cards.items():
    p = ROOT / "data/study-cards/_incoming" / folder / f"sc_{ref}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(c, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("ok")
