#!/usr/bin/env python3
"""Writer 1651, batch h36: builds the new answer (v65_w1651.json), the patch (patch_v65_w1651.json),
the lines (w1651_simple.json) and the slim cards for deen_2021, rock_2026 and bala_2014."""
import json, pathlib, glob

ROOT = pathlib.Path(__file__).resolve().parents[4]
DATE = "2026-12-18"
WHO = "AI reader 1651 (v65 writer)"
LOC = "AI reader 1651 (v65 writer), from the PMC HTML full text"
SR = {
    "deen_2021": "PMC HTML full text, PMC8600590 (all sections, Tables 1 and 2; figures not read for values)",
    "rock_2026": "PMC HTML full text, PMC12894293 (all sections, Tables 1 to 3; figures not read for values)",
    "bala_2014": "PMC HTML full text, PMC4020790 (all sections and figure legends; figures not read for values)",
}


def A(ref, locator, locate, extracted, role="supports", quote=None):
    a = {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": locator, "locate": locate,
         "extracted": extracted, "role": role, "anchor_status": "ai-located", "located_by": LOC,
         "located_on": DATE, "source_read": SR[ref]}
    if quote:
        a["quote"] = quote
    return a


# ---------------------------------------------------------------- new answer: the UK ban on legal highs
NPS_ID = "cl_gen_psa_legal_highs_deaths"
statement = (
    "In death records reported by coroners in England, Wales and Northern Ireland, deaths in which 'legal highs' (novel psychoactive "
    "substances, NPS) were found did not fall after the UK's Psychoactive Substances Act, which from 26 May 2016 banned the making and "
    "supply of all such substances not already controlled: they more than doubled (Deen et al., 2021; Journal of Psychopharmacology; "
    "no funding; three of the five authors sit on the novel psychoactive substances group of the Home Office's Advisory Council on the "
    "Misuse of Drugs). Of 11,253 deaths reported to the National Programme on Substance Abuse Deaths (voluntary reports from coroners in "
    "75 of 93 areas) that occurred from 26 May 2013 to 25 May 2019, NPS were detected after death in 293: 91 in the three years before "
    "the Act and 202 in the three years after, while other drug-related deaths reported rose 8.0% (5,269 to 5,691). The paper calls the "
    "NPS rise a 222.0% increase; by editors' calculation 202 is 222% of 91, a rise of about 122%. The authors say the rise remained when "
    "set against all deaths reported (figures not shown). Drug use was given as a cause in 283 of the 293 deaths, and the NPS itself in "
    "239 of those 283. Deaths with synthetic cannabinoids found went from 38 to 157 and with anxiolytics or sedatives (the rise mostly "
    "etizolam) from 39 to 76, while those with novel stimulants fell from 36 to 8. Most NPS detected after the Act were of substances "
    "later also banned one by one under the older Misuse of Drugs Act (261 of the 338 detections of such substances came after the Act). "
    "After the Act, the people who died were more often homeless (24 of 202, 11.9%, against 2 of 91, 2.2%), in a hostel (5.9% against "
    "3.3%) or in prison (7, against none), and fewer lived in private homes (74.8% against 94.5%); they were older on average (mean 38.3 "
    "against 34.4 years) and more often from the three most deprived tenths of areas (65.9% against 50.0%), both reported as significant "
    "at p < 0.1, a looser bar than the usual 0.05; and fewer had no history of drug misuse on record (14 of 202, 6.9%, against 19 of 91, "
    "20.9%). Over the same years, deaths with cocaine found rose from 1,346 to 2,393, with MDMA from 160 to 210 and with alprazolam from "
    "27 to 318; the authors note that cocaine became cheaper and purer and MDMA more available, and say the Act may have contributed to "
    "people turning or returning to established stimulants. They read the shift in who died as the Act and the older law having reduced "
    "deaths among younger people in better-off areas while deaths persisted in deprived groups; the paper gives shares, not numbers of "
    "deaths by area, so it does not show whether deaths among better-off people fell in number. A second study by the same team, of 15 "
    "years of the same register (Rock et al., 2026; Frontiers in Pharmacology; renamed the National Programme on Substance Use Mortality; "
    "reports from over 85% of coroners; deaths from 2007 to 2022; descriptive, with no statistical tests), found that substances under "
    "international control before 2007 ('classical' drugs such as heroin, cocaine and cannabis) were found in the vast majority of deaths "
    "throughout. Synthetic cannabinoids, first detected in 2012, were detected 488 times, peaking at 87 detections in 2018 and 112 in "
    "2021, and fell to 14 (in 12 deaths) in 2022, after China, long recognised as a primary source of NPS by the authors' account, brought "
    "in a generic ban on whole families of them in May 2021; every synthetic cannabinoid covered by China's 2018 and 2021 laws was already "
    "banned in the UK under the Act. New stimulants, notably cathinones, peaked at 114 detections in 2015 and averaged about 40 a year "
    "from 2016 to 2022; detections of the 30 controlled by China in October 2015 dropped considerably after that, a drop the authors say "
    "also somewhat coincided with the UK Act of May 2016. Cocaine went from 59.3% of stimulant detections in 2014 to 86.4% in 2022; the "
    "authors think people who had used the banned new stimulants appear to have returned to older ones, mainly cocaine, and that bans "
    "may steer people towards more harmful drugs. They conclude that laws in producer countries are the most effective way to cut NPS in "
    "the UK, and that UK drug policy needs harm reduction alongside its laws. Limits: both studies count deaths in which a substance was "
    "found, not always its cause; reporting is voluntary and not every death is reported; NPS are not in standard toxicology screens, "
    "laboratories test for different substances, and testing improved over time, so part of the rise may come from better detection, "
    "while deaths are probably also undercounted; other drug policy changes and market forces (price, purity, policing) changed in the "
    "same years; the second study's timing cannot show cause, as its authors say; and both come from one team and one register, so the "
    "second is not an independent check. Certainty: very low. Status: replicated by the same team."
)

