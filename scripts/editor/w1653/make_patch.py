#!/usr/bin/env python3
"""Writer 1653 (h36): builds data/claims/_incoming/patch_v65_w1653.json (wunderli_2018 into cl_mdma_social_functioning)."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
SR = "PMC full text PMC5888715 (all sections, Tables 1 to 3; figures are not in the text)"
def a(locator, locate, extracted, role):
    return {"reference": "wunderli_2018", "study_card": "sc_wunderli_2018", "page": "PMC HTML", "locator": locator,
            "locate": locate, "extracted": extracted, "role": role, "anchor_status": "ai-located",
            "located_by": "AI reader 1653 (v65 writer), from the PMC HTML full text", "located_on": "2026-12-18", "source_read": SR}
ev = [
 a("Methods > Participants, 1st paragraph; Table 1",
   "38 participants were identified as MDMA-preferring users and included in the analyses",
   "Zurich Cocaine Cognition Study: 53 people with long-term MDMA use recruited online and by flyers; only those whose self-reported use was confirmed by hair analysis and whose MDMA hair levels exceeded their cocaine and amphetamine levels were kept, 38 in all, against 56 MDMA-naive controls, aged 18 to 60. Groups matched for age (mean 25.8 and 25.9), sex, verbal intelligence, years of education, depression scores and weekly cannabis use; more of the MDMA group had used cannabis in the past 6 months (76.3% against 53.5%, p = .03). Last MDMA use on average 25.1 days before.",
   "supports"),
 a("Methods > Participants, 2nd and 3rd paragraphs",
   "All participants were asked to abstain from illegal substances for at least 3 days",
   "MDMA had to be the main drug, with long or regular use in the past year and abstinence of less than 6 months; people with psychiatric disorders other than MDMA, alcohol and nicotine use problems, with neurological disease, opioid use or daily cannabis use were excluded. All were asked to avoid illegal drugs for at least 3 days and alcohol for 24 hours before testing, checked by urine screens.",
   "qualifies"),
 a("Results > Social Cognition, 1st paragraph; Table 2",
   "indicating a better cognitive empathy performance of MDMA users compared with drug-naïve controls",
   "Cognitive empathy (working out others' thoughts and feelings) was better in the MDMA group: combined score d = .62; film task (MASC) d = .50, 36.4 against 34.8 correct; picture task (MET) d = .39, 25.3 against 23.8 (P = .05). Driven by better recognition of positive emotions (d = .47) and less over-reading of others' minds (d = .51).",
   "supports"),
 a("Results > Social Cognition, 2nd paragraph; Table 2",
   "Regarding emotional empathy (MET), no significant group and group*sex interaction effects occurred",
   "Emotional empathy (feeling with others) did not differ between the groups (P > .24); women rated higher than men (d = .58).",
   "supports"),
 a("Results > Social Decision-Making, 1st paragraph",
   "53% of the MDMA users chose the only fair point distribution",
   "In two money games with real payouts, the MDMA group kept less for themselves (combined payoff 63.2 against 67.9; d = .41, P < .05), mainly in the Distribution Game (d = .56), where 53% of them chose the only fair split against 25% of controls (p = .006).",
   "supports"),
 a("Results > Regression Models, 2nd paragraph",
   "only higher MDMA hair concentration significantly predicted lower cognitive empathy",
   "Within the 38 people in the MDMA group, higher MDMA hair concentration predicted lower cognitive empathy (β = -.324, t = -2.13, P < .05; the abstract gives β = -.34, t = -2.12); adding amphetamine and cocaine hair levels and self-reported cannabis, alcohol and nicotine use did not change this. Hair MDMA predicted neither emotional empathy (P = .35) nor prosocial behaviour (P = .32).",
   "qualifies"),
 a("Results > Clinical Measures, 1st paragraph; Table 3",
   "MDMA users reported significantly more ADHD symptoms than controls (d=.66)",
   "The MDMA group reported more ADHD symptoms (d = .66), more impulsivity (d = .53) and more novelty seeking (d = .57) than controls.",
   "qualifies"),
 a("Discussion, 3rd and 4th paragraphs",
   "is a preexisting trait or rather a consequence of regular MDMA consumption cannot be explained",
   "The authors say a cross-sectional study cannot tell whether the MDMA group's more prosocial behaviour was there before or follows from use, and that causal readings of drug effects from such a study are speculative; they read the within-group link as a possible harmful long-term effect of MDMA on social cognition and call for a longitudinal study.",
   "qualifies"),
 a("Discussion, 5th paragraph",
   "might therefore not be generalizable to the prototypical recreational polydrug MDMA user",
   "Limits named by the authors: alcohol, nicotine and cannabis use self-reported; the harmful effect rests only on the correlation between past 3 to 6 months of use in hair and current cognitive empathy; the sample includes 26 people who used MDMA but almost no other stimulants and may not apply to people who use many drugs; the oxytocin samples were small.",
   "qualifies"),
 a("Discussion, 6th paragraph",
   "we suggest that the superior cognitive empathy of MDMA users is not a consequence",
   "The authors conclude that people who mainly use MDMA might be described as socially high-performing; because severe long-term use seems to harm cognitive empathy, they suggest their better cognitive empathy is a predisposition for MDMA use rather than a consequence of it.",
   "qualifies"),
 a("Funding, 1st paragraph; Back matter > Statement of interest, 1st paragraph",
   "This work was supported by grants from the Swiss National Science Foundation",
   "Funded by the Swiss National Science Foundation; all authors declare no competing interests for this work (one author received industry funding and speaker fees for other projects).",
   "qualifies"),
]
ADD = (" A second, independent study, in Zurich (Wunderli et al., 2018; funded by the Swiss National Science Foundation; no competing interests declared for this work), "
 "tested 38 adults who mainly used MDMA (their use confirmed and measured by hair analysis, with MDMA above cocaine and amphetamine in each; last use on average 25.1 days earlier; asked to avoid illegal drugs for at least 3 days before testing, checked by urine tests) "
 "and 56 adults who had never used it, matched for age (mean about 26), sex, verbal intelligence, schooling, depression scores and weekly cannabis use, though more of the MDMA group had used cannabis in the past six months (76.3% against 53.5%). "
 "On lab tasks, the MDMA group was better than the comparison group at working out what others thought and felt (cognitive empathy: film task d = 0.50, picture task d = 0.39, combined d = 0.62), mostly through recognising positive emotions better and reading too much into others' minds less often; they did not differ in emotional empathy (feeling with others). "
 "In two money games with real payouts they kept less for themselves (d = 0.41), and in one game 53% of them chose the only fair split, against 25% of the comparison group. "
 "But within the MDMA group, more MDMA in hair went with lower cognitive empathy (β = −0.324 in the Results; −0.34 in the abstract), which held after allowing for amphetamine, cocaine, cannabis, alcohol and nicotine use; hair MDMA was not linked with emotional empathy or fair play. "
 "The MDMA group also reported more ADHD symptoms (d = 0.66), impulsivity (d = 0.53) and novelty seeking (d = 0.57). "
 "Limits: small and measured once, so it shows links, not causes; lab tasks and games, not daily social life; the authors suggest that people with strong social understanding may be drawn to MDMA rather than made so by it, and that heavy long-term use may harm cognitive empathy, while saying that causal readings from such a study are speculative; 26 of the 38 used almost no other stimulants, so the results may not apply to people who use many drugs; alcohol, nicotine and cannabis use were self-reported. "
 "Certainty: very low. Status: mixed.")
PLAIN = ("Does ecstasy leave people withdrawn and unable to cope with others? Two studies say no, on average. In a big US survey of 214,505 adults, people who had ever taken ecstasy said they had slightly less trouble with strangers and with social life in their worst month of the past year, not more, than people who had not; LSD went the other way. "
 "In a small Zurich study, 38 people who mainly used ecstasy, checked by hair tests, were better than 56 people who never had at working out what others thought and felt, felt with others just as much, and more often shared money fairly. "
 "But in that study, people with more ecstasy in their hair did worse at reading others, which may point to harm from heavy use. Both studies looked at one point in time, so they cannot say what came first: the authors think socially skilled people may be drawn to ecstasy. Nobody tested what the survey's people took, and ecstasy's risks are real and covered in other answers.")
patch = [{
 "claim": "cl_mdma_social_functioning",
 "expect": {"version": "0.1.3", "grade.certainty": "very-low", "status": "single-study"},
 "replace": [
  ["statement", " Certainty: very low. Status: single-study.", ADD],
  ["population", "had ever used MDMA/ecstasy)", "had ever used MDMA/ecstasy); and 38 adults in Zurich who mainly used MDMA, confirmed by hair analysis, with 56 adults who had never used it (Wunderli et al., 2018)"],
  ["exposure", "Ever having used MDMA/ecstasy (self-reported)", "Ever having used MDMA/ecstasy (self-reported); in the Zurich study, regular MDMA use measured by hair analysis"],
  ["comparator", "adjusted for demographics, risky behaviour and other drug use", "adjusted for demographics, risky behaviour and other drug use; in the Zurich study, matched adults who had never used MDMA"],
  ["outcome", "in the worst month of the past year", "in the worst month of the past year; in the Zurich study, cognitive and emotional empathy on lab tasks and fairness in money games"],
  ["magnitude", "LSD: 1.13 and 1.11, higher odds.", "LSD: 1.13 and 1.11, higher odds. Zurich study: cognitive empathy d = 0.62 better in the MDMA group (film task 0.50, picture task 0.39); emotional empathy no difference; less self-serving in money games d = 0.41, fair split 53% against 25%; within the MDMA group, more hair MDMA with lower cognitive empathy (β = −0.324)."],
  ["grade.reasoning", "One study: single-study.", "Adding a small cross-sectional lab study (Wunderli et al., 2018), with the same limits, does not change the rating. Two independent studies find no social deficit on average, but they measure different things and the second finds lower cognitive empathy with more MDMA: mixed."]
 ],
 "set": {
  "plain": PLAIN,
  "status": "mixed",
  "grade.domains.inconsistency.note": "Two studies, both finding no social deficit on average among people who had used MDMA; within the Zurich study, more MDMA in hair went with lower cognitive empathy, and within the survey the drugs differ (LSD the other way), as the statement says.",
  "grade.domains.indirectness.note": "The survey measures self-reported social difficulty in the worst month of the past year, in US household adults only; the Zurich study measures empathy on lab tasks and fairness in money games, not daily social life.",
  "grade.domains.imprecision.note": "Very large survey with narrow intervals, though the effects are small and one interval reaches 0.99; the Zurich study is small (38 against 56)."
 },
 "evidence_add": ev,
 "bump": "minor",
 "change": "Wunderli et al. (2018), Zurich, added by AI reader 1653 (v65 writer), batch h36, from the PMC full text (PMC5888715): people who mainly used MDMA showed better cognitive empathy and fairer play than people who never had, while within them more hair MDMA went with lower cognitive empathy; plain rewritten; status single-study to mixed; certainty unchanged (very low); 11 anchors ai-located."
}]
out = ROOT / "data" / "claims" / "_incoming" / "patch_v65_w1653.json"
out.write_text(json.dumps(patch, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote", out)
