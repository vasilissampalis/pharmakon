#!/usr/bin/env python3
"""Writer 1703, batch h37: builds the new answer (Good Samaritan laws), the patch to cl_opi_naloxone_risk_compensation,
slim cards and the lines. Run: python3 -I data/verification/v65/h37/w1703_make.py (from the repository root)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
D = "2026-12-18"
BY = "AI reader 1703 (v65 writer), from the PMC full text"
SRC = {
    "hamilton_2021": "PMC full text PMC9529169 (accepted manuscript, open-access HTML as saved for round h37: all sections and notes; its tables and figures are not in the text read); PubMed abstract (PMID 34091394) compared: same as the manuscript's",
    "dicksongomez_2025": "PMC full text PMC12372395 (version of record, open-access HTML as saved for round h37: all sections and notes)",
    "elliott_2026": "PMC full text PMC13097714 (accepted manuscript, open-access HTML as saved for round h37: all sections and notes; Tables 1 and 2 and Figures 1 and 2 are not in the text read); PubMed abstract (PMID 41352089) compared: same as the manuscript's",
}


def A(ref, locator, locate, extracted, role="supports", quote=None):
    e = {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate}
    if quote: e["quote"] = quote
    e.update({"extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": BY, "located_on": D,
              "source_read": SRC[ref]})
    return e


# ---------------------------------------------------------------- Myth 1: new answer
H = "hamilton_2021"; G = "dicksongomez_2025"
ev1 = [
    A(H, "Results, 1st paragraph",
      "By July 2018, 45 states and DC had a Good Samaritan law",
      "By July 2018, 45 states and DC had an overdose Good Samaritan law: 22 provided protection against arrest and 24 protected against charge, prosecution or other protections; all states had a naloxone access law. Of the 46 jurisdictions with such a law, 36 enacted it in 2013-2018; states typically enacted it within two years of a naloxone access law (21 within a year, 8 within 2 years), and only 2% of state-years had a Good Samaritan law but no naloxone access law."),
    A(H, "Introduction, 3rd and 5th paragraphs",
      "GSL legal protections typically only apply to low-level drug offenses",
      "Good Samaritan laws give limited protection from certain crimes to a person who seeks help for someone who overdosed, sometimes also to the person who overdosed; provisions vary by state, from protection from arrest to protection from charge or prosecution or lesser protections such as sentence mitigation. The protections typically apply only to low-level drug offences such as possessing drugs or drug paraphernalia.",
      role="qualifies"),
    A(H, "Methods > Outcome data, 2nd paragraph; Abstract, Methods; Supplementary Material, note 1",
      "Annual counts of overdose deaths were aggregated in 2013–2018 at the county level",
      "Outcome: annual county counts of overdose deaths, 2013-2018 (chosen as the start of the wave driven by synthetic opioids such as fentanyl), from death records, in 3190 counties in 49 states and DC (Alaska excluded for changes in county boundaries); the abstract gives 3109 US counties."),
    A(H, "Methods > Analysis, 1st and 3rd paragraphs; Methods > Other Covariates, 1st and 2nd paragraphs",
      "pre-law overdose mortality rates act as a comparison group for its post-law",
      "Hierarchical Bayesian spatiotemporal Poisson models of county death counts, with laws measured at state level; each state's rates before a law act as the comparison for its rates after, with year dummies for national trends; the year of enactment and two following years were modelled. Adjusted for county age, race and ethnicity, sex, poverty, income, unemployment and population density, and for state prescription drug monitoring, pain clinic and medical cannabis laws."),
    A(H, "Results > Effects of Good Samaritan Laws and Naloxone Access Laws on Overdose Mortality, 1st paragraph; Abstract, Results",
      "was not associated with a reduction in overdose rates during the year of enactment",
      "A Good Samaritan law protecting from arrest, together with a naloxone access law, compared with the state not having enacted it: all overdose deaths, no reduction in the year of enactment, 3% lower one year after (rate ratio 0.97, credible interval 0.93-0.99) and 7% lower two years after (0.93, 0.89-0.97). Opioid overdose deaths: an increase in the year of enactment (1.05, 95% CI 1.00-1.09), then 10% lower in year two (0.90, 95% CI 0.84-0.96; the abstract gives 0.85-0.95). Heroin and synthetic opioid overdose deaths 11% lower by two years after (0.89, 0.82-0.96)."),
    A(H, "Results > Effects of Good Samaritan Laws and Naloxone Access Laws on Overdose Mortality, 2nd paragraph",
      "were not associated with overdose mortality in the year of enactment",
      "Good Samaritan laws protecting only from charge or prosecution, or giving only mitigation at sentencing, were not associated with overdose deaths in the year of enactment or the two following years; the same held for opioid deaths and heroin and synthetic opioid deaths.",
      role="qualifies"),
    A(H, "Results > Effects of Good Samaritan Laws and Naloxone Access Laws on Overdose Mortality, 3rd paragraph; Discussion, 5th paragraph",
      "this was based on a very small (2%) portion of state-years",
      "Good Samaritan laws of either kind without a naloxone access law were also linked with lower rates of overdose deaths (rate ratio 0.84, 95% CI 0.80-0.88), opioid deaths (0.90, 0.84-0.96) and heroin and synthetic opioid deaths (0.71, 0.65-0.78); the authors note this rests on 2% of state-years from six states, most for less than a year, and say it should be read cautiously.",
      role="qualifies"),
    A(H, "Discussion, 3rd paragraph",
      "may be more effective in reducing fear about contacting emergency services",
      "The authors' reading, not measured in the study: laws protecting from arrest may be more effective in reducing fear of contacting emergency services. They describe a Colorado study (not read here) in which people trained in overdose response, under a law then protecting only from prosecution, would rarely call because they felt they would be arrested on other grounds, such as supervision violations or warrants.",
      role="qualifies"),
    A(H, "Discussion, 4th paragraph",
      "Current GSLs, even those that provide protection from arrest, are still quite limited",
      "The authors write that earlier regional studies found most people unaware of, or with limited knowledge of, their local law; that earlier analyses found police did not always apply the laws as written; and that even laws protecting from arrest are limited, so people may still be arrested or charged for other offences or outstanding warrants.",
      role="qualifies"),
    A(H, "Discussion, 6th paragraph; Supplementary Material, 1st note",
      "as an observational study, these findings are correlative",
      "Limits the authors name: death-certificate codes may misclassify or under-identify deaths (results similar after removing the four states with the poorest data); an observational study, so the findings are correlative, though major county characteristics and key policies were controlled for; only the legal protection of the laws was studied, not other provisions or how they are applied; only three years of law maturation could be examined. The text read is an unedited accepted manuscript.",
      role="qualifies"),
    A(H, "Introduction, 4th paragraph",
      "Three US population-level analyses of GSL impacts on fatal overdoses have been conducted",
      "As the authors report: three earlier US population-level analyses of these laws and fatal overdoses, two finding no significant impact and one a 15% reduction; studies suggest people trained on the laws are more likely to call 911, while knowledge of the laws is often limited among people who seek help and among police and paramedics.",
      role="qualifies"),
    A(G, "Methods, 1st paragraph",
      "We conducted in-depth interviews with people who use opioids and had suffered",
      "In-depth interviews, part of a larger study in two counties (one urban, one suburban) in a midwestern state, with people who use opioids and had had or witnessed an opioid overdose in the past year; recruited through outreach to local drug treatment and harm reduction services and by snowball sampling, sampling for diversity in race, ethnicity and gender; asked what they did at overdoses, whether they gave naloxone or called 911, and what police and emergency medical services did on arrival."),
    A(G, "Results, 1st paragraph",
      "We conducted 66 in-depth interviews, 33 women, average age for all participants 36",
      "66 in-depth interviews, 33 with women, average age 36. Many participants described searches, interrogations and arrests by police after overdoses, although this varied greatly; few officers offered harm reduction materials or referrals to treatment; overdoses frequently occurred in jails and prisons; fear of arrest caused some participants not to call for help."),
    A(G, "Results > 1. Post-overdose responses seldom follow “best practices” when it comes to harm reduction, 1st and 7th paragraphs",
      "they did not trust good samaritan laws to protect them in practice",
      "Most participants knew of the Good Samaritan law but did not trust it to protect them in practice, because there were many exceptions, including for people on probation or parole; having an arrest warrant was another exception participants mentioned."),
    A(G, "Results > 1. Post-overdose responses seldom follow “best practices” when it comes to harm reduction, 3rd and 4th paragraphs",
      "More often, participants reported that they were charged with relatively minor crimes",
      "Participants were most often charged with minor crimes such as possession or carrying paraphernalia; these rarely led to jail time, but people were often taken to jail to document the arrest or citation, and bystanders could wait hours before release, in uncomfortable withdrawal, which weighed in decisions about calling 911. The authors think one account of people jailed after a death may refer to Wisconsin's Len Bias law, a mandatory minimum of 20 years in prison for distribution leading to death or injury."),
    A(G, "Results > 1. Post-overdose responses seldom follow “best practices” when it comes to harm reduction, 5th paragraph",
      "Many participants also described experiences with police that were consistent with public health recommendations",
      "Many participants also described police who did not arrest or interrogate people or confiscate drugs or syringes; the research was in southeastern Wisconsin, and many described very different experiences in neighbouring Illinois, where they were let go, against almost always being arrested in Wisconsin in one account.",
      role="qualifies"),
    A(G, "Results > 1. Post-overdose responses seldom follow “best practices” when it comes to harm reduction, 6th paragraph",
      "Some participants feared being arrested for homicide if they were the ones who provided fentanyl",
      "Some participants feared arrest for homicide if they had provided the fentanyl; the authors note that some US states and Canadian provinces, Wisconsin among them, have recently passed tougher sentences for fentanyl possession than for other drugs; many participants said police often searched and questioned people at the scene."),
    A(G, "Results > 4. Fear of arrest causes some participants not to call for help or practice safe injection practices, 1st and 2nd paragraphs",
      "Participants reported that fear of being arrested prevented them from calling 911",
      "Participants said fear of arrest prevented them from calling 911 at an accidental overdose: Wisconsin had a Good Samaritan law at the time, but they did not trust it to protect them because of its many exceptions. One participant, who did call, said of the law that they will prosecute if they know you provided the drugs.",
      quote="they won’t prosecute, but they will, though"),
    A(G, "Results > 4. Fear of arrest causes some participants not to call for help or practice safe injection practices, 3rd, 5th, 6th, 7th and 8th paragraphs",
      "administering naloxone and waiting to see if that revived their peers",
      "People on probation or parole said they were especially at risk of arrest at an overdose scene. Many participants gave naloxone and waited to see whether it revived the person before calling 911, to avoid arrest; others took a person who overdosed outside the building to protect people inside, left the scene before police came, or left the emergency department against medical advice for fear of arrest."),
    A(G, "Results > 2. Overdoses are frequent in jails, prisons, and halfway houses, 4th and 5th paragraphs",
      "ended up losing privileges after calling for help because he had also done some",
      "In jail, a participant who called for help when his cellmate overdosed lost privileges, because he had also used; incarcerated people were not given overdose education or naloxone, which the authors say may delay reversal and raise the risk of permanent cognitive damage or death."),
    A(G, "Discussion, 1st paragraph",
      "One participant reported permanent hearing loss and other cognitive difficulties after such a delay",
      "The authors write that questioning, searching and arresting people at overdose scenes discourage calls to 911; that delays from waiting to see whether naloxone works can result in death or permanent health problems; one participant reported permanent hearing loss and other cognitive difficulties after such a delay. They cite a recent study (not read here) in which a third of police officers reported making an arrest at an overdose scene in the last six months."),
    A(G, "Discussion, 6th paragraph",
      "We are also limited by the non-representative sample",
      "Limits the authors name: they cannot tell whether referrals or naloxone were missing because they did not exist or were poorly implemented; because laws and programmes vary within small areas and over time, participants' recollections could not be matched to the laws or programmes in effect; the sample is not representative, and some subgroups may have been missed.",
      role="qualifies"),
]

st1 = (
    "Whether a US overdose Good Samaritan law protects a person who calls for help from arrest depends on the law, and in practice it does not always. "
    "By July 2018, 45 US states and the District of Columbia had such a law: 22 protected against arrest and 24 only against charge, prosecution or lesser protections such as mitigation at sentencing, and the protections typically apply only to low-level drug offences such as possessing drugs or paraphernalia (Hamilton et al., 2021). "
    "In death records from US counties in 49 states and DC, 2013 to 2018, when synthetic opioids such as fentanyl drove the rise in deaths (3,190 counties in the methods; the abstract gives 3,109), a law protecting callers from arrest, enacted together with a naloxone access law, compared with each state's rates before it and with states without these laws, went with no lower overdose death rates in the year of enactment, rates 3% lower one year after (rate ratio 0.97, 95% credible interval 0.93 to 0.99) and 7% lower two years after (0.93, 0.89 to 0.97). "
    "Opioid overdose death rates were 5% higher in the year of enactment (1.05, 1.00 to 1.09), then 10% lower two years after (0.90, 0.84 to 0.96 in the results; 0.85 to 0.95 in the abstract), and heroin or synthetic opioid overdose death rates were 11% lower two years after (0.89, 0.82 to 0.96). "
    "Laws protecting only from charge, prosecution or less showed no association with overdose deaths in the year of enactment or the next two. "
    "Laws without a naloxone access law were also linked with lower rates (0.84 for all overdose deaths), but this rests on 2% of state-years in six states, which the authors say to read cautiously. "
    "The authors suggest that protection from arrest may lower the fear of calling emergency services; the study did not measure calls or arrests. "
    "Limits they name: an observational study whose findings are correlative, though adjusted for county population characteristics and other state drug laws; death-certificate codes may misclassify deaths; only the laws' legal protection was studied, not how police applied them; three years after enactment at most. "
    "The earlier US studies they describe were mixed (two found no significant effect on deaths and one a 15% fall). The text read is the accepted manuscript, and its tables are not in it. "
    "In interviews with 66 people who use opioids and had had or witnessed an overdose in the past year (33 women, average age 36), in two counties of southeastern Wisconsin, recruited through treatment and harm reduction services and by referral (Dickson-Gomez et al., 2025), most knew of the Good Samaritan law but did not trust it to protect them: many described being searched, questioned or arrested after overdoses, though this varied greatly, and many also described police who did not arrest anyone, notably in neighbouring Illinois. "
    "Exceptions they named included being on probation or parole and having an outstanding warrant; charges were most often minor (possession of drugs or paraphernalia) and rarely led to jail time, but people were often taken to jail to record the arrest, sometimes waiting hours in withdrawal. "
    "Some feared a homicide charge if they had supplied the fentanyl (the authors note Wisconsin's Len Bias law, a mandatory minimum of 20 years in prison for supplying drugs that lead to a death or injury). "
    "Fear of arrest led some not to call 911; many gave naloxone and waited to see whether it worked before calling, and some left the scene, took the person outside or left the emergency department against medical advice. "
    "In jail, a man who called for help when his cellmate overdosed lost privileges, and incarcerated people were not given naloxone or overdose education. "
    "The authors write that such delays can lead to death or permanent health problems; one participant reported permanent hearing loss and other cognitive difficulties after a delay. "
    "They cite a study (not read here) in which a third of police officers reported making an arrest at the scene of an overdose in the last six months. "
    "Limits: a non-representative sample in one area; people's recollections could not be matched to the laws or programmes in effect at the time; interviews describe experiences, not how often arrests happen. "
    "Neither study counted how often people who called for help were arrested. Certainty: very low. Status: single-study."
)

plain1 = (
    "Does a Good Samaritan law keep you from being arrested if you call for help at an overdose? Not always. "
    "By 2018, 45 US states and Washington DC had such a law, but only 22 protected the caller from arrest; the rest protected only from being charged or prosecuted, or less, and most cover only small drug offences such as possession. "
    "In interviews with 66 people who use opioids in Wisconsin, most knew the law but did not trust it: many said they or others were searched, questioned or arrested after overdoses anyway, for example because they were on probation or had a warrant, though many also met police who did not arrest anyone. "
    "Fear of arrest led some to wait to see whether naloxone worked before calling, or to leave; the authors say such delays can kill or cause lasting harm, and one person reported lasting hearing loss. "
    "Across US counties from 2013 to 2018, laws that protected callers from arrest, passed together with naloxone laws, were linked with 7% lower overdose death rates two years later, after slightly higher opioid death rates in the first year; laws that protected only from charges showed no such link. "
    "That is a link in death records, not proof that the laws saved lives, and the interviews describe what happened to people in one state, not how often it happens."
)

claim1 = {
    "id": "cl_gen_good_samaritan_arrest",
    "substance": "general",
    "section": 11,
    "statement": st1,
    "plain": plain1,
    "population": "US counties in 49 states and the District of Columbia, 2013 to 2018 (3,190 counties in the methods, 3,109 in the abstract; Hamilton et al., 2021); and 66 people who use opioids and had had or witnessed an opioid overdose in the past year, in two counties of southeastern Wisconsin, recruited through treatment and harm reduction services and by referral (Dickson-Gomez et al., 2025)",
    "exposure": "State overdose Good Samaritan laws protecting the caller from arrest, or only from charge, prosecution or less, with or without a naloxone access law (Hamilton); for the interviews, calling or not calling for help at overdoses under Wisconsin's Good Samaritan law (Dickson-Gomez)",
    "comparator": "Each state's own rates before the law and states without these laws, adjusted for county characteristics and other state drug laws (Hamilton); none in the interviews",
    "outcome": "County overdose death rates (all overdoses; opioid overdoses; heroin or synthetic opioid overdoses) in the year of enactment and the two years after (Hamilton); experiences of police, arrest and calling for help at overdoses, as described in interviews (Dickson-Gomez)",
    "relation": "is-associated-with",
    "magnitude": "Hamilton et al. (2021), Results (tables not in the text read): arrest protection with a naloxone access law, all overdose deaths, year of enactment no reduction, year one rate ratio 0.97 (credible interval 0.93 to 0.99), year two 0.93 (0.89 to 0.97); opioid overdose deaths year of enactment 1.05 (1.00 to 1.09), year two 0.90 (0.84 to 0.96; abstract 0.85 to 0.95); heroin or synthetic opioid deaths year two 0.89 (0.82 to 0.96). Charge or prosecution protection: no association. Any Good Samaritan law without a naloxone access law: 0.84 (0.80 to 0.88), 0.90 (0.84 to 0.96), 0.71 (0.65 to 0.78), from 2% of state-years in six states. Laws by July 2018: 45 states and DC, 22 with arrest protection, 24 with charge, prosecution or other protection. Dickson-Gomez et al. (2025): 66 interviews; themes, no counts of arrests.",
    "evidence": ev1,
    "grade": {
        "starting_level": "low",
        "domains": {
            "risk_of_bias": {"levels": 1, "note": "Death-record study across counties: laws enacted mostly together with naloxone access laws, state differences not measured may confound it (the authors call the findings correlative), and death-certificate codes may misclassify drugs; the interviews are a non-representative sample whose recollections could not be matched to the laws in effect."},
            "inconsistency": {"levels": 0, "note": "The two studies answer different parts of the question (deaths; experiences of arrest); the earlier US studies of deaths the authors describe were mixed, which they explain by not separating the kinds of protection or the time lag."},
            "indirectness": {"levels": 0, "note": "Rated as worded: the death-record study measures deaths, not arrests or calls; whether callers are arrested rests on interviews in one US state, said as such."},
            "imprecision": {"levels": 0, "note": "The two-year intervals exclude no change for arrest protection with naloxone access laws; the law without a naloxone law rests on few state-years, reported with the authors' caution."},
            "publication_bias": {"levels": 0, "note": "Not assessable for two studies."},
            "large_effect": {"levels": 0}, "dose_response": {"levels": 0}, "plausible_confounding": {"levels": 0},
        },
        "certainty": "very-low",
        "reasoning": "Observational: starts low; down one for risk of bias (laws enacted together, unmeasured differences between states, possible misclassification of deaths; a non-representative interview sample): very low. Worded as a link: laws protecting callers from arrest, enacted with naloxone access laws, went with lower overdose death rates one and two years later, and laws protecting only from charge or prosecution did not; the study did not measure calls or arrests, so the authors' reading that arrest protection lowers fear of calling is reported as theirs. The interviews show that arrests after overdoses happened in Wisconsin under a Good Samaritan law and that fear of arrest delayed or prevented some calls; they do not show how often. The higher opioid death rate in the year of enactment is reported as plainly as the later fall. Status single-study: one study of deaths and one of experiences, on different parts of the question; the earlier studies are described only second-hand.",
    },
    "status": "single-study",
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": D, "change": "New answer, round v65 h37 (AI reader 1703, v65 writer): Hamilton et al. (2021) and Dickson-Gomez et al. (2025), PMC full texts, for the myth 'Does the law protect you if you call 911 for an overdose?'."}],
    "verification": {"status": "draft", "drafted_by": "AI reader 1703 (v65 writer)", "drafted_on": D},
}

# ---------------------------------------------------------------- Myth 2: patch
E = "elliott_2026"
ev2 = [
    A(E, "Methods > Study Design and Setting, 1st paragraph",
      "recruited using respondent-driven sampling for a two-year longitudinal study",
      "Participants aged 18 or older who reported use of unprescribed opioids in the past 72 hours and lived in the 5 boroughs of New York City, recruited by respondent-driven sampling (coupons to refer people in their opioid-using network) for a two-year longitudinal study of overdose risk behaviour; opioid use verified by a urine test; a baseline survey and up to 24 monthly surveys."),
    A(E, "Abstract, Methods; Methods > Statistical Analysis, 1st paragraph",
      "Longitudinal cohort of 422 NYC residents using unprescribed opioids",
      "422 New York City residents using unprescribed opioids who completed at least three monthly surveys over 24 months. Mixed-effects models with participant-level random effects, unadjusted and adjusted for covariates, with inverse probability weights for loss to follow-up; naloxone protection tested at cutoffs from 1% to 100%; effect modification by race and ethnicity and by gender tested."),
    A(E, "Methods > Measures > Primary Exposure – Proportion of Use Events Protected by Naloxone, 1st paragraph",
      "both naloxone and someone else you trust to administer it present",
      "Each month people reported days of unprescribed opioid use in the past 30 days and times a day; interviewers multiplied these to estimate use events, checked the total with the participant, and asked how many involved both naloxone and someone else they trust to give it present; protected events divided by all events gave the proportion protected. Unprescribed opioids were defined to include pills such as Percocet and OxyContin, buprenorphine, methadone, fentanyl and heroin."),
    A(E, "Methods > Measures > Opioid Risk Behaviors, 1st paragraph; Methods > Measures > Additional Time-varying Covariates, 1st paragraph",
      "across 27 drug use experiences with a theoretical range of 1 to 27",
      "Outcomes: the Opioid Risk Behavior Scale (ORBS-2), past 30-day opioid-related behaviours across six subscales such as prescription opioid misuse, injection drug use and high-risk polysubstance use, scored as a count of 27 drug use experiences (observed range 1-25); and any self-reported drug overdose in the past 30 days, from seven questions."),
    A(E, "Results > Description of the Sample at Baseline, 1st paragraph",
      "Participants had an average of 19.2% of their past 30-day",
      "At baseline: mean age 47.5 years; 35.0% Black and 40.8% Latinx; 64.1% male; 39.1% had ever overdosed and 12.3% had overdosed in the past 30 days; on average 19.2% of past 30-day use events protected; 64.9% had a naloxone kit, but naloxone was available on average 8.1 of the past 30 days; on average 17.3 of 24 surveys completed."),
    A(E, "Results > Degree of Protection, Overdose Risk Behaviors, and Non-Fatal Overdose Events, 1st paragraph",
      "Only thresholds classifying the lowest rate of protection within a wave",
      "Only the lowest thresholds of protection were associated with more risk behaviours: from any protection against none (1% or more against 0%) to 3% or more against 0-2%. Protection for less than half of a month's use showed no significant link. Thresholds of 50% protected or higher went with slightly fewer risk behaviours, though in adjusted models this was not statistically significant at the strictest definitions (above 84%). The authors say this does not fit risk compensation across the sample.",
      role="supports"),
    A(E, "Results > Degree of Protection, Overdose Risk Behaviors, and Non-Fatal Overdose Events, 2nd paragraph",
      "we observed a consistent downward trend in reported overdose events",
      "Reported overdose events fell steadily as protection became more consistent; naloxone and a person to give it went with more overdoses only at the least consistent levels (1-10%); in months protected at least a third of the time (cutoffs of 34% or more), reported overdoses were lower. Above 84% protection, people did not reduce risk behaviours further."),
    A(E, "Results > Characterizing Individuals Who Are Mostly Protected, 1st paragraph; Abstract, Results",
      "This cut point was chosen for its representation of the approximate point",
      "A cutoff of 75% or more of use events protected ('mostly protected') was chosen, the point where both outcomes showed significant findings, and was associated with fewer opioid risk behaviours and overdose events. At baseline, mostly protected participants more often did not live with someone who uses opioids without a prescription (52.5% against 29.7%), more often had ever overdosed (52.5% against 36.8%) and more often had a naloxone kit (85.2% against 61.5%), with naloxone available on more days (18.5 against 6.3)."),
    A(E, "Results > Multivariable Evaluation of Potential Differences by Race/Ethnicity and Gender > Protection with Naloxone (Overall and Race/Ethnicity Stratified Models), 1st paragraph; Discussion, 3rd paragraph",
      "A confident interpretation of this finding would be premature",
      "In the adjusted overall model, protection with naloxone was significantly associated with lower ORBS-2 scores. Race and ethnicity, but not gender, significantly changed the link: Latinx race or ethnicity significantly modified the relationship between protection and risk scores, which the authors say it would be premature to interpret confidently.",
      role="qualifies"),
    A(E, "Discussion, 2nd paragraph",
      "the appearance of compensatory dynamics only emerges when classifying individuals who almost never",
      "The authors' reading: the appearance of risk compensation emerges only when people who almost never use protection are classed as protected, so an any-or-none split could misleadingly suggest it; in mostly protected groups naloxone is linked with slightly fewer risk behaviours, and further study is needed on causal mechanisms.",
      role="qualifies"),
    A(E, "Discussion, 4th paragraph; Acknowledgments",
      "The study was marked by the limitations inherent in self-report and non-representative sampling",
      "Limits the authors name: self-report and non-representative sampling (respondent-driven sampling used to reduce its shortcomings); monthly estimates from daily averages hide day-to-day variation; drug strength and amount not measured. Funded by the US National Institute on Drug Abuse; the authors write that the findings are exploratory and not preregistered.",
      role="qualifies"),
    A(E, "Discussion, 5th paragraph",
      "The experience of being reversed by naloxone is frequently painful",
      "The authors write that no evidence suggests people who use heroin, fentanyl and other unprescribed opioids take greater overdose risks because they feel protected by naloxone, and that being reversed by naloxone is often painful, from withdrawal, and stigmatising, which makes the idea that people would risk overdose for stronger effects naive in their view.",
      role="qualifies"),
]

add_st = (
    " A cohort in New York City (Elliott et al., 2026; the accepted manuscript read, with its tables and figures not in the text) asked the question in a new way: 422 residents aged 18 or older using unprescribed opioids (heroin, fentanyl, methadone, buprenorphine or opioid pills not prescribed to them, by the study's definition), recruited through their networks and with use checked by a urine test, who completed at least three of up to 24 monthly surveys over two years, said each month what share of their opioid use happened with naloxone and someone they trust to give it present ('naloxone protection'), how many of 27 opioid risk behaviours they had in the past 30 days (such as injecting or high-risk mixing of drugs) and whether they had overdosed. "
    "At the start, 64.9% had a naloxone kit, but on average only 19.2% of their use was protected. "
    "In months mostly protected (at least 75% of use), people reported fewer risk behaviours and fewer overdoses than in other months; reported overdoses were lower already from a third of use protected, and risk behaviours went slightly lower from half, though not significantly in adjusted models above 84%. "
    "The other side, stated as plainly: when any protection at all was compared with none (and up to 3% against less), months with some protection went with more risk behaviours, and months protected 1 to 10% of the time with more overdoses; the authors read this as an artefact of classing nearly unprotected months as protected, a reading the data allow but do not prove. "
    "Race and ethnicity, but not gender, changed the link (significantly for Latinx participants), which the authors say is too early to interpret. "
    "People who were mostly protected differed from the start (more often had a kit, more often had overdosed before, less often lived with someone who uses opioids), and the figures are self-reports in one city, from a non-representative sample, a link and not proof that protection lowers risk; the authors call the findings exploratory and not preregistered, and their wider statement that no evidence suggests people take more risks goes beyond one cohort. "
    "No effect sizes are given in the text read."
    " Certainty: very low. Status: replicated."
)

add_plain = (
    "makes people take more risks. In New York, 422 people using opioids not prescribed to them, asked every month for two years, reported fewer risky behaviours and fewer overdoses in months when naloxone and someone they trusted to give it were there for at least three quarters of their use. "
    "But months with just a little of that protection went with more risk-taking and overdoses than months with none, which the authors put down to how the months were counted; the people mostly protected differed from the start, and these were their own reports in one city, a link, not proof. "
)

patch = [{
    "claim": "cl_opi_naloxone_risk_compensation",
    "expect": {"version": "0.8.2", "grade.certainty": "very-low", "status": "replicated"},
    "replace": [
        ["statement", " Certainty: very low. Status: replicated.", add_st],
        ["plain", "makes people take more risks. ", add_plain],
        ["population", "trained in Missouri in 2016-2017 (Winograd et al., 2020)",
         "trained in Missouri in 2016-2017 (Winograd et al., 2020); and 422 New York City residents aged 18 or older using unprescribed opioids, surveyed monthly for up to two years (Elliott et al., 2026)"],
        ["exposure", "an overdose education and naloxone training (Winograd)",
         "an overdose education and naloxone training (Winograd); the share of a month's opioid use with naloxone and a trusted person to give it present, self-reported (Elliott)"],
        ["comparator", "the same professionals before training, with no comparison group (Winograd)",
         "the same professionals before training, with no comparison group (Winograd); months with less naloxone protection, in mixed-effects models adjusted for covariates (Elliott)"],
        ["outcome", "a belief scale from 5 to 25 (Winograd)",
         "a belief scale from 5 to 25 (Winograd); a count of 27 opioid risk behaviours and any self-reported overdose, each in the past 30 days (Elliott)"],
        ["magnitude", "baseline providers 10.93, police 15.00, EMS/fire 14.42.",
         "baseline providers 10.93, police 15.00, EMS/fire 14.42. Elliott et al. (2026), Results (Tables 1 and 2 and Figures 1 and 2 not in the text read; no effect sizes in the text): 422 people; at baseline 19.2% of use events protected and 64.9% with a kit; mostly protected (75% or more) with fewer risk behaviours and overdose events; risk behaviours higher only at the lowest cutoffs (1% against 0% up to 3% against 0-2%), slightly lower from 50%, not significant in adjusted models above 84%; overdoses higher at 1-10%, lower from 34%; race and ethnicity a significant modifier, gender not."],
        ["grade.reasoning", "so certainty stays very low and the status replicated.",
         "so certainty stays very low and the status replicated. Round v65 h37: Elliott et al. (2026), a New York cohort followed monthly for two years, measures protected use itself rather than having been given naloxone, and finds fewer self-reported risk behaviours and overdoses in mostly protected months, in the same direction as the review; but it is observational and self-reported, in one city, exploratory and not preregistered, the mostly protected differed from the start, and the any-or-none comparison went the other way (read by the authors as a classification artefact, reported as their reading). Certainty stays very low and the status replicated."],
    ],
    "evidence_add": ev2,
    "bump": "minor",
    "change": "Round v65 h37 (AI reader 1703, v65 writer): Elliott et al. (2026), PMC full text (accepted manuscript), added: 422 New York City residents using unprescribed opioids, surveyed monthly for two years: fewer self-reported risk behaviours and overdoses in months mostly protected by naloxone and a trusted person; more at the lowest levels of protection against none, stated as plainly; race and ethnicity modified the link; statement, plain, population, exposure, comparator, outcome, magnitude and reasoning; certainty and status unchanged. Verification status back to metadata-verified until the new anchors are checked.",
}]

# ---------------------------------------------------------------- slim cards
def card(ref, sub, **k):
    c = {"id": "sc_" + ref, "substance": sub, "reference": ref}
    c.update(k)
    c["verification"] = {"status": "first-pass", "first_pass_by": "AI reader 1703 (v65 writer)", "first_pass_on": D, "source_read": SRC[ref]}
    return c

cards = {
    ("general", H): card(H, "general",
        design="retrospective-cohort",
        design_detail="County-level death records, 2013 to 2018, 49 US states and DC; hierarchical Bayesian spatiotemporal Poisson models of state Good Samaritan laws (arrest protection, or charge or prosecution protection) with and without naloxone access laws, each state's pre-law rates as its comparison.",
        can_establish="Whether kinds of Good Samaritan law were followed by changes in county overdose death rates, compared with before and with states without them.",
        cannot_establish="That the laws caused the changes, whether people called for help more, or whether callers were arrested.",
        sample={"n_total": 3190, "recruitment": "Registry: all counties with death records in 49 states and DC (Alaska excluded); 3190 in the methods, 3109 in the abstract.", "selection_effects": "Laws enacted mostly together with naloxone access laws; few state-years with a Good Samaritan law alone."},
        exposure={"measurement": "State law databases (PDAPS): Good Samaritan law in place at least 7 months of a year, by kind of protection; naloxone access law.", "polysubstance": "Not applicable; outcomes split into all overdoses, opioid overdoses and heroin or synthetic opioid overdoses."},
        comparison={"controls": "Each state's rates before the law; states without these laws.", "unmeasured_premorbid": "State differences not measured (drug supply, enforcement, how the laws were applied)."},
        outcomes={"instruments": "National Center for Health Statistics multiple cause-of-death files (ICD-10 codes).", "operationalization": "County annual counts of all, opioid and heroin or synthetic opioid overdose deaths.", "n_outcomes_tested": 3, "multiplicity_correction": "None stated."},
        analysis={"effect_sizes": "Arrest protection with naloxone access law: all overdose deaths year two RR 0.93 (0.89-0.97), year one 0.97 (0.93-0.99); opioid deaths year of enactment 1.05 (1.00-1.09), year two 0.90 (0.84-0.96); heroin or synthetic year two 0.89 (0.82-0.96). Charge or prosecution protection: no association.", "preregistration": "none"},
        interpretation_gap={"results_show": "Arrest-protection laws with naloxone access laws went with lower overdose death rates one and two years after enactment; charge-protection laws did not.", "claimed": "Arrest protections may reduce fear of calling and appear more effective; policy makers should consider them.", "gap_assessment": "minor"},
        replication={"status": "mixed", "where_it_stands": "Earlier US studies, as the authors describe them, found no effect (two) or a 15% fall (one), without separating kinds of protection or time lags."},
        funding={"funder": "US National Institute on Drug Abuse (R01DA045872).", "declared_conflicts": "None declared."},
        what_would_settle_it="Studies that count calls to emergency services and arrests at overdoses before and after laws of each kind.",
        risk_of_bias={"instrument": "ROBINS-I", "domains": [
            {"domain": "Bias due to confounding", "judgment": "serious", "note": "Laws enacted together; unmeasured state differences; adjusted for county characteristics and other drug laws."},
            {"domain": "Bias in classification of interventions", "judgment": "moderate", "note": "Law in place at least 7 months; 2018 naloxone laws imputed from 2017."},
            {"domain": "Bias in measurement of outcomes", "judgment": "moderate", "note": "Death-certificate codes may misclassify drugs; sensitivity analysis similar."},
            {"domain": "Bias in selection of the reported result", "judgment": "moderate", "note": "Abstract and results differ on one interval and on the number of counties."}],
            "overall": "serious", "reasoning": "Citable for the association of kinds of law with later death rates; not for causes, calls or arrests."},
        key_findings=[
            {"finding": "By July 2018, 45 states and DC had a law; 22 with arrest protection, 24 with charge, prosecution or other protection.", "page": "PMC HTML", "locator": "Results, 1st paragraph"},
            {"finding": "Arrest protection with a naloxone access law: all overdose deaths 7% lower two years after (RR 0.93); opioid deaths 5% higher in year of enactment, 10% lower in year two; charge protection no association.", "page": "PMC HTML", "locator": "Results > Effects of Good Samaritan Laws and Naloxone Access Laws on Overdose Mortality, 1st and 2nd paragraphs"}],
        reporting_issues=[
            {"issue": "Abstract gives 3109 counties; methods 3190.", "page": "PMC HTML"},
            {"issue": "Opioid deaths year two: abstract CI 0.85-0.95, results 0.84-0.96.", "page": "PMC HTML"}]),
    ("general", G): card(G, "general",
        design="qualitative",
        design_detail="In-depth interviews with 66 people who use opioids and had had or witnessed an overdose in the past year, two counties in southeastern Wisconsin, thematic analysis with constant comparison.",
        can_establish="What people who use opioids describe of police, arrest and calling for help at overdoses under a Good Samaritan law.",
        cannot_establish="How often arrests happen, or whether the law changes deaths or calls.",
        sample={"n_total": 66, "n_by_group": {"women": 33}, "recruitment": "Community: outreach through drug treatment and harm reduction services, and snowball sampling.", "selection_effects": "Non-representative; people in contact with services; some subgroups may be missed."},
        exposure={"measurement": "Self-described overdose experiences.", "polysubstance": "Not addressed."},
        comparison={"controls": "None; experiences compared within the sample (more and less punitive).", "unmeasured_premorbid": "Not applicable."},
        outcomes={"instruments": "Semi-structured in-depth interviews, transcribed, coded in MAXQDA.", "operationalization": "Themes on police and emergency responses, arrests, custody and fear of calling.", "n_outcomes_tested": 0, "multiplicity_correction": "Not applicable."},
        analysis={"effect_sizes": "None; four themes, no counts.", "preregistration": "none"},
        interpretation_gap={"results_show": "Participants described arrests after overdoses despite the law, exceptions such as probation and warrants, and delays or avoidance of calls for fear of arrest; also police who did not arrest.", "claimed": "Criminal justice practices discourage calls to 911 and may raise overdose risk; law enforcement must be engaged in harm reduction.", "gap_assessment": "minor"},
        replication={"status": "n/a", "where_it_stands": "Qualitative; the authors cite other studies of police arrests at overdose scenes."},
        funding={"funder": "Advancing a Healthier Wisconsin Endowment.", "declared_conflicts": "Not stated in the text read."},
        what_would_settle_it="Counts of arrests at overdoses where callers are covered by each kind of law.",
        risk_of_bias={"instrument": "editors-qualitative", "domains": [
            {"domain": "Sampling", "judgment": "some-concerns", "note": "Non-representative, one area."},
            {"domain": "Recall and matching to laws", "judgment": "some-concerns", "note": "Recollections not matched to laws or programmes in effect."}],
            "overall": "some-concerns", "reasoning": "Citable for experiences people described, not for how often they occur."},
        key_findings=[
            {"finding": "Most knew the Good Samaritan law but did not trust it; many exceptions such as probation, parole and warrants.", "page": "PMC HTML", "locator": "Results > 1. ..., 1st and 7th paragraphs"},
            {"finding": "Fear of arrest kept some from calling 911; many gave naloxone and waited before calling.", "page": "PMC HTML", "locator": "Results > 4. ..., 1st and 6th paragraphs"}]),
    ("heroin", E): card(E, "heroin",
        design="prospective-cohort",
        design_detail="Two-year cohort of 422 New York City residents using unprescribed opioids, recruited by respondent-driven sampling, surveyed monthly; mixed-effects models of naloxone protection (share of use with naloxone and a trusted person present) against risk behaviours and overdoses.",
        can_establish="Whether months with more naloxone protection went with more or fewer self-reported risk behaviours and overdoses.",
        cannot_establish="That protection causes lower risk, or what happens outside New York or in people not reached by network sampling.",
        sample={"n_total": 422, "recruitment": "Community: respondent-driven sampling in opioid-using networks; use verified by urine test.", "attrition": "Analytic sample those with at least three surveys; mean 17.3 of 24; inverse probability weights.", "selection_effects": "Non-representative; mostly protected people differed at baseline."},
        exposure={"measurement": "Self-reported monthly share of use events with naloxone and a trusted person present.", "polysubstance": "High-risk polysubstance use is part of the risk scale."},
        comparison={"controls": "Months with lower protection (within and between people).", "unmeasured_premorbid": "Motivation, health and network differences beyond the covariates."},
        outcomes={"instruments": "Opioid Risk Behavior Scale (ORBS-2), 27 items; seven overdose questions.", "operationalization": "Count of risk behaviours in the past 30 days; any self-reported overdose in the past 30 days.", "n_outcomes_tested": 2, "multiplicity_correction": "None; many cutoffs tested."},
        analysis={"effect_sizes": "Not in the text read (Table 2 and Figure 1 absent); 75% or more protection associated with fewer risk behaviours and overdose events; any against none with more risk behaviours.", "preregistration": "none"},
        interpretation_gap={"results_show": "Mostly protected months went with fewer self-reported risk behaviours and overdoses; the lowest protection levels against none went with more.", "claimed": "No support for risk compensation; concerns appear unfounded, reaffirming universal naloxone access.", "gap_assessment": "minor"},
        replication={"status": "n/a", "where_it_stands": "The authors call it the first analysis of naloxone protection and risk behaviours; consistent with earlier before-and-after studies."},
        funding={"funder": "US National Institute on Drug Abuse (R01DA046653).", "declared_conflicts": "None declared."},
        what_would_settle_it="Studies with daily records or measured outcomes that compare people whose protection changes for reasons unrelated to risk.",
        risk_of_bias={"instrument": "ROBINS-E", "domains": [
            {"domain": "Confounding", "judgment": "high", "note": "Mostly protected people differed at baseline; adjusted models only."},
            {"domain": "Measurement of the exposure", "judgment": "some-concerns", "note": "Self-reported monthly estimate."},
            {"domain": "Measurement of the outcome", "judgment": "some-concerns", "note": "Self-reported behaviours and overdoses."},
            {"domain": "Selection of the reported result", "judgment": "some-concerns", "note": "Many cutoffs; exploratory, not preregistered."}],
            "overall": "high", "reasoning": "Citable for the association of protected use with self-reported risk; not for causes."},
        key_findings=[
            {"finding": "Only the lowest protection thresholds against none went with more risk behaviours; 50% or more with slightly fewer.", "page": "PMC HTML", "locator": "Results > Degree of Protection, Overdose Risk Behaviors, and Non-Fatal Overdose Events, 1st paragraph"},
            {"finding": "Overdoses lower from 34% protection; higher only at 1-10%.", "page": "PMC HTML", "locator": "Results > Degree of Protection, Overdose Risk Behaviors, and Non-Fatal Overdose Events, 2nd paragraph"}]),
}

# ---------------------------------------------------------------- lines
simple = {"claims": {
    "cl_gen_good_samaritan_arrest": {
        "q": "Does the law protect you if you call 911 for an overdose?",
        "topic": "Myths and facts", "myth_section": "m-policy",
        "pages": ["general", "heroin", "fentanyl-and-analogues"],
        "short": "Not always. By 2018, only 22 of 46 US laws (45 states and DC) shielded callers from arrest, and in Wisconsin, people described arrests after overdoses anyway.",
        "but": "The arrests come from interviews with 66 people in one state: they show what happened to them, not how often it happens.",
        "how": [
            "Across US counties in 2013 to 2018, laws shielding callers from arrest, passed with naloxone laws, were linked with 7% lower overdose death rates two years on; laws shielding only from charges were not.",
            "In the year those laws came in, opioid overdose death rates were 5% higher; the fall came later, and the study shows a link, not a cause.",
            "In Wisconsin, people said exceptions, such as being on probation or having a warrant, meant arrests anyway, mostly for drugs or needles; some feared a homicide charge.",
            "Fear led some to wait to see if naloxone worked before calling, or to leave; the authors say such delays can kill or cause lasting harm.",
        ],
        "how_src": [[H], [H], [G], [G]],
        "rate": "Very low: one study links laws and death records across US counties, which cannot prove the laws caused the change; the other is interviews with 66 people in one state, which show experiences, not how often.",
    },
    "cl_opi_naloxone_risk_compensation": {
        "q": "Does carrying naloxone make people take more risks with opioids?",
        "topic": "Myths and facts", "myth_section": "m-opioids",
        "pages": ["heroin", "fentanyl-and-analogues", "general", "prescription-opioids"],
        "short": "No sign of it. In New York, 422 people using unprescribed opioids reported fewer risks and overdoses in months when naloxone and someone to give it were mostly there.",
        "but": "These are people's own reports in one city, a link, not proof; months with just a little protection went with more risk than months with none.",
        "how": [
            "Asked monthly for two years, people reported fewer risky behaviours and overdoses when naloxone and a trusted person were there for at least three quarters of their use; the link differed for Latinx people.",
            "Counting any protection at all against none showed more risk-taking and overdoses; the authors say that split misleads, because it calls nearly unprotected months protected.",
            "A review of seven studies of people given naloxone: none that measured it found more heroin use, other drug use or overdoses afterwards.",
            "In a Massachusetts programme, more people used benzodiazepines or barbiturates on more days than on fewer after training, a real risk when mixed with opioids.",
        ],
        "how_src": [[E], [E], ["tse_2022"], ["doesimkins_2014"]],
        "rate": "Very low: small or self-reported studies, mostly without comparison groups; the New York study followed people over time but is one city and a link, not proof. They point the same way.",
    },
}, "tf": {
    "general": [
        {"claim": "cl_gen_good_samaritan_arrest", "statement": "Every US Good Samaritan overdose law protects the person who calls for help from arrest.", "answer": False,
         "why": "By July 2018, 22 of the 46 laws protected callers from arrest. The other 24 protected only from charges, prosecution or less."},
        {"claim": "cl_gen_good_samaritan_arrest", "statement": "In Wisconsin interviews, people who use drugs described arrests after overdoses despite the state's Good Samaritan law.", "answer": True,
         "why": "Many of 66 people said exceptions, such as probation or warrants, meant arrests anyway. Interviews show experiences, not how often it happens."},
        {"claim": "cl_opi_naloxone_risk_compensation", "statement": "In a New York study, people using opioids reported fewer risky behaviours in months mostly protected by naloxone.", "answer": True,
         "why": "This held when naloxone and a trusted person were there for at least three quarters of their use. It is a link from what people said, not proof."},
        {"claim": "cl_opi_naloxone_risk_compensation", "statement": "In a review of studies, people given naloxone reported overdosing more often afterwards.", "answer": False,
         "why": "None of the four studies in the review that counted overdoses found more. Most were small, so a modest change could be missed."},
    ],
    "heroin": [
        {"claim": "cl_gen_good_samaritan_arrest", "statement": "In US counties, laws shielding overdose callers from arrest were linked with fewer heroin and synthetic opioid deaths two years later.", "answer": True,
         "why": "Death rates were 11% lower two years after such laws, passed with naloxone laws. It is a link from death records, not proof the laws caused it."},
        {"claim": "cl_gen_good_samaritan_arrest", "statement": "In US counties, laws protecting overdose callers only from charges were linked with clearly fewer heroin and synthetic opioid deaths.", "answer": False,
         "why": "Laws protecting only from charge or prosecution showed no clear link with these deaths. Only laws shielding callers from arrest did, two years on."},
        {"claim": "cl_opi_naloxone_risk_compensation", "statement": "In a New York study of people using unprescribed opioids such as heroin, months mostly covered by naloxone came with more risk-taking.", "answer": False,
         "why": "Months protected for at least three quarters of use came with fewer reported risks and overdoses. It is a link from people's own reports, in one city."},
        {"claim": "cl_opi_naloxone_risk_compensation", "statement": "Studies found that people given naloxone used more heroin afterwards.", "answer": False,
         "why": "None of the five studies that measured heroin use found more. The studies were small and mostly had no comparison group."},
    ],
    "fentanyl-and-analogues": [
        {"claim": "cl_gen_good_samaritan_arrest", "statement": "In US counties during the fentanyl era, Good Samaritan laws shielding callers from arrest were linked with fewer overdose deaths straight away.", "answer": False,
         "why": "No fall showed in the year the laws came in, and opioid death rates were slightly higher. Rates were lower one and two years later."},
        {"claim": "cl_gen_good_samaritan_arrest", "statement": "In Wisconsin interviews, some people feared a homicide charge if they had supplied the fentanyl in an overdose.", "answer": True,
         "why": "Some of 66 people who use drugs said so, and many described police searching and questioning at overdoses. Interviews show fears, not how often charges happen."},
        {"claim": "cl_opi_naloxone_risk_compensation", "statement": "People using opioids such as fentanyl in a New York study reported more overdoses in months mostly protected by naloxone.", "answer": False,
         "why": "Reported overdoses were lower in months protected at least a third of the time; only the least protected months were linked with more. These are people's own reports."},
        {"claim": "cl_opi_naloxone_risk_compensation", "statement": "In a New York study of people using opioids such as fentanyl, comparing any naloxone protection against none suggested more risk-taking.", "answer": True,
         "why": "That split counts a month protected just once as protected. Months protected most of the time came with fewer risks, so the authors say the split misleads."},
    ],
    "prescription-opioids": [
        {"claim": "cl_opi_naloxone_risk_compensation", "statement": "In a New York study of people using unprescribed opioids, including pills like OxyContin, mostly protected months came with more risk-taking.", "answer": False,
         "why": "Months when naloxone and a trusted person were there for at least three quarters of use came with fewer reported risks and overdoses. It is a link, not proof."},
        {"claim": "cl_opi_naloxone_risk_compensation", "statement": "In US states, laws making naloxone easier to get were followed by a significant rise in non-medical use of opioid pain pills.", "answer": False,
         "why": "A study of US states found no significant rise in past-month use of heroin or pain relievers not used as prescribed. It counted whether people used, not how much."},
    ],
}}

out = {
    ROOT / "data/claims/_incoming/v65_w1703.json": [claim1],
    ROOT / "data/claims/_incoming/patch_v65_w1703.json": patch,
    ROOT / "data/verification/v65/h37/w1703_simple.json": simple,
}
for (sub, ref), c in cards.items():
    out[ROOT / f"data/study-cards/_incoming/{sub}/sc_{ref}.json"] = c
for p, d in out.items():
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wrote", p.relative_to(ROOT))