plain = (
    "Did banning 'legal highs' cut deaths? Not in UK death records. In the three years after the UK's 2016 ban on all such drugs, deaths "
    "where they were found more than doubled, from 91 to 202, while other drug deaths rose 8 in 100. Synthetic cannabinoids and "
    "sedatives such as etizolam made up most of the rise, and the people who died were more often homeless or in prison. Deaths with "
    "cocaine found rose too, which the authors think may partly be people going back to older drugs; cocaine also got cheaper and purer "
    "in those years. A 15-year look by the same team found that synthetic cannabinoid deaths peaked in 2018 and 2021, years after the UK "
    "ban, and almost vanished in 2022, after China, a main source of these drugs, banned whole families of them. These records count "
    "deaths where a drug was found, not always the cause; testing for these drugs varies and has improved, so part of the rise may be "
    "better detection; and timing alone cannot show what caused what. The first study's authors think the ban may have cut deaths among "
    "younger, better-off people, but they report shares, not numbers, by area."
)

nps_evidence = [
    A("deen_2021", "Method > National programme on substance abuse deaths, 1st paragraph",
      "from 75 of the 93 coronial jurisdictions (80.6%) in England, Wales and Northern Ireland",
      "The National Programme on Substance Abuse Deaths receives regular voluntary coroners' reports on drug-related deaths from 75 of the "
      "93 coronial jurisdictions (80.6%) in England, Wales and Northern Ireland; a death is drug-related where coroners consider drugs "
      "contributory; toxicology tests are requested at the coroner's discretion; on average 7.2 months pass between death and the end of "
      "the inquest, when cases are reported.", role="qualifies"),
    A("deen_2021", "Method > Case Identification, 1st paragraph; Method > Case analysis, 1st paragraph",
      "Toxicological evidence and drug-related coronial conclusions were used as the criteria for defining",
      "NPS were defined as psychoactive compounds not under the Misuse of Drugs Act or a temporary class drug order before 26 May 2016; "
      "cases were those with NPS or their metabolites confirmed in post-mortem tissue, defined by toxicology and drug-related coronial "
      "conclusions rather than by cause of death. All cases reported by 1 September 2020 with death from 26 May 2013 to 25 May 2019 were "
      "extracted and split into the three years before (26 May 2013 to 25 May 2016) and after (26 May 2016 to 25 May 2019) the Act.",
      role="qualifies"),
    A("deen_2021", "Results, 1st paragraph",
      "91 occurred in the 3 years prior to implementation of the PSA",
      "11,253 deaths reported; NPS detected in 293 (2.6%): 91 in the 3 years before the Act and 202 after, which the paper calls a 222.0% "
      "increase (editors' calculation: 202 is 222% of 91, an increase of about 122%; the paper's 69.9% for 202 of 293 is 68.9% by editors' "
      "calculation). Non-NPS drug-related deaths reported rose only 8.0% (5,269 before, 5,691 after). Normalised against total reporting, "
      "the increase remained (data not shown). Drug use cited as a cause of death in 96.6% (283/293), the NPS specifically in 84.5% "
      "(239/283)."),
    A("deen_2021", "Results > Types of NPS, 1st paragraph; Table 1, drug-class rows",
      "deaths positive for SCRAs and anxiolytics/sedatives having risen, and those involving stimulants having fallen",
      "Number of deaths by NPS class, before and after the Act (Table 1): synthetic cannabinoids 38 and 157; anxiolytics/sedatives 39 and "
      "76; stimulants 36 and 8; opioids 5 and 2; hallucinogens 1 and 1. The rise in anxiolytics/sedatives is mostly etizolam (17 and 60 "
      "deaths); the fall in stimulants mostly methoxphenidine (23 and 1); the rise in synthetic cannabinoids mostly 5F-MDMB-PINACA (4 and "
      "89) and AB-FUBINACA (2 and 39)."),
    A("deen_2021", "Results > Control status, 2nd paragraph",
      "Of the 338 detections in this category, 22.8% (n = 77/338) occurred before",
      "NPS initially under the Act but since specifically controlled under the Misuse of Drugs Act made up 86.0% (338/363) of NPS "
      "detections; of these, 22.8% (77) occurred before the Act and 77.2% (261) after.", role="qualifies"),
    A("deen_2021", "Results > Demographics, 1st paragraph; Table 2",
      "significantly more likely to be from the most deprived areas of the UK",
      "Among NPS deaths after the Act against before: mean age 38.3 ± 9.4 against 34.4 ± 10.8 years (reported significant at p < 0.1); "
      "from the most deprived areas (deciles 1-3) 65.9% against 50.0% (p < 0.1); private residential 74.8% (n = 151) against 94.5% (n = 86) "
      "(p < 0.01); hostel 5.9% (12) against 3.3% (3); homeless 11.9% (24) against 2.2% (2); prison 3.5% (7) against none; homeless, hostel "
      "and prison rose (p < 0.01). No prior history of drug abuse 6.9% (14/202) against 20.9% (19/91). NPS deaths were more often men than "
      "non-NPS deaths (87.7% against 72.0%)."),
    A("deen_2021", "Results > Deaths from established MDA-controlled drugs, 1st paragraph; Discussion > Displacing and replacing NPS, 1st paragraph",
      "cocaine 1346 deaths pre-PSA, 2393 deaths post-PSA",
      "Deaths reported with MDMA (160 before, 210 after), cocaine (1,346 and 2,393) and alprazolam (27 and 318) rose in the 3 years after "
      "the Act; cocaine detections rose 77.8%. The authors write that the fall in NPS stimulant deaths and rise in MDMA and cocaine deaths "
      "is multi-factorial, with MDMA more readily available and cocaine cheaper and purer over the 6 years, and that the evidence points to "
      "the potential for the Act to have contributed to people turning or returning to established stimulants."),
    A("deen_2021", "Conclusions, 1st paragraph; Discussion > A devolving demographic, 1st paragraph; Discussion, 2nd paragraph",
      "the PSA and MDA have worked together to reduce deaths amongst younger individuals",
      "The authors conclude that deaths with NPS detected continue to rise despite the Act, that the Act and the Misuse of Drugs Act have "
      "worked together to reduce deaths among younger individuals in more affluent areas, and that more than prohibition is needed for "
      "deprived groups; they suggest the closure of head shops drove sales to street dealers in the most deprived areas, and that neither "
      "law appears to deter the NPS use that precedes death.", role="qualifies"),
    A("deen_2021", "Discussion > Limitations, 1st and 2nd paragraphs",
      "potentially an artefact of concomitant improvements in NPS detection methods",
      "Limits named: part of the rise may be an artefact of improved NPS detection and more frequent requests for NPS tests; standard "
      "screens do not include NPS and laboratories test against their own libraries, so NPS deaths are likely under-reported; reporting "
      "is voluntary and not every death is investigated; other drug policy changes, riskier drug-taking and societal changes may also "
      "have played a part.", role="qualifies"),
    A("deen_2021", "Declaration of conflicting interests (notes); Funding (notes)",
      "CSC sits on the Novel Psychoactive Substances group of the Home Office",
      "Declared interests: CSC sits on the Novel Psychoactive Substances group of the Home Office's Advisory Council on the Misuse of Drugs "
      "as the programme's representative; RDT is a co-opted member and HJM a member of that group. No financial support for the research.",
      role="qualifies"),
    A("rock_2026", "Methods > National programme on substance use mortality (NPSUM), 1st paragraph; Methods > Case identification, 1st paragraph",
      "receives voluntary reports from over 85% of English, Welsh, Northern Irish",
      "The National Programme on Substance Use Mortality receives voluntary reports from over 85% of coroners in England, Wales, Northern "
      "Ireland and the Islands; toxicology is requested at the coroner's and pathologist's discretion. Deaths with opioids, stimulants or "
      "cannabinoids detected after death, occurring from 2007 to 2022 and reported by 1 November 2024, were studied.", role="qualifies"),
    A("rock_2026", "Methods > Data analysis, 2nd paragraph",
      "formal statistical testing was deemed to not be appropriate",
      "Because the data are a time series and the UK, Chinese and UN laws came close together, no formal statistical testing was done; "
      "the analyses are descriptive, on the timing of NPS detections in deaths relative to the laws.", role="qualifies"),
    A("rock_2026", "Discussion > ‘Classical’ substances remain the dominant drivers of drug-related mortality, 1st paragraph; Results, 1st paragraph",
      "classical substances were detected in the vast majority of deaths, eclipsing those",
      "Across opioids, stimulants and cannabinoids, classical substances (under international control before 2007) were detected in the "
      "vast majority of deaths, eclipsing NPS; the authors read this as NPS controls not having reduced overall demand but reshaped the "
      "market, with renewed use of classical substances."),
    A("rock_2026", "Results > Cannabinoids, 2nd paragraph; Table 3",
      "first peaking in 2018 with 87 detections and then again in 2021 with 112 detections",
      "No synthetic cannabinoid (SCRA) detections before 2012; 488 detections of 30 different SCRAs over the study period, peaking in 2018 "
      "(87 detections) and again in 2021 (112), before falling drastically in 2022 to 14 detections (from 12 deaths)."),
    A("rock_2026", "Discussion > UK vs. Chinese legislative impacts, 1st and 2nd paragraphs; Results > Cannabinoids, 4th paragraph",
      "the 2021 generic ban on SCRAs virtually eliminated the presence of these compounds",
      "UK controls, mostly enacted earlier, appear to have had limited impact on NPS in deaths; reductions correlated more with Chinese "
      "controls. China's 2021 generic ban on SCRAs virtually eliminated them from UK deaths within the year, from over 100 detections to "
      "14 by 2022, while earlier UK controls (Misuse of Drugs Act and the Act) had limited impact on successive generations of SCRAs. All "
      "SCRAs controlled by China's 2018 and 2021 laws had already been controlled in the UK under the Act."),
    A("rock_2026", "Abstract (Findings); Results > Stimulants, 3rd and 4th paragraphs",
      "this drop does also somewhat coincide with the introduction of the PSA",
      "NPS stimulants, notably cathinones, peaked in 2015: 927 NPS stimulant detections in all (6.0% of stimulant detections), a peak of "
      "114 in 2015 and about 40 a year from 2016 to 2022. Of 116 NPS China controlled in 2015, 30 were stimulants found in deaths (22 "
      "already controlled in the UK); detections of these dropped considerably only after China's law of October 2015, a drop that also "
      "somewhat coincides with the UK Act of May 2016."),
    A("rock_2026", "Results > Stimulants, 2nd paragraph; Discussion > Unanticipated consequences of NPS controls on market shifts, 1st paragraph",
      "in 2014, cocaine represented 59.3% of stimulant detections, which has risen to 86.4%",
      "Deaths with stimulants detected rose from an average of 436 a year (2007-2012) to 1,581 in 2022, mainly cocaine: 59.3% of stimulant "
      "detections in 2014 and 86.4% in 2022. The authors suggest some NPS stimulants may be linked with less lethal toxicity than cocaine "
      "(pre-clinical studies), that stimulant users appear to have returned to classical substances after the ban, followed by a sharp rise "
      "in cocaine deaths, and that prohibition may drive people towards more harmful substances, so harm reduction is needed alongside laws."),
    A("rock_2026", "Discussion > Strengths and limitations, 1st paragraph",
      "causality cannot be inferred with certainty",
      "Limits named: voluntary reporting, so not all deaths are captured; NPS screens are not requested in every case, differ between "
      "laboratories and were rarer in earlier years; causality cannot be inferred with certainty, as other market forces (law enforcement, "
      "user preferences, prices) also contributed; Indian legislation was not included; only deaths were studied.", role="qualifies"),
    A("rock_2026", "Conclusion, 1st paragraph; Introduction, 1st paragraph",
      "reduce NPS availability in the UK is via legislation in producer countries",
      "The authors conclude that legislation in producer countries is the most effective way to reduce NPS availability in the UK, that UK "
      "interventions had limited impact, and that UK policy needs harm reduction alongside controls; China has long been recognised as a "
      "primary source of NPS, with very little evidence of NPS manufacture in the UK (authors' account).", role="qualifies"),
]

nps_claim = {
    "id": NPS_ID,
    "substance": "general",
    "section": 10,
    "statement": statement,
    "plain": plain,
    "population": "Deaths reported by coroners in England, Wales and Northern Ireland to the National Programme on Substance Abuse Deaths "
                  "(later Substance Use Mortality): 11,253 deaths from 26 May 2013 to 25 May 2019, 293 with NPS detected (Deen et al., "
                  "2021); and deaths from 2007 to 2022 with opioids, stimulants or cannabinoids detected (Rock et al., 2026)",
    "exposure": "The UK Psychoactive Substances Act 2016 (blanket ban on making and supplying new psychoactive substances, from 26 May "
                "2016), with earlier UK, Chinese and UN controls",
    "comparator": "The three years before the Act (Deen et al., 2021); the timing of UK, Chinese and UN controls against detections over "
                  "15 years (Rock et al., 2026)",
    "outcome": "Deaths in which novel psychoactive substances (and other drugs) were detected after death; who died",
    "relation": "describes",
    "magnitude": "Deen 2021: NPS deaths 91 (3 years before) and 202 (3 years after); paper's '222.0% increase' (editors' calculation: a "
                 "rise of about 122%); other drug-related deaths 5,269 and 5,691 (+8.0%). By class: synthetic cannabinoids 38 and 157; "
                 "anxiolytics/sedatives 39 and 76; stimulants 36 and 8. Homeless 2.2% and 11.9%; prison 0 and 3.5%; private homes 94.5% "
                 "and 74.8%; mean age 34.4 and 38.3 (p < 0.1); most deprived areas 50.0% and 65.9% (p < 0.1); no history of drug misuse "
                 "20.9% and 6.9%. Cocaine deaths 1,346 and 2,393; MDMA 160 and 210; alprazolam 27 and 318. Rock 2026: synthetic "
                 "cannabinoid detections 87 (2018), 112 (2021), 14 in 12 deaths (2022); NPS stimulant detections peak 114 (2015), about "
                 "40 a year 2016-2022; cocaine 59.3% (2014) and 86.4% (2022) of stimulant detections; no statistical tests.",
    "evidence": nps_evidence,
    "grade": {
        "starting_level": "low",
        "domains": {
            "risk_of_bias": {"levels": 1, "note": "Voluntary coroners' reports; NPS testing not standard, varying between laboratories and "
                                                 "improving over time, so counts may rise with detection; no adjustment for other changes; "
                                                 "the second study used no statistical tests; two shifts in who died pass only a p < 0.1 bar."},
            "inconsistency": {"levels": 0, "note": "Both studies agree that UK controls were not followed by fewer NPS deaths, apart from a "
                                                  "fall in new stimulants that also follows China's 2015 controls."},
            "indirectness": {"levels": 0, "note": "Worded as deaths in which a substance was found, as measured; most of these deaths cited the "
                                                 "NPS as a cause."},
            "imprecision": {"levels": 0, "note": "Counts of 91 and 202 deaths; synthetic cannabinoid counts are small in some years."},
            "publication_bias": {"levels": 0, "note": "Not assessable for two register studies."},
            "large_effect": {"levels": 0, "note": "Descriptive trend; not upgraded."},
            "dose_response": {"levels": 0},
            "plausible_confounding": {"levels": 0},
        },
        "certainty": "very-low",
        "reasoning": "Register data start low; rated down once for risk of bias (voluntary reporting, changing toxicology, no statistical "
                     "tests in the 15-year study): very low. Rated as worded: what the death records show before and after the ban, not "
                     "what the ban caused. Status replicated by the same team: both studies share authors and the same register, and the "
                     "second covers the first's years, so it is not an independent check.",
    },
    "status": "replicated-same-team",
    "verification": {"status": "draft", "drafted_by": WHO, "drafted_on": DATE},
    "version": "0.1.0",
    "changelog": [{"version": "0.1.0", "date": DATE,
                   "change": "Drafted by AI reader 1651 (v65 writer), batch h36 (myth: did the UK's ban on legal highs cut deaths), "
                             "from the PMC full texts of Deen et al. (2021) and Rock et al. (2026); anchors ai-located."}],
}

# ---------------------------------------------------------------- patch: bala_2014 to cl_alc_heart_heavy_days
HEAVY = "cl_alc_heart_heavy_days"
cur = None
for f in glob.glob(str(ROOT / "data" / "claims" / "*.json")):
    for c in json.load(open(f, encoding="utf-8")):
        if c["id"] == HEAVY:
            cur = c
assert cur is not None

bala_text = (
    "A laboratory study read here looked at what one heavy drinking session does in the body (Bala et al., 2014; PLoS ONE; University of "
    "Massachusetts Medical School; funded by the US National Institutes of Health; one group, not randomised). Healthy adults with no "
    "history of alcohol use disorder (11 men and 14 women aged 21 to 56, who drank below weekly limits the study set and no alcohol in "
    "the 48 hours before) drank one set amount of vodka in juice, by body weight, in a clinical research centre; age- and sex-matched "
    "people who did not drink alcohol and drank the same volume of juice were the comparison (their number is not given). Serum endotoxin, "
    "a toxin from the walls of some gut bacteria, rose by 30 minutes, stayed raised for 3 hours and was below its starting level by 24 "
    "hours (16 people); women had higher blood alcohol, still higher than men's at 24 hours, and higher endotoxin, significantly so at 4 "
    "hours. Bacterial DNA (16S rDNA), a marker of bacteria crossing from the gut, was significantly raised at 1, 4 and 24 hours (22 "
    "people), and two proteins the body makes in response to endotoxin, which bind it (LBP and soluble CD14), rose quickly and stayed up "
    "(21 people); none of these changed in the comparison group (data not shown for the proteins and the DNA). In a separate test-tube "
    "experiment, blood from 4 healthy volunteers exposed to endotoxin at a level the authors call comparable made more of the inflammation "
    "signals TNF-alpha, IL-6 and MCP-1; these were not measured in the drinkers. The authors suggest that repeated binges might keep "
    "bacterial products raised and so start inflammation and alcohol-related liver disease, and speculate from mouse studies that the "
    "endotoxin rise could feed the desire to drink, neither tested here; they read the results as suggesting that binge drinking has "
    "significant adverse health effects even in healthy people. Its limits: a small study in one laboratory, short-term markers in the "
    "blood rather than any illness, each measured in a subset of 8 to 22 people, a comparison group of unstated size, and no heart "
    "outcome. "
)
old_tail = "Certainty: very low. Status: replicated by the same team."
assert cur["statement"].count(old_tail) == 1

bala_plain = (
    "Is a weekend binge harmless if you stay dry all week? Even one heavy session does something to the body, a small lab study suggests: "
    "in healthy US adults, bacterial toxins rose in the blood within 30 minutes, likely leaking from the gut, and bacterial DNA was still "
    "raised the next day; women had higher levels than men. These were short-term signs in a small group, not illness, and the toxin was "
    "back below its starting level by the next day. For the heart: "
)
new_plain = bala_plain + cur["plain"]

bala_ev = [
    A("bala_2014", "Materials and Methods > Human studies, 1st paragraph",
      "Healthy individuals (11 males and 14 females, age range 21–56) with no history",
      "Healthy individuals (11 males and 14 females, aged 21-56) with no history of alcohol use disorder, below weekly drinking limits set "
      "by the study and abstinent for at least 48 hours, drank one dose of vodka in juice given by body weight in the Clinical Research "
      "Center; blood drawn at baseline, every 30 minutes for 4 hours and at 24 hours. Controls: alcohol-abstinent, age- and gender-matched "
      "individuals given an equal volume of orange juice (number not stated). University of Massachusetts Medical School review board."),
    A("bala_2014", "Results > Increased blood alcohol content and serum endotoxin after an acute binge drink in healthy humans, 1st paragraph; Figure 1 legend",
      "serum endotoxin levels rapidly increased by 30 minutes, remained elevated for 3 hours",
      "Blood alcohol peaked at 60 minutes; women's fell more slowly and was still higher than men's at 24 hours. Serum endotoxin rapidly "
      "increased by 30 minutes, remained elevated for 3 hours and returned to lower than baseline by 24 hours; it was higher in women, "
      "significantly at 4 hours. Blood alcohol and endotoxin stayed constant in controls given no alcohol. Legend: alcohol n = 8, "
      "endotoxin n = 16; p < 0.05."),
    A("bala_2014", "Results > Induction of bacterial DNA after an acute binge drink in healthy humans, 1st paragraph; Figure 3 legend",
      "significant increase in serum 16S bacterial rDNA levels at 1, 4 and even 24 hours",
      "Serum bacterial 16S rDNA, common to most bacteria, rose significantly at 1, 4 and even 24 hours after binge drinking, and not in "
      "controls (data not shown); n = 22, fold change against each person's baseline."),
    A("bala_2014", "Results > Induction of acute phase proteins after an acute binge drink, 1st paragraph; Figure 2 legend; Discussion, 1st paragraph",
      "induced rapid and prolonged increases in serum lipoprotein binding protein (LBP)",
      "Acute alcohol induced rapid and prolonged increases in serum LBP and soluble CD14 (n = 21), with no change in controls (data not "
      "shown). The Discussion calls both LPS-inducible protective molecules that bind circulating endotoxin, preventing activation of TLR4."),
    A("bala_2014", "Results > “Physiological” dose of LPS induces immune response in whole blood of normal individuals, 1st paragraph; Figure 4 legend",
      "concentrations of endotoxin observed in the serum after acute binge had significant biological activity",
      "In vitro, whole blood of normal volunteers treated for 18 hours with endotoxin at a level the authors call biologically comparable "
      "to that seen after the binge made significantly more TNF-alpha, IL-6 and MCP-1 (n = 4); these were not measured in the drinkers' "
      "own blood.", role="qualifies"),
    A("bala_2014", "Discussion, 4th paragraph; Discussion, 2nd paragraph; Discussion, 1st paragraph",
      "acute binge drinking has significant adverse health effects even in healthy individuals",
      "The authors conclude that the results suggest acute binge drinking has significant adverse health effects even in healthy "
      "individuals; they suggest persistent rises after repeated binges might cause immune activation, inflammation and the start of "
      "alcoholic liver disease, and speculate, from mouse studies, that the endotoxin rise could promote the desire to drink, which "
      "merits further investigation.", role="qualifies"),
    A("bala_2014", "Funding statement",
      "This work was supported by NIH grant AA 011576",
      "Funded by the US National Institutes of Health (grant AA 011576); the funders had no role in the study.", role="qualifies"),
]

def add_tail(s, extra):
    return s.rstrip() + extra

patch = [{
    "claim": HEAVY,
    "expect": {"version": "0.3.2"},
    "replace": [["statement", old_tail, bala_text + old_tail]],
    "set": {
        "plain": new_plain,
        "population": add_tail(cur["population"], "; and, for short-term effects in the body, 25 healthy US adults without alcohol use "
                                                  "disorder in one laboratory study (Bala et al., 2014)"),
        "exposure": add_tail(cur["exposure"], "; and one heavy drinking session given in a laboratory (Bala et al., 2014)"),
        "comparator": add_tail(cur["comparator"], "; in the laboratory study, each person's own levels before drinking and matched people "
                                                  "given juice only"),
        "outcome": add_tail(cur["outcome"], "; and blood markers of gut bacterial products and the body's response to them within 24 hours "
                                            "(Bala et al., 2014)"),
        "magnitude": add_tail(cur["magnitude"], " Bala et al. 2014 (laboratory, healthy adults, one heavy drinking session; values only in "
                              "figures, not read): serum endotoxin raised from 30 minutes to 3 hours and below baseline at 24 hours (n = 16), "
                              "higher in women (significant at 4 hours); 16S rDNA raised at 1, 4 and 24 hours (n = 22); LBP and sCD14 raised "
                              "(n = 21); in vitro, endotoxin raised TNF-alpha, IL-6 and MCP-1 in blood of 4 volunteers."),
        "grade.reasoning": add_tail(cur["grade"]["reasoning"], " Bala et al. (2014) adds a small laboratory study of short-term blood "
                                    "markers after one heavy session; it measures no heart outcome and no illness, so it does not change "
                                    "the rating of the heart association."),
        "verification.status": "metadata-verified",
    },
    "evidence_add": bala_ev,
    "bump": "minor",
    "change": "v65 batch h36 (writer 1651): Bala et al. (2014), a laboratory study of one heavy drinking session in healthy adults "
              "(endotoxin and bacterial DNA in the blood, the body's response, sex differences, test-tube inflammation signals, limits), "
              "added from the PMC full text with seven anchors; statement, plain, population, exposure, comparator, outcome, magnitude "
              "and reasoning extended; certainty and status unchanged. Verification status back to metadata-verified until the new "
              "anchors are checked.",
}]

# ---------------------------------------------------------------- lines and cards
simple = {
    "claims": {
        NPS_ID: {
            "q": "Did the UK's ban on 'legal highs' cut deaths from them?",
            "topic": "Myths and facts",
            "myth_section": "m-policy",
            "pages": ["general", "synthetic-cannabinoids", "synthetic-cathinones", "cocaine"],
            "short": "No. In UK death records, deaths with 'legal highs' found more than doubled in the three years after the 2016 ban: 202, against 91 before.",
            "but": "The records count deaths where these drugs were found, not always the cause, and better testing may explain part of the rise.",
            "how": [
                "After the ban, the people who died were more often homeless or in prison; synthetic cannabinoids and sedatives such as etizolam made up most of the rise.",
                "Deaths with cocaine found rose too, from 1,346 to 2,393; the authors think the ban may have pushed some people back to older drugs, while cocaine also got cheaper and purer.",
                "A 15-year look by the same team found synthetic cannabinoid deaths peaked in 2018 and 2021, then almost vanished: 14 detections in 2022, after China, a main source, banned whole families of them.",
                "That study shows timing, not cause: deaths with new stimulants, notably cathinones, fell after China's 2015 controls, a drop that also came around the time of the UK ban.",
            ],
            "how_src": [["deen_2021"], ["deen_2021"], ["rock_2026"], ["rock_2026"]],
            "rate": "Very low: death records that coroners send by choice, with testing for these drugs that varies and has improved; both studies come from one team and show timing, not cause.",
        },
        HEAVY: {
            "q": "Is weekend heavy drinking fine if you don't drink during the week?",
            "topic": "Myths and facts",
            "myth_section": "m-everyday",
            "pages": ["alcohol"],
            "short": "Probably not. In a small lab study of healthy adults, one bout of heavy drinking raised bacterial toxins in the blood within 30 minutes, likely leaking from the gut.",
            "but": "These were short-term signs in a small group, not illness: the toxin was back down by the next day, though bacterial DNA was still raised.",
            "how": [
                "In the US lab study, healthy adults without drinking problems had more bacterial toxin in their blood from 30 minutes to 3 hours after one heavy session; women had higher levels than men.",
                "In test tubes, blood exposed to similar toxin levels made more inflammation signals; this was not measured in the drinkers themselves.",
                "For the heart, a 2010 review of 14 studies, mostly of men, found drinkers with heavy occasions had about 1.45 times the heart disease risk of drinkers with a similar average and none.",
                "A 2014 review by the same two researchers found lower heart disease risk than in lifelong non-drinkers for drinkers without heavy occasions, but not for those with them.",
            ],
            "how_src": [["bala_2014"], ["bala_2014"], ["roerecke_2010"], ["roerecke_2014", "roerecke_2010"]],
            "rate": "Very low: the heart studies observed people, asked about drinking once and come from one team; the gut study was small, in one lab, and measured short-term signs in the blood, not illness.",
        },
    },
    "tf": {
        "general": [
            {"claim": NPS_ID, "statement": "After the UK banned all 'legal highs' in 2016, deaths with them found in UK death records fell.",
             "answer": False, "why": "They more than doubled in the next three years, from 91 to 202. Better testing may explain part of the rise."},
            {"claim": NPS_ID, "statement": "After the UK's 2016 ban, people who died with 'legal highs' found were more often homeless or in prison.",
             "answer": True, "why": "That is what UK death records showed in the three years after the ban. The records show who died, not why."},
        ],
        "synthetic-cannabinoids": [
            {"claim": NPS_ID, "statement": "In UK death records, synthetic cannabinoid deaths fell soon after the UK's 2016 ban on 'legal highs'.",
             "answer": False, "why": "They peaked in 2018 and 2021, years after the ban. They almost vanished only in 2022, after China banned whole families of them."},
            {"claim": NPS_ID, "statement": "Synthetic cannabinoids almost vanished from UK drug deaths in 2022, after China, a main source, banned whole families of them.",
             "answer": True, "why": "There were 14 detections in 2022, after peaks in 2018 and 2021. The study shows timing, not cause."},
        ],
        "synthetic-cathinones": [
            {"claim": NPS_ID, "statement": "After 2015, new stimulants such as cathinones were found in fewer UK drug deaths.",
             "answer": True, "why": "The fall came after China's 2015 controls and around the time of the UK's 2016 ban. The records show timing, not cause."},
            {"claim": NPS_ID, "statement": "When fewer UK deaths involved new stimulants such as cathinones, fewer deaths involved stimulants of any kind.",
             "answer": False, "why": "Deaths with cocaine found rose after the 2016 ban. The authors think the ban may have pushed some people back to older drugs."},
        ],
        "cocaine": [
            {"claim": NPS_ID, "statement": "In UK death records, deaths with cocaine found rose after the 2016 ban on 'legal highs'.",
             "answer": True, "why": "They went from 1,346 to 2,393 between the three years before and after. Cocaine also got cheaper and purer in those years."},
            {"claim": NPS_ID, "statement": "Banning 'legal highs' in the UK in 2016 was followed by fewer deaths with cocaine found.",
             "answer": False, "why": "They rose, from 1,346 to 2,393. The authors think the ban may have pushed some people back to older drugs, but cannot show it."},
        ],
        "alcohol": [
            {"claim": HEAVY, "statement": "In a small lab study, one bout of heavy drinking raised bacterial toxins in healthy adults' blood within 30 minutes.",
             "answer": True, "why": "The toxin likely leaked from the gut and was back down by the next day. These were short-term signs, not illness."},
            {"claim": HEAVY, "statement": "Drinking heavily now and then is easier on the heart than spreading the same drinks out.",
             "answer": False, "why": "In 14 studies pooled in 2010, drinkers with heavy occasions had about 1.45 times the heart disease risk of drinkers with a similar average and none. The studies were observational."},
        ],
    },
}

# ---------------------------------------------------------------- slim cards
def rob(instr, doms, overall, reasoning):
    return {"instrument": instr, "domains": [{"domain": d, "judgment": j, "note": n} for d, j, n in doms],
            "overall": overall, "reasoning": reasoning}

ROBINS = ["Bias due to confounding", "Bias in selection of participants into the study", "Bias in classification of interventions",
          "Bias due to deviations from intended interventions", "Bias due to missing data", "Bias in measurement of outcomes",
          "Bias in selection of the reported result"]

def ver(ref):
    return {"status": "first-pass", "first_pass_by": WHO, "first_pass_on": DATE, "source_read": SR[ref] + "."}

cards = {
    ("general", "deen_2021"): {
        "id": "sc_deen_2021", "substance": "general", "reference": "deen_2021", "design": "registry",
        "design_detail": "Before-and-after analysis of a voluntary coroners' death register (NPSAD), England, Wales and Northern Ireland: deaths with NPS detected in the 3 years before and after the Psychoactive Substances Act 2016; t tests and chi-squared tests.",
        "can_establish": "How many reported deaths had NPS detected, and who died, before and after the Act.",
        "cannot_establish": "That the Act caused the changes, or how many NPS deaths there were in all.",
        "sample": {"n_total": 11253, "recruitment": "All deaths reported to NPSAD by 1 September 2020 that occurred 26 May 2013 to 25 May 2019; 293 with NPS detected (91 before, 202 after).",
                   "selection_effects": "Voluntary reporting from 75 of 93 coronial areas; NPS testing at coroners' discretion."},
        "exposure": {"measurement": "Post-mortem toxicology (NPS or metabolites detected) and drug-related coronial conclusions.",
                     "polysubstance": "Common; several NPS in some deaths (363 detections in 293 deaths); other drugs not analysed with NPS."},
        "comparison": {"controls": "The 3 years before the Act; non-NPS drug-related deaths in the same register.",
                       "unmeasured_premorbid": "Changes in testing, drug markets and other policies over time."},
        "outcomes": {"instruments": "Coroners' reports and toxicology.", "operationalization": "Deaths with NPS detected; class of NPS; age, sex, deprivation decile, living circumstances.",
                     "n_outcomes_tested": 8, "multiplicity_correction": "None."},
        "analysis": {"effect_sizes": "NPS deaths 91 and 202 (paper: 222.0% increase; editors: about 122%); non-NPS 5,269 and 5,691 (+8.0%); synthetic cannabinoids 38 and 157; stimulants 36 and 8; homeless 2.2% and 11.9%; age 34.4 and 38.3 (p < 0.1); deprived 50.0% and 65.9% (p < 0.1).",
                     "preregistration": "none", "covariates": "None."},
        "interpretation_gap": {"results_show": "Reported deaths with NPS detected rose after the Act, with a shift towards homeless, imprisoned and more deprived people.",
                               "claimed": "The Act and the older law reduced deaths among younger people in affluent areas (Conclusions); additional approaches to prohibition are needed (Abstract).",
                               "gap_assessment": "minor"},
        "replication": {"status": "not-attempted", "where_it_stands": "No independent replication; the same team's 15-year analysis of the same register (Rock et al., 2026) also finds UK controls followed by no fall in synthetic cannabinoid deaths."},
        "funding": {"funder": "No financial support.", "declared_conflicts": "Three authors sit on the Home Office Advisory Council on the Misuse of Drugs' NPS group; one (CSC) received research support from Merck & Co during her PhD and from MicroControl Instruments in 2018."},
        "what_would_settle_it": "Complete, standard NPS testing of all drug deaths over time, with comparison countries or regions that did not ban NPS.",
        "risk_of_bias": rob("ROBINS-I", list(zip(ROBINS, ["serious", "moderate", "low", "low", "moderate", "serious", "moderate"],
                             ["No adjustment for market, price or other policy changes.", "Voluntary reports from 80.6% of coronial areas.",
                              "Act date fixed.", "Not applicable to a law.", "Not every death investigated or tested for NPS.",
                              "NPS testing not standard and improving over time.", "Some data not shown (normalised analysis); p < 0.1 used."])),
                             "serious", "A register with changing detection and no comparison group; shows a trend, not an effect of the Act."),
        "key_findings": [
            {"finding": "NPS detected in 91 deaths before and 202 after the Act (paper: 222.0% increase); non-NPS deaths +8.0%.", "page": "PMC HTML", "locator": "Results, 1st paragraph"},
            {"finding": "Synthetic cannabinoid deaths 38 and 157, anxiolytic/sedative 39 and 76, stimulant 36 and 8.", "page": "PMC HTML", "locator": "Results > Types of NPS; Table 1"},
            {"finding": "After the Act more decedents homeless (2.2% to 11.9%) or in prison (0 to 3.5%); older and more deprived at p < 0.1.", "page": "PMC HTML", "locator": "Results > Demographics; Table 2"},
            {"finding": "Cocaine deaths 1,346 and 2,393; MDMA 160 and 210; alprazolam 27 and 318.", "page": "PMC HTML", "locator": "Results > Deaths from established MDA-controlled drugs"},
        ],
        "verification": ver("deen_2021"),
    },
    ("general", "rock_2026"): {
        "id": "sc_rock_2026", "substance": "general", "reference": "rock_2026", "design": "registry",
        "design_detail": "Descriptive time-series of a voluntary coroners' death register (NPSUM), England, Wales, Northern Ireland and Islands, 2007-2022: detections of classical drugs and NPS (opioids, stimulants, cannabinoids) set against the timing of UK, Chinese and UN controls; no statistical tests.",
        "can_establish": "When NPS appeared in and disappeared from reported deaths, relative to when laws came in.",
        "cannot_establish": "Which law, if any, caused the changes.",
        "sample": {"n_total": None, "recruitment": "All deaths with opioids, stimulants or cannabinoids detected, 2007-2022, reported by 1 November 2024.",
                   "selection_effects": "Voluntary reports from over 85% of coroners; NPS testing at the coroner's discretion, rarer in early years."},
        "exposure": {"measurement": "Post-mortem toxicology detections, classed by control status and year of control.",
                     "polysubstance": "Several drugs per death common; detections exceed deaths."},
        "comparison": {"controls": "Years before and after each control; classical substances.", "unmeasured_premorbid": "Enforcement, prices, preferences, Indian legislation."},
        "outcomes": {"instruments": "Coroners' reports and toxicology.", "operationalization": "Yearly detections of each substance in deaths.",
                     "n_outcomes_tested": 0, "multiplicity_correction": "Not applicable (no statistical tests)."},
        "analysis": {"effect_sizes": "Synthetic cannabinoid detections 87 (2018), 112 (2021), 14 in 12 deaths (2022); NPS stimulants peak 114 (2015), about 40 a year after; cocaine 59.3% (2014) to 86.4% (2022) of stimulant detections.",
                     "preregistration": "none", "covariates": "None."},
        "interpretation_gap": {"results_show": "Falls in NPS detections followed Chinese controls more closely than UK controls; classical drugs dominated throughout.",
                               "claimed": "Producer-country legislation is the most effective way to reduce NPS availability in the UK (Conclusion).",
                               "gap_assessment": "minor"},
        "replication": {"status": "not-attempted", "where_it_stands": "Extends the same team's before-and-after study of the same register (Deen et al., 2021); not independent."},
        "funding": {"funder": "Society for the Study of Addiction PhD studentship (first author).", "declared_conflicts": "None declared."},
        "what_would_settle_it": "Comparable death and seizure data from several consumer countries, with complete NPS testing, around the same producer-country laws.",
        "risk_of_bias": rob("ROBINS-I", list(zip(ROBINS, ["serious", "moderate", "low", "low", "moderate", "serious", "low"],
                             ["Laws close together in time; other market forces not measured.", "Voluntary reports from over 85% of coroners.",
                              "Dates of laws from official sources.", "Not applicable to laws.", "Not all deaths reported or tested.",
                              "NPS screens differ by laboratory and were rarer early on.", "All detections tabled."])),
                             "serious", "Descriptive timing in a register with changing detection; the authors say causality cannot be inferred."),
        "key_findings": [
            {"finding": "Synthetic cannabinoid detections peaked in 2018 (87) and 2021 (112), then 14 (12 deaths) in 2022.", "page": "PMC HTML", "locator": "Results > Cannabinoids, 2nd paragraph; Table 3"},
            {"finding": "China's 2021 generic ban on synthetic cannabinoids virtually eliminated them from UK deaths; UK controls had limited impact.", "page": "PMC HTML", "locator": "Discussion > UK vs. Chinese legislative impacts"},
            {"finding": "NPS stimulant detections peaked at 114 in 2015; the drop after China's 2015 law also somewhat coincided with the UK Act.", "page": "PMC HTML", "locator": "Results > Stimulants, 3rd and 4th paragraphs"},
            {"finding": "Cocaine 59.3% (2014) to 86.4% (2022) of stimulant detections.", "page": "PMC HTML", "locator": "Results > Stimulants, 2nd paragraph"},
        ],
        "verification": ver("rock_2026"),
    },
    ("alcohol", "bala_2014"): {
        "id": "sc_bala_2014", "substance": "alcohol", "reference": "bala_2014", "design": "human-laboratory",
        "design_detail": "Single-session laboratory study in healthy adults (US, one clinical research centre): one dose of alcohol by body weight, blood drawn for 24 hours; matched controls given juice; plus an in-vitro whole-blood experiment.",
        "can_establish": "Short-term changes in blood markers after one heavy drinking session in healthy adults.",
        "cannot_establish": "Any illness, long-term harm, or effects of repeated binges.",
        "sample": {"n_total": 25, "recruitment": "Healthy volunteers, 11 men and 14 women aged 21-56, without alcohol use disorder, below study drinking limits.",
                   "selection_effects": "Subsets of 8 to 22 people per measure; control group size not stated."},
        "exposure": {"measurement": "Alcohol given in the laboratory; blood alcohol measured.", "polysubstance": "Not reported."},
        "comparison": {"controls": "Each person's baseline; age- and sex-matched controls given juice (number not stated).", "unmeasured_premorbid": "Diet and gut health not reported."},
        "outcomes": {"instruments": "Serum endotoxin assay; ELISA for LBP, sCD14 and cytokines; PCR for 16S rDNA.", "operationalization": "Levels over 24 hours against baseline.",
                     "n_outcomes_tested": 6, "multiplicity_correction": "None."},
        "analysis": {"effect_sizes": "Values only in figures (not read): endotoxin raised 30 minutes to 3 hours, below baseline at 24 hours (n = 16); 16S rDNA raised at 1, 4, 24 hours (n = 22); LBP and sCD14 raised (n = 21); women higher endotoxin at 4 hours.",
                     "preregistration": "none", "covariates": "None."},
        "interpretation_gap": {"results_show": "Short-term rises in bacterial products and binding proteins in the blood after one binge; cytokine rises only in a test tube.",
                               "claimed": "Acute binge drinking has significant adverse health effects even in healthy individuals (Discussion, 4th paragraph).",
                               "gap_assessment": "substantial"},
        "replication": {"status": "not-attempted", "where_it_stands": "The authors cite a rat study of acute alcohol raising endotoxin (second-hand)."},
        "funding": {"funder": "US National Institutes of Health (grant AA 011576).", "declared_conflicts": "Not stated in the PMC text."},
        "what_would_settle_it": "Larger studies with randomised controls, repeated binges and clinical outcomes.",
        "risk_of_bias": rob("ROBINS-I", list(zip(ROBINS, ["moderate", "moderate", "low", "low", "moderate", "low", "moderate"],
                             ["Before-after within people; controls not randomised.", "Volunteers; criteria stated.", "Alcohol given in the laboratory.",
                              "Given under supervision.", "Each measure in a subset of 8 to 22 of 25.", "Laboratory assays.", "Control data not shown for some measures."])),
                             "moderate", "Supervised dosing and laboratory assays; small subsets, unstated control numbers, short-term markers only."),
        "key_findings": [
            {"finding": "Serum endotoxin rose by 30 minutes, stayed raised 3 hours, below baseline by 24 hours; higher in women at 4 hours.", "page": "PMC HTML", "locator": "Results > Increased blood alcohol content and serum endotoxin, 1st paragraph"},
            {"finding": "16S bacterial rDNA raised at 1, 4 and 24 hours.", "page": "PMC HTML", "locator": "Results > Induction of bacterial DNA, 1st paragraph"},
            {"finding": "LBP and sCD14 rapidly and lastingly raised.", "page": "PMC HTML", "locator": "Results > Induction of acute phase proteins, 1st paragraph"},
            {"finding": "In vitro, comparable endotoxin raised TNF-alpha, IL-6 and MCP-1 (n = 4).", "page": "PMC HTML", "locator": "Results > Physiological dose of LPS, 1st paragraph"},
        ],
        "verification": ver("bala_2014"),
    },
}

if __name__ == "__main__":
    out = ROOT / "data" / "claims" / "_incoming"
    json.dump([nps_claim], open(out / "v65_w1651.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    json.dump(patch, open(out / "patch_v65_w1651.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    json.dump(simple, open(ROOT / "data" / "verification" / "v65" / "h36" / "w1651_simple.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    for (folder, ref), card in cards.items():
        d = ROOT / "data" / "study-cards" / "_incoming" / folder
        d.mkdir(parents=True, exist_ok=True)
        json.dump(card, open(d / f"sc_{ref}.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("written")
