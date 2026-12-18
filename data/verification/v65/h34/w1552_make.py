#!/usr/bin/env python3
"""Writer 1552, batch h34: builds v65_w1552.json, w1552_simple.json and three slim cards."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[4]
D = "2026-12-18"
W = "AI reader 1552 (v65 writer)"
LB = W + ", from the PMC full text"

def A(ref, loc, locate, ext, role="supports", src=None):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": ext, "role": role, "anchor_status": "ai-located", "located_by": LB, "located_on": D,
            "source_read": src}

def G(start, rob, inc, ind, imp, cert, reason):
    z = lambda n, t: {"levels": n, "note": t}
    return {"starting_level": start, "domains": {"risk_of_bias": z(*rob), "inconsistency": z(*inc), "indirectness": z(*ind),
            "imprecision": z(*imp), "publication_bias": z(0, "Not assessable from one study."),
            "large_effect": {"levels": 0}, "dose_response": {"levels": 0}, "plausible_confounding": {"levels": 0}},
            "certainty": cert, "reasoning": reason}

def C(cid, sub, sec, st, pop, exp, comp, out, rel, mag, ev, grade, plain, who):
    return {"id": cid, "substance": sub, "section": sec, "statement": st, "population": pop, "exposure": exp,
            "comparator": comp, "outcome": out, "relation": rel, "magnitude": mag, "evidence": ev, "grade": grade,
            "status": "single-study", "version": "0.1.0",
            "changelog": [{"version": "0.1.0", "date": D, "change": f"New answer drafted from the PMC full text of {who} by the v65 writer (batch h34)."}],
            "plain": plain, "verification": {"status": "draft", "drafted_by": W, "drafted_on": D}}

# ---------------- Myth 1: cocaine in river shrimp (miller_2019b) ----------------
MS = "PMC full text PMC6554641 (open access; all sections and Table 1; figures not in the text)"
m = "miller_2019b"
ev1 = [
 A(m, "Results and discussion > Biomonitoring of emerging contaminants across Suffolk catchments, 2nd paragraph; Materials and methods > Sample collection, 1st paragraph; Materials and methods > Sample preparation, 1st paragraph",
   "Both water and biota samples were collected across 15 sites in the county of Suffolk",
   "Water and small river animals were collected in July 2018 at 15 sites in 5 river catchments of the county of Suffolk (Gipping, Alde, Deben, Stour and Waveney), at sites chosen from earlier Environment Agency sampling sites. The freshwater shrimp Gammarus pulex was present at all sites except the River Box (Stour catchment) and one site on the Waveney, where mayfly larvae (Ephemera vulgata) and the water louse Asellus aquaticus were taken instead; at the Gipping site caddis fly larvae were also sampled. Each sample pooled 5–6 animals; there were 66 animal (biota) samples.", src=MS),
 A(m, "Results and discussion > Biomonitoring of emerging contaminants across Suffolk catchments > Illicit drugs, drugs of abuse and life-style related compounds, 1st paragraph",
   "Cocaine was detected and quantified in all biota samples across all 15 sites",
   "Cocaine was detected and quantified in every biota sample at all 15 sites, on average 5.9 ± 4.3 ng/g (highest 30.8 ng/g). Average levels did not differ significantly between catchments (Alde 6.9, Deben 6.9, Gipping 6.8, Stour 6.2, Waveney 4.2 ng/g), which the authors call widespread contamination. The most often detected compounds with the highest levels in the animals were illicit drugs or drugs of abuse, such as cocaine, ketamine, alprazolam and diazepam. Lidocaine, the second most often detected, can be used to cut cocaine or as a local anaesthetic. The authors found only one earlier occurrence study of cocaine in water animals (in mussels).", src=MS),
 A(m, "Conclusion, 1st paragraph",
   "higher frequencies of detection for cocaine (100%), lidocaine (95%), alprazolam (88%)",
   "Of 67 compounds that could be measured, 56 were found in the animals; detection frequencies in the animal samples: cocaine 100%, lidocaine 95%, alprazolam 88%, fenuron (a pesticide) 86%, ketamine 76%. In the water, 50 compounds were found, and cocaine, carbamazepine, fenuron, ketamine, lidocaine, propranolol and tramadol were detected in every water sample. The authors call cocaine the most widespread contaminant in both and say no conclusions can be drawn about its potential for adverse effects without further work.", src=MS),
 A(m, "Results and discussion > Biomonitoring of emerging contaminants across Suffolk catchments, 2nd paragraph",
   "concentrations of compounds were generally very low in both biota samples",
   "Across the 67 compounds, levels were generally very low: in the parts per billion range in the animals and the parts per trillion range in the water. The authors think these contaminants likely come from people's use and from the outflow of sewage works (for medicines, drugs of abuse and illicit drugs).", src=MS),
 A(m, "Results and discussion > Biomonitoring of emerging contaminants across Suffolk catchments > Illicit drugs, drugs of abuse and life-style related compounds, 1st paragraph",
   "The source of the widespread cocaine contamination is unclear.",
   "The authors say the source of the widespread cocaine is unclear. Small sewage works scattered through these catchments discharge into the rivers; treatment with activated sludge removes about 90% of cocaine but trickling filters only 35–37% (figures cited from another study); sewage sludge spread on farmland is judged unlikely to be the main source. Cocaine in the river water was below the level that could be measured at every site (earlier UK studies, cited, often found about 1–10 ng/L).", role="qualifies", src=MS),
 A(m, "Results and discussion > Biomonitoring of emerging contaminants across Suffolk catchments > Illicit drugs, drugs of abuse and life-style related compounds, 2nd and 3rd paragraphs",
   "Ketamine was also frequently detected in biological and surface water samples here",
   "Ketamine was frequently detected in both the animals and the water (up to 22.5 ng/g and 205 ng/L); the authors know of no earlier report of ketamine in water animals. Alprazolam, diazepam and temazepam were measured in the animals at 2.7 ± 1.3, 1.5 ± 1.4 and 2.4 ± 2.3 ng/g.", src=MS),
 A(m, "Results and discussion > Biomonitoring of emerging contaminants across Suffolk catchments > Illicit drugs, drugs of abuse and life-style related compounds, 4th paragraph",
   "seven of the top ten most frequently detected compounds in biota samples",
   "Seven of the ten compounds most often found in the animals are related to illicit drugs or drugs of abuse. The authors say their risk is not well understood for lack of research and that, as these compounds are psychoactive, any effects on the animals may come through changes in behaviour (citing other studies; not tested here).", role="qualifies", src=MS),
 A(m, "Results and discussion > Estimating the toxic or effect pressure of contaminants in the aquatic environment, 2nd paragraph; Materials and methods > Estimation of toxic and effect pressure, 2nd paragraph",
   "Despite its widespread occurrence, cocaine showed a low potential for an effect",
   "An 'effect pressure' was estimated, not measured: each drug's level in the animals was set against the water level expected to give a fish the blood level of a human treatment dose, assuming drug targets are conserved. Cocaine showed a low potential for an effect; the highest estimates were for medicines such as haloperidol and other antipsychotics, and higher ones for alprazolam, lorazepam, citalopram and buspirone. The authors note that the threshold for harm is unknown, that a treatment effect is not necessarily a harmful one, and that drug targets are not always the same across species.", role="qualifies", src=MS),
 A(m, "Results and discussion > Biomonitoring of emerging contaminants across Suffolk catchments, 1st paragraph; Results and discussion > Biomonitoring of emerging contaminants across Suffolk catchments > Pesticides, 1st paragraph",
   "following the driest period record with no rain in the previous 55 days",
   "Spot samples of water can swing widely over time and place; the samples were taken in July 2018, after a record dry period with no rain in the previous 55 days (raised by the authors about run-off of pesticides).", role="qualifies", src=MS),
]
st1 = ("In small freshwater animals from rivers in Suffolk, a county in eastern England, cocaine was found in every sample (Miller et al., 2019, Environment International; funded by the UK Biotechnology and Biological Sciences Research Council; the authors declare no financial conflict). In July 2018, at 15 sites in 5 river catchments, mostly the freshwater shrimp Gammarus pulex was collected (mayfly larvae and water lice at two sites, caddis fly larvae also at one), 66 pooled samples in all, with river water. Of 67 compounds the method could measure, 56 were found in the animals; cocaine was detected and measured in all 66 samples (100 in 100), ahead of lidocaine (95; a numbing medicine that can also be used to cut cocaine), alprazolam (88), the pesticide fenuron (86) and ketamine (76), and seven of the ten compounds found most often were related to illicit drugs or drugs of abuse. Average cocaine levels did not differ significantly between the five catchments, which the authors call widespread contamination; ketamine was also often found in the water, and diazepam and temazepam in the animals. Levels of all compounds were generally very low (parts per billion in the animals), and cocaine in the river water was detected but below the level that could be measured. How the cocaine got there is unclear, the authors say: small sewage works along the rivers are discussed as a possible route (some treatment methods remove far less cocaine than others, by figures the authors cite), and sludge spread on farmland as an unlikely main source. Harm to the animals was not measured: a model setting each level against the human treatment level, which assumes drug targets are the same across species, gave cocaine a low potential for an effect (several medicines, such as haloperidol and other antipsychotics, scored higher), and the authors say no conclusions about harm from cocaine can be drawn without further work; they suggest, citing other studies, that any effects of such psychoactive compounds may come through changes in behaviour. Limits: one county, sampled once, in July after a record 55 days without rain; the animals were pooled; spot water samples swing over time. Certainty: low. Status: single-study.")
pl1 = ("Cocaine does not stay where people take it. Researchers collected tiny freshwater shrimp and other small river creatures at 15 spots on five river systems in Suffolk, in eastern England, in July 2018. Cocaine was in every one of the 66 samples, the most widespread of the 56 chemicals found in them, at similar levels in all five river systems. Ketamine, alprazolam and lidocaine, a numbing medicine that is also used to cut cocaine, turned up in most samples too. The amounts were very small. The researchers say they do not know how the cocaine got there; small sewage works along the rivers are one possible route. They did not measure any harm to the shrimp. A model gave cocaine a low chance of an effect, and the authors say nothing can be concluded about harm without more work. This was one county, sampled once, after a long dry spell.")
mag1 = ("Detection in 66 pooled animal samples (Conclusion): cocaine 100%, lidocaine 95%, alprazolam 88%, fenuron 86%, ketamine 76%; 56 of 67 measurable compounds found in the animals, 50 in water. Cocaine in the animals: mean 5.9 ± 4.3 ng/g (max 30.8); catchment means 4.2 to 6.9 ng/g, not significantly different. Cocaine in water: detected, below the limit of quantification at all sites. Effect pressure (model): low for cocaine.")
cl1 = C("cl_coc_river_shrimp", "cocaine", 10, st1,
  "Freshwater invertebrates (mostly the shrimp Gammarus pulex; mayfly larvae, water lice and caddis fly larvae at a few sites) and river water at 15 sites in 5 river catchments in Suffolk, England, July 2018; 66 pooled animal samples",
  "Environmental contamination with cocaine and 106 other medicines, drugs and pesticides targeted (67 measurable)",
  "None; frequencies compared across compounds and catchments",
  "Detection and levels of each compound in the animals and in the water; a modelled likelihood of an effect",
  "describes", mag1, ev1,
  G("low", (0, "Validated method and 15 sites, but one sampling in a dry month; pooled animals."), (0, "One study; cocaine levels similar across catchments."),
    (0, "Rated as worded: one county's rivers; the answer makes no claim about harm or other places."), (0, "Not applicable to detection frequencies."),
    "low", "A descriptive measurement starts low and is not rated down: it shows cocaine in every sample of these animals in one county at one time. It says nothing measured about harm, which was only modelled."),
  pl1, "Miller, Di Lorenzo, Barron, Kasprzyk-Hordern et al. (2019)")

# ---------------- Myth 2: heroin and epigenetic ageing (jones_2023c) ----------------
JS = "PMC full text PMC10305791 (open access; all sections; Table 1 and the figures are not in the text)"
j = "jones_2023c"
ev2 = [
 A(j, "Abstract, 1st paragraph",
   "Data were obtained from 32 controls [mean age 36.3 (±7.5) years]",
   "64 people with opioid use disorder whose main drug was heroin (mean age 48.1, ±6.6 years), who had used heroin for 18.1 (±10.6) years on average, and 32 controls who did not use heroin (mean age 36.3, ±7.5), all of African ancestry; the abstract says controls were matched on sex, age, socioeconomic level and smoking. Mean age acceleration (clock age minus real age): heroin group +0.56 (±9.5) years, controls +5.19 (±9.1), significantly lower in the heroin group (p < 0.05). Editors' calculation: the heroin group was on average 11.8 years older.", src=JS),
 A(j, "Methods > Recruitment and screening, 1st and 2nd paragraphs",
   "Participants were excluded for moderate-to-severe use of other drugs",
   "Recruited mainly through newspaper and online advertisements and seen at the New York State Psychiatric Institute/Columbia University. The heroin group met DSM-5 criteria for moderate-to-severe opioid use disorder with no abstinence longer than 6 months since starting. Excluded: moderate-to-severe use of other drugs (except nicotine/tobacco), severe psychiatric symptoms, HIV-positive status, chronic pain, exposure to genotoxic agents, and current or past inflammatory, metabolic or autoimmune disease.", role="qualifies", src=JS),
 A(j, "Methods > Recruitment and screening, 3rd paragraph",
   "only participants of African ancestry were enroled",
   "Only people of African ancestry and of low socioeconomic status were enrolled, to reduce the influence of genetic background and of lifetime adversity on the clock; controls had no history of substance use disorders other than nicotine/tobacco and were matched on sex, age, race, socioeconomic level and smoking status.", src=JS),
 A(j, "Methods > Accelerated epigenetic aging assessments, 1st paragraph",
   "linear combination of the DNA methylation levels of 353 CpG dinucleotides",
   "DNA from white blood cells in venous blood; age estimated with Horvath's epigenetic clock, a prediction of age from the DNA methylation levels of 353 CpG sites.", src=JS),
 A(j, "Results > Epigenetic aging, 1st paragraph",
   "Mean age acceleration was higher for controls (+5.19 years) compared to opioid users",
   "Mean age acceleration was +5.19 years in controls and +0.56 in people using heroin (t = 2.29, p < 0.05). Among people using heroin, no measure of use was significantly linked with age acceleration (addiction severity r = 0.14, p = 0.31; DAST-10 r = 0.08, p = 0.61; daily heroin use r = 0.02, p = 0.88; years of opioid use r = −0.09, p = 0.47). Clock age correlated with real age at r = 0.39; age acceleration was lower the older people were (r = −0.59, p < 0.001); men showed more acceleration, not significantly.", src=JS),
 A(j, "Discussion, 4th paragraph; Results > Participants, 1st paragraph",
   "the control group was significantly younger than opioid users (p< 0.0001)",
   "The authors write that opioids may not be particularly genotoxic, or may not add measurable risk to epigenetic ageing beyond what smoking confers, but make this conclusion with reservation: despite matching, the control group was significantly younger (p < 0.0001), and the clock ran more slowly in older people, which may have contributed to the null findings; the study should be repeated in an age-matched sample. The Results section says no statistically significant demographic differences were seen between the groups, which conflicts with this (the table is not in the PMC text).", role="qualifies", src=JS),
 A(j, "Discussion, 2nd paragraph",
   "the strength of the correlation between chronological and DNAm Age observed currently",
   "Clock age and real age correlated at r = 0.39 here, less robust than in earlier studies (r above 0.90).", role="qualifies", src=JS),
 A(j, "Discussion, 5th paragraph",
   "the current study may have been underpowered to detect less robust effects",
   "Both groups were of low socioeconomic status and likely shared other factors that affect the clock; the samples were relatively small. About 110 people in all would be needed to detect the observed difference of 4.63 years, and 342 to detect a difference of about 2 years, so the study may have been underpowered for smaller effects of opioid use.", role="qualifies", src=JS),
 A(j, "Discussion, 6th paragraph",
   "the concept of epigenetic aging has been criticized",
   "The authors note that epigenetic ageing clocks have been criticised as machine-learning measures with little biological understanding of how they work, and that the causes and consequences of age-related DNA methylation changes remain unclear; future studies should add trauma history and other drug use.", role="qualifies", src=JS),
 A(j, "Introduction, 3rd and 5th paragraphs",
   "investigators found evidence of shortened telomere length in comparison to controls",
   "Second-hand, from studies the paper cites: among people using drugs of various types, shorter telomeres than in controls; alcohol use disorder linked with a 2-year epigenetic age acceleration; and non-medical opioid use associated with a higher risk of early death from natural causes.", role="qualifies", src=JS),
 A(j, "Acknowledgments > Role of the funding source; Back matter > Declaration of Competing Interest",
   "This study was funded by NIDA grant R21 DA043199 to JDJ",
   "Funded by the US National Institute on Drug Abuse (with a statistics pilot grant from NIMHD); the sponsors had no role in analysis or publication. Two authors declare research funding, salary support or consulting from drug companies (BioXcel Therapeutics, Merck and others).", role="qualifies", src=JS),
]
st2 = ("In 64 people of African ancestry and low socioeconomic status in New York with moderate-to-severe opioid use disorder, whose main drug was heroin and who had used it for 18 years on average, an epigenetic clock (Horvath's, from DNA methylation in white blood cells) did not show faster ageing than in 32 people of the same background who did not use heroin (Jones et al., 2023, Addiction Neuroscience; funded by the US National Institute on Drug Abuse; two authors declare funding from or consulting for drug companies). The clock put the heroin group on average 0.56 years older than their real age and the comparison group 5.19 years older, a significant difference in the opposite direction to the authors' hypothesis; among people using heroin, years and amount of use and severity scores were not significantly linked with the clock's lead. The authors conclude, with reservation, that opioids may not add measurable epigenetic ageing beyond what smoking does in this group. Limits: one small case-control study; although described as matched, the heroin group was older (48.1 against 36.3 years on average, about 12 years, editors' calculation; the Discussion calls the difference significant, while the Results report no significant demographic differences), and the clock's lead shrank with age here (r = −0.59), which the authors say may have contributed to the null finding; the clock matched real age weakly in this sample (r = 0.39, against above 0.90 in earlier studies); the study may have been too small to detect a difference of about 2 years; people with HIV, chronic pain, inflammatory or metabolic illness, or heavy use of other drugs were excluded; one clock and one ancestry; and such clocks are criticised as poorly understood. Studies the paper cites, not read here, found shorter telomeres in people using various drugs and faster epigenetic ageing with alcohol use disorder, and link non-medical opioid use with a higher risk of early death from natural causes. Certainty: very low. Status: single-study.")
pl2 = ("Does years of heroin use make your body age faster? One small New York study looked for signs in DNA. It measured a 'DNA ageing clock' in 64 Black adults of low social and economic standing who had used heroin for 18 years on average, and in 32 people of the same background who did not use heroin. The clock did not run fast in the heroin group: it read them about half a year older than their real age, against about five years older for the comparison group. Among people who used heroin, using longer or more was not clearly linked with a faster clock. But this does not settle it. The heroin group was about 12 years older, and in this study the clock ran slower in older people, which may have hidden a real difference. The clock also matched real age poorly here, the study was small, and people with HIV, long-term pain or long-term illness were left out. Earlier studies the authors cite found other signs of faster ageing in people who use drugs, and link opioid use outside medicine with earlier death from natural causes.")
mag2 = ("Age acceleration (clock age minus real age): heroin group +0.56 (±9.5) years, controls +5.19 (±9.1); t = 2.29, p < 0.05. Within the heroin group: years of opioid use r = −0.09 (p = 0.47), daily use r = 0.02, ASI r = 0.14, DAST-10 r = 0.08 (all not significant). Clock vs real age r = 0.39; acceleration vs real age r = −0.59. Mean ages 48.1 vs 36.3 years.")
cl2 = C("cl_her_epigenetic_ageing", "heroin", 9, st2,
  "64 adults of African ancestry and low socioeconomic status in New York with moderate-to-severe opioid use disorder, heroin their main drug (mean age 48.1; mean 18.1 years of use), without HIV, chronic pain, inflammatory, metabolic or autoimmune disease, or moderate-to-severe use of other drugs",
  "Long-term heroin use",
  "32 adults of African ancestry and low socioeconomic status with no substance use disorder other than nicotine (mean age 36.3), described as matched on sex, age, socioeconomic level and smoking",
  "Epigenetic age acceleration (Horvath clock age minus real age) in white blood cells",
  "does-not-detectably-change", mag2, ev2,
  G("low", (1, "Groups about 12 years apart in age despite matching, in a clock whose lead shrank with age; healthy-selected heroin group; recruited by advertisement."),
    (0, "One study; studies cited by the paper with other measures point the other way (not read)."), (0, "Rated as worded: one clock in one population."),
    (1, "64 against 32 people; the authors say too small to detect a 2-year difference."),
    "very-low", "A case-control study starts low; rated down for the age mismatch and for imprecision: very low. The answer says only that this clock showed no faster ageing here, and that the question is not settled."),
  pl2, "Jones, Arout, Luba, Murugesan, Madera, Gorsuch, Schusterman, Martinez, Comer et al. (2023)")

# ---------------- Myth 3: teen overdose deaths (tanz_2022) ----------------
TS = "PMC full text PMC9762908 (open access; MMWR report, all sections and the Table; figures not in the text)"
t = "tanz_2022"
ev3 = [
 A(t, "Main text, 2nd paragraph",
   "Funded jurisdictions entered data from death certificates, postmortem toxicology testing",
   "CDC's State Unintentional Drug Overdose Reporting System (SUDORS): funded jurisdictions entered death certificates, post-mortem toxicology and medical examiner or coroner reports for unintentional and undetermined-intent overdose deaths. Trends for ages 10–19 from July 1, 2019 to December 31, 2021 used 32 jurisdictions; drugs and demographics 47 jurisdictions; circumstances 43 jurisdictions.", src=TS),
 A(t, "Main text, 3rd paragraph",
   "Median monthly overdose deaths among adolescents increased 109%, from 32.5",
   "In the 32 jurisdictions with trend data there were 1,808 overdose deaths of people aged 10–19 from July 2019 to December 2021. Monthly deaths went from 31 in July 2019 to 51 in December 2021, peaking at 87 in May 2021; those involving illicitly made fentanyls went from 21 to 44 (peak 78). Median monthly deaths rose 109%, from 32.5 in July–December 2019 to 68 in July–December 2021, and those involving illicitly made fentanyls 182%, from 22 to 62. They fell in July–December 2021 but stayed about twice as high as in July–December 2019.", src=TS),
 A(t, "Main text, 1st paragraph",
   "Among persons aged 14–18 years, overdose deaths increased 94% from 2019 to 2020",
   "Second-hand, cited from earlier reports: among people aged 14–18, overdose deaths rose 94% from 2019 to 2020 and 20% from 2020 to 2021 (reference 1), although illicit drug use declined overall among surveyed middle and high school students during 2019–2020 (reference 2).", src=TS),
 A(t, "Discussion, 2nd paragraph",
   "suggesting that more potent drugs rather than increased use accounted for the increase",
   "The authors write that the rise came while illicit drug use among adolescents was falling in 2019–2020, suggesting that more potent drugs rather than more use accounted for it. In 2021, 73% of overdose deaths in the general population involved illicitly made fentanyls (cited), against 84% among adolescents; about 20% involved both such fentanyls and stimulants.", role="qualifies", src=TS),
 A(t, "Main text, 4th paragraph; Table, rows 'Male', 'White, non-Hispanic', 'Any opioids', 'IMFs', 'IMFs with no other opioids or stimulants', 'Prescription opioids', 'Any stimulants'; footnote **",
   "among 2,231 adolescent overdose decedents in 47 jurisdictions with available data",
   "Of 2,231 overdose deaths of 10- to 19-year-olds in 47 jurisdictions (89 aged 10–14, 2,142 aged 15–19): 69.0% male; 59.9% non-Hispanic White; 2,037 (91.3%) involved at least one opioid; 1,871 (83.9%) illicitly made fentanyls; 1,313 (58.9%) such fentanyls with no other opioid or stimulant; 217 (9.7%) prescription opioids; 548 (24.6%) stimulants. Fentanyl was classed as illicit by toxicology, scene and witness evidence, and also where evidence was insufficient (16% of fentanyl deaths).", src=TS),
 A(t, "Main text, 5th paragraph; Table, rows 'Overdosed at home', 'Potential bystander present', 'No documented overdose response by bystander', 'Naloxone administered'; footnote †††",
   "no documented bystander response was reported for 849 (67.8%), primarily because",
   "Of 1,871 deaths in 43 jurisdictions with circumstance data: 1,090 (60.4%) at the young person's home; a potential bystander was present in 1,252 (66.9%), defined as someone aged 11 or older physically nearby (same room or same building) who potentially had an opportunity to respond, not necessarily someone who saw it; among these, no bystander response was documented in 849 (67.8%), mainly because they were in another place (52.9%) or did not know the young person was using drugs (22.4%). Naloxone was documented as given in 563 (30.3%).", src=TS),
 A(t, "Main text, 5th paragraph; Table, rows 'Evidence of counterfeit pills', 'History of opioid use', 'Previous nonfatal overdose', 'Ever treated for substance use disorders', 'Current treatment for substance use disorders'",
   "Thirty-five percent of adolescent decedents had documented opioid use history",
   "Evidence of counterfeit pills in 24.5% of the deaths; 35% had a documented history of opioid use and 14.1% evidence of an earlier overdose; 10.9% had evidence of ever being treated for a substance use disorder and 3.3% of current treatment; about 41% had a documented mental health history, including mental health treatment (23.8%) and diagnosed depression (19.1%).", src=TS),
 A(t, "Discussion, 3rd paragraph",
   "This percentage is likely underestimated because pills found at scenes were rarely noted",
   "Counterfeit pills often mimic oxycodone or alprazolam but frequently contain illicitly made fentanyls or other illicit drugs; the 25% is likely an underestimate because pills were rarely noted as tested and appearance alone is a poor guide. Whether the young people meant to take real medicines or knew the pills were counterfeit is unclear.", role="qualifies", src=TS),
 A(t, "Discussion, 4th paragraph",
   "suggesting recent initiation or lack of awareness by family and friends",
   "Although nearly all deaths involved opioids, only 35% of the young people had a documented history of opioid use, which the authors say suggests recent starting or that family and friends did not know.", role="qualifies", src=TS),
 A(t, "Discussion, 6th paragraph",
   "results might not be generalizable to the entire United States",
   "Limits named by the authors: 32 to 47 jurisdictions, so the results might not apply to the whole United States; toxicology testing may differ over time and place, so new fentanyls might be missed; circumstances are likely under-recorded because of limited investigation.", role="qualifies", src=TS),
]
st3 = ("In US records of unintentional and undetermined-intent overdose deaths among people aged 10 to 19 (CDC's State Unintentional Drug Overdose Reporting System, from death certificates, toxicology and coroner or medical examiner reports; Tanz et al., 2022, MMWR; CDC authors, no conflicts declared), deaths rose while, by surveys the report cites, fewer school students were using drugs. In the 32 states and districts with trend data, median monthly deaths rose 109%, from 32.5 in July–December 2019 to 68 in July–December 2021 (1,808 deaths in all), and deaths involving illicitly made fentanyls rose 182%, from 22 to 62; they eased in late 2021 but stayed about twice the 2019 level. The report cites earlier work (second-hand) that overdose deaths among 14- to 18-year-olds rose 94% from 2019 to 2020 although illicit drug use fell overall among surveyed middle and high school students in 2019–2020, and the authors suggest that stronger drugs rather than more use explain the rise; this was not tested. Of 2,231 deaths in 47 jurisdictions, 91.3% involved an opioid and 83.9% illicitly made fentanyls, mostly without another opioid or stimulant (58.9% of all); 9.7% involved prescription opioids and 24.6% stimulants; 69.0% of those who died were male. Of 1,871 deaths with coroner or medical examiner reports in 43 jurisdictions, 24.5% had evidence of counterfeit pills (likely an underestimate, the authors say, as pills were rarely tested); only 35% had a documented history of opioid use and 14.1% of an earlier overdose; 10.9% had ever been treated for a substance use disorder; about 41% had a documented mental health history; 60.4% died at home; and in 66.9% someone was nearby (in the same room or building, with a possible chance to respond, not necessarily a witness), though in 67.8% of these no response was documented, mostly because they were elsewhere in the building or did not know drug use was happening. Limits: counts, not rates per young person; only the jurisdictions that report (32 to 47), so the figures may not apply to the whole country; toxicology varies, so new fentanyls may be missed; circumstances are likely under-recorded; the survey decline comes from other data, so the two trends are set side by side, not linked person by person. Certainty: low. Status: single-study.")
pl3 = ("You might expect that if fewer teenagers use drugs, fewer will die of overdoses. That is not what happened in the United States. In US death records from 32 states and districts, overdose deaths among 10- to 19-year-olds about doubled from late 2019 to late 2021, even though surveys the report cites found drug use falling among school students in 2019–2020. Of the deaths recorded in 47 states and districts, 84 in 100 involved illegally made fentanyl, and about 1 in 4 had signs of fake pills made to look like medicines, a share the authors think is too low. Only about a third of the young people who died had a known history of using opioids. In two of three deaths someone else was nearby, such as in another room, but usually did not respond, mostly because they were not with the young person or did not know about the drug use. The authors suggest stronger drugs, not more drug use, drove the rise, but this report did not test that. These are counts of deaths in the places that report, not the risk for each teenager, and some details are likely missing.")
mag3 = ("Median monthly deaths (32 jurisdictions): 32.5 (Jul–Dec 2019) to 68 (Jul–Dec 2021), +109%; IMF-involved 22 to 62, +182%. Cited (second-hand): ages 14–18 +94% 2019→2020, +20% 2020→2021. Of 2,231 deaths (47 jurisdictions): any opioid 91.3%, IMFs 83.9%, prescription opioids 9.7%, stimulants 24.6%. Of 1,871 (43 jurisdictions): counterfeit pill evidence 24.5%, opioid use history 35.0%, potential bystander 66.9% (no documented response in 67.8% of those), naloxone documented 30.3%.")
cl3 = C("cl_fent_teen_overdose_deaths", "fentanyl-and-analogues", 10, st3,
  "People aged 10 to 19 who died of unintentional or undetermined-intent drug overdoses in US jurisdictions reporting to CDC's SUDORS, July 2019 to December 2021 (32 jurisdictions for trends, 47 for drugs, 43 for circumstances)",
  "Drugs involved (illicitly made fentanyls, counterfeit pills) and circumstances of death",
  "Earlier six-month periods; for drug use, national school surveys cited by the report (second-hand)",
  "Number of overdose deaths per month; drugs involved; circumstances",
  "describes", mag3, ev3,
  G("low", (0, "Official records from death certificates, toxicology and coroner reports; circumstances likely under-recorded, and the authors say so."),
    (0, "One report; the earlier figure it cites for ages 14 to 18 points the same way."), (0, "Rated as worded: counts in reporting jurisdictions; the survey decline is second-hand and stated as such."),
    (0, "Large counts."), "low",
    "Surveillance records describing a trend start low and are not rated down. The answer states the rise and what the records show; the link with falling drug use rests on cited surveys and the authors' suggestion, and is worded so."),
  pl3, "Tanz, Dinwiddie, Mattson, O'Donnell & Davis (2022)")

json.dump([cl1, cl2, cl3], open(R / "data/claims/_incoming/v65_w1552.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------------- Plain lines and myth-or-fact cards ----------------
L = {"claims": {
 "cl_coc_river_shrimp": {
  "q": "Does cocaine stay in the cities where people take it?", "topic": "Myths and facts", "myth_section": "m-everyday",
  "pages": ["cocaine", "ketamine", "benzodiazepines"],
  "short": "No. In tiny river shrimp and other small river creatures from 15 sites in Suffolk, England, cocaine turned up in all 66 samples tested.",
  "but": "This was one county, sampled once after a long dry spell. The amounts were tiny, and harm to the creatures was not measured, only estimated by a model.",
  "how": [
   "Cocaine was the most widespread of the 56 chemicals found in the creatures, at similar levels in all five river systems; the authors call this widespread contamination.",
   "Lidocaine, a numbing medicine also used to cut cocaine, was in 95 in 100 samples, alprazolam in 88 and ketamine in 76; ketamine was often in the river water too.",
   "How the cocaine got there is unclear, the authors say; small sewage works along the rivers are one possible route.",
   "A model gave cocaine a low chance of affecting the creatures, and the authors say nothing about harm can be concluded without more work."],
  "how_src": [["miller_2019b"], ["miller_2019b"], ["miller_2019b"], ["miller_2019b"]],
  "rate": "One careful measuring study in one county at one time. It shows cocaine in these river creatures, not how common that is elsewhere, and any harm was only estimated."},
 "cl_her_epigenetic_ageing": {
  "q": "Does years of heroin use make your body age faster?", "topic": "Myths and facts", "myth_section": "m-opioids",
  "pages": ["heroin"],
  "short": "Not on one DNA ageing clock: in 64 Black New Yorkers who had used heroin for about 18 years, it ran no faster than in 32 people who had not.",
  "but": "The heroin group was about 12 years older, and this clock ran slower in older people, which may hide a real difference. It is not settled.",
  "how": [
   "The clock read the heroin group about half a year older than their real age, and the comparison group about five years older.",
   "Among people who used heroin, using for longer or using more was not clearly linked with a faster clock.",
   "The study was small, the clock matched real age poorly here, and people with HIV, long-term pain or long-term illness were left out.",
   "Earlier studies the authors cite found other signs of faster ageing in people who use drugs, and link opioid use outside medicine with earlier death from natural causes."],
  "how_src": [["jones_2023c"], ["jones_2023c"], ["jones_2023c"], ["jones_2023c"]],
  "rate": "One small study with one DNA clock. The groups' ages differed by about 12 years, the clock matched age poorly, and earlier studies of other signs point the other way."},
 "cl_fent_teen_overdose_deaths": {
  "q": "If fewer teenagers use drugs, will fewer teenagers die of overdoses?", "topic": "Myths and facts", "myth_section": "m-opioids",
  "pages": ["fentanyl-and-analogues", "general"],
  "short": "Not in recent US records. Overdose deaths of 10- to 19-year-olds about doubled from late 2019 to late 2021, while surveys found fewer school students using drugs.",
  "but": "These are counts of deaths in the places that report, not risk per teenager. The authors suggest stronger drugs, not more use, explain the rise; that was not tested.",
  "how": [
   "84 in 100 deaths involved illegally made fentanyl, and about 1 in 4 had signs of fake pills made to look like medicines, a share the authors think is too low.",
   "Only 35 in 100 of the young people who died had a known history of using opioids.",
   "In 2 of 3 deaths someone was nearby, such as in another room, but usually did not respond, mostly because they were apart or did not know about the drug use.",
   "About 4 in 10 had a record of mental health problems or treatment, and about 1 in 10 had ever had treatment for a drug or alcohol problem."],
  "how_src": [["tanz_2022"], ["tanz_2022"], ["tanz_2022"], ["tanz_2022"]],
  "rate": "Official US death records, clear on the rise and on fentanyl. But they count deaths, not risk per teenager, some details are likely missing, and the fall in drug use comes from separate surveys."}},
 "tf": {
 "cocaine": [
  {"claim": "cl_coc_river_shrimp", "statement": "In one English study, cocaine was found in every sample of tiny river creatures from 15 sites.", "answer": True,
   "why": "All 66 samples from five river systems in Suffolk held cocaine, in tiny amounts. It was one county, sampled once."},
  {"claim": "cl_coc_river_shrimp", "statement": "That study showed that cocaine in the rivers harms the shrimp.", "answer": False,
   "why": "Harm was not measured. A model gave cocaine a low chance of an effect, and the authors say more work is needed."}],
 "ketamine": [
  {"claim": "cl_coc_river_shrimp", "statement": "Ketamine has been found in tiny river creatures in England.", "answer": True,
   "why": "In one Suffolk study it was in 76 in 100 samples. The amounts were tiny and harm was not measured."},
  {"claim": "cl_coc_river_shrimp", "statement": "In that Suffolk study, ketamine was found in the creatures but never in the river water.", "answer": False,
   "why": "Ketamine was often found in the river water too."}],
 "benzodiazepines": [
  {"claim": "cl_coc_river_shrimp", "statement": "Alprazolam was found in most samples of tiny river creatures in one English study.", "answer": True,
   "why": "It was in 88 in 100 samples from 15 sites in Suffolk. The amounts were tiny and harm was not measured."},
  {"claim": "cl_coc_river_shrimp", "statement": "In that study, cocaine was the only drug found in the river creatures.", "answer": False,
   "why": "56 chemicals were found in them, among them alprazolam, ketamine and lidocaine."}],
 "heroin": [
  {"claim": "cl_her_epigenetic_ageing", "statement": "In one New York study, a DNA ageing clock did not run faster in people who had used heroin for years.", "answer": True,
   "why": "It read them about half a year older than their real age, against about five years for the comparison group. The study was small and the groups' ages differed."},
  {"claim": "cl_her_epigenetic_ageing", "statement": "That study settled that heroin does not make the body age faster.", "answer": False,
   "why": "It was one small study with one clock, and the heroin group was about 12 years older, which may hide a real difference."}],
 "fentanyl-and-analogues": [
  {"claim": "cl_fent_teen_overdose_deaths", "statement": "Most overdose deaths of US 10- to 19-year-olds from 2019 to 2021 involved illegally made fentanyl.", "answer": True,
   "why": "84 in 100 did, in records from 47 states and districts. About 1 in 4 deaths had signs of fake pills."},
  {"claim": "cl_fent_teen_overdose_deaths", "statement": "Most young people in these US records who died of an overdose had a known history of using opioids.", "answer": False,
   "why": "Only 35 in 100 had a known history of using opioids."}],
 "general": [
  {"claim": "cl_fent_teen_overdose_deaths", "statement": "As fewer US school students used drugs in 2019–2020, teenage overdose deaths fell.", "answer": False,
   "why": "Overdose deaths of 10- to 19-year-olds about doubled from late 2019 to late 2021, while surveys found fewer school students using drugs."},
  {"claim": "cl_fent_teen_overdose_deaths", "statement": "In 2 of 3 overdose deaths of US 10- to 19-year-olds, someone else was nearby.", "answer": True,
   "why": "Someone was nearby, such as in another room. Most did not respond, mostly because they were apart or did not know about the drug use."}]}}
json.dump(L, open(R / "data/verification/v65/h34/w1552_simple.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------------- Slim cards ----------------
def card(ref, sub, design, detail, can, cannot, sample, expo, comp, outc, anal, gap, repl, fund, settle, rob, kf, src, issues=None):
    c = {"id": "sc_" + ref, "substance": sub, "reference": ref, "design": design, "design_detail": detail, "can_establish": can,
         "cannot_establish": cannot, "sample": sample, "exposure": expo, "comparison": comp, "outcomes": outc, "analysis": anal,
         "interpretation_gap": gap, "replication": repl, "funding": fund, "what_would_settle_it": settle, "risk_of_bias": rob}
    if issues: c["reporting_issues"] = issues
    c["key_findings"] = kf
    c["verification"] = {"status": "first-pass", "first_pass_by": W, "first_pass_on": D, "source_read": src}
    return c
P = "PMC HTML"
cards = {
 "cocaine": card(m, "cocaine", "cross-sectional",
  "Environmental biomonitoring: one round of sampling (July 2018) of freshwater invertebrates and river water at 15 Suffolk sites, LC-MS/MS for 107 compounds, with a modelled 'effect pressure'.",
  "Which compounds were present in these animals and waters at that time.", "Harm to the animals; sources; levels elsewhere or at other times.",
  {"n_total": 66, "recruitment": "Kick sampling at 15 sites in 5 catchments chosen from Environment Agency sites (Sample collection).", "selection_effects": "One county, one month after a record dry spell; other species at a few sites."},
  {"measurement": "Validated LC-MS/MS on pooled freeze-dried animals and on water.", "polysubstance": "Not applicable."},
  {"controls": "None; across compounds and catchments.", "unmeasured_premorbid": "Not applicable."},
  {"instruments": "Detection frequency and concentration per compound; internal toxic or effect units.", "operationalization": "Detected, below LOQ, or quantified.", "n_outcomes_tested": 67, "multiplicity_correction": "None."},
  {"effect_sizes": "Cocaine in 100% of 66 samples, mean 5.9 ng/g; lidocaine 95%, alprazolam 88%, ketamine 76%.", "covariates": "None.", "preregistration": "none"},
  {"results_show": "Cocaine in every animal sample, at similar levels across catchments.", "claimed": "Widespread contamination; low effect potential for cocaine; no conclusion on harm without further work.", "gap_assessment": "none"},
  {"status": "not-attempted", "timeline": [{"year": 2019, "event": "Authors cite one earlier occurrence study of cocaine in mussels."}]},
  {"funder": "UK Biotechnology and Biological Sciences Research Council (iNVERTOX).", "declared_conflicts": "No financial conflict declared."},
  "Repeated sampling across seasons and regions, with effect studies in the animals.",
  {"instrument": "editors-qualitative", "domains": [{"domain": "Sampling", "judgment": "some-concerns", "note": "One round in a dry month; pooled animals."},
   {"domain": "Effect model", "judgment": "some-concerns", "note": "Human treatment levels as a stand-in; thresholds unknown."}], "overall": "some-concerns",
   "reasoning": "Sound measurement; occurrence is reliable for this time and place, the effect estimate is weak."},
  [{"finding": "Cocaine detected and quantified in all 66 animal samples at all 15 sites; similar across catchments.", "page": P, "locator": "Results and discussion > ... > Illicit drugs, drugs of abuse and life-style related compounds, 1st paragraph"},
   {"finding": "Detection: cocaine 100%, lidocaine 95%, alprazolam 88%, ketamine 76%; 56 compounds found in the animals.", "page": P, "locator": "Conclusion, 1st paragraph"},
   {"finding": "Source of cocaine unclear; in water below the limit of quantification.", "page": P, "locator": "Results and discussion > ... > Illicit drugs, drugs of abuse and life-style related compounds, 1st paragraph"},
   {"finding": "Modelled effect potential of cocaine low.", "page": P, "locator": "Results and discussion > Estimating the toxic or effect pressure of contaminants in the aquatic environment, 2nd paragraph"}],
  MS, [{"issue": "The abstract names cocaine and lidocaine as present in all biota samples; the Conclusion gives lidocaine 95%.", "page": P}]),
 "heroin": card(j, "heroin", "case-control",
  "Case-control comparison of Horvath epigenetic clock age acceleration in blood between people with heroin use disorder and non-using controls, all of African ancestry and low SES, New York.",
  "Whether this clock differed between these two groups.", "Whether heroin causes or prevents ageing; other clocks or populations.",
  {"n_total": 96, "recruitment": "Newspaper and online advertisements; NYSPI/Columbia (Recruitment and screening).", "selection_effects": "Excluded HIV, chronic pain, chronic inflammatory or metabolic disease, heavy other drug use."},
  {"measurement": "DSM-5 moderate-to-severe OUD; ASI, DAST-10, years and daily use; urine toxicology.", "polysubstance": "Moderate-to-severe use of other drugs excluded; nicotine allowed."},
  {"controls": "32 controls without substance use disorder (except nicotine), described as matched on sex, age, SES and smoking.", "unmeasured_premorbid": "Trauma, other exposures; control group about 12 years younger."},
  {"instruments": "Horvath DNAm age from 353 CpGs, Illumina 450K.", "operationalization": "DNAm age minus chronological age.", "n_outcomes_tested": 1, "multiplicity_correction": "None."},
  {"effect_sizes": "Age acceleration +0.56 vs +5.19 years, p < 0.05; no link with use measures.", "covariates": "None in the main t-test.", "preregistration": "unknown"},
  {"results_show": "No faster clock in the heroin group; less lead than controls.", "claimed": "No evidence heroin causes epigenetic age acceleration, with reservation.", "gap_assessment": "minor"},
  {"status": "not-attempted", "timeline": [{"year": 2023, "event": "Described by the authors as the first assessment of opioid use disorder and epigenetic ageing."}]},
  {"funder": "US National Institute on Drug Abuse (R21 DA043199; T32DA007294); NIMHD pilot.", "declared_conflicts": "Two authors report industry funding or consulting (BioXcel, Merck and others)."},
  "An age-matched, larger study with several clocks and trauma and other drug use measured.",
  {"instrument": "editors-qualitative", "domains": [{"domain": "Comparability", "judgment": "high", "note": "Groups about 12 years apart; clock lead falls with age."},
   {"domain": "Measurement", "judgment": "some-concerns", "note": "Clock correlated with age only r = 0.39."}], "overall": "high",
   "reasoning": "Age mismatch and small size make the null result fragile."},
  [{"finding": "Age acceleration +0.56 years (heroin) vs +5.19 (controls), p < 0.05.", "page": P, "locator": "Results > Epigenetic aging, 1st paragraph"},
   {"finding": "No significant link of years or amount of use with acceleration.", "page": P, "locator": "Results > Epigenetic aging, 1st paragraph"},
   {"finding": "Control group significantly younger; acceleration falls with age; repeat in age-matched sample.", "page": P, "locator": "Discussion, 4th paragraph"},
   {"finding": "Possibly underpowered for a 2-year difference.", "page": P, "locator": "Discussion, 5th paragraph"}],
  JS, [{"issue": "Results say no significant demographic differences; the Discussion says controls were significantly younger (p < 0.0001); mean ages 48.1 vs 36.3 in the abstract. Table 1 is not in the PMC text.", "page": P}]),
 "fentanyl-and-analogues": card(t, "fentanyl-and-analogues", "registry",
  "CDC surveillance report (MMWR) from SUDORS records of unintentional and undetermined-intent overdose deaths at ages 10–19, July 2019 to December 2021.",
  "Counts, trends, drugs involved and recorded circumstances of these deaths in reporting jurisdictions.", "Rates per young person; causes of the rise; the whole country.",
  {"n_total": 2231, "recruitment": "All such deaths in 32 (trends), 47 (drugs) or 43 (circumstances) funded jurisdictions (Main text, 2nd paragraph).", "selection_effects": "Only reporting jurisdictions; some report counties only."},
  {"measurement": "Death certificates, post-mortem toxicology, coroner or medical examiner reports.", "polysubstance": "Drugs involved recorded together; combinations given."},
  {"controls": "Earlier six-month periods.", "unmeasured_premorbid": "Not applicable."},
  {"instruments": "Monthly counts; percentages by drug and circumstance.", "operationalization": "Median monthly deaths by six-month period.", "n_outcomes_tested": 3, "multiplicity_correction": "None."},
  {"effect_sizes": "Median monthly deaths +109%; IMF-involved +182%; IMFs 83.9%; counterfeit pills 24.5%.", "covariates": "None.", "preregistration": "none"},
  {"results_show": "Deaths about doubled; most involved illicit fentanyls.", "claimed": "More potent drugs rather than more use suggested as the reason.", "gap_assessment": "minor"},
  {"status": "n/a", "timeline": [{"year": 2022, "event": "Cites an earlier report of a 94% rise at ages 14–18 from 2019 to 2020."}]},
  {"funder": "CDC (authors' agency).", "declared_conflicts": "None declared."},
  "Death rates by age with population denominators, linked to measures of drug use and drug supply over time.",
  {"instrument": "editors-qualitative", "domains": [{"domain": "Coverage", "judgment": "some-concerns", "note": "32 to 47 jurisdictions."},
   {"domain": "Ascertainment", "judgment": "some-concerns", "note": "Circumstances under-recorded; toxicology varies."}], "overall": "some-concerns",
   "reasoning": "Official records reliable for counts and drugs; circumstances incomplete."},
  [{"finding": "Median monthly deaths 32.5 to 68 (+109%); IMF-involved 22 to 62 (+182%).", "page": P, "locator": "Main text, 3rd paragraph"},
   {"finding": "Of 2,231 deaths, 83.9% involved IMFs, 91.3% any opioid.", "page": P, "locator": "Main text, 4th paragraph; Table"},
   {"finding": "Counterfeit pills 24.5%; opioid use history 35%; potential bystander 66.9%.", "page": P, "locator": "Main text, 5th paragraph; Table"}],
  TS)}
for sub, c in cards.items():
    json.dump(c, open(R / f"data/study-cards/_incoming/{sub}/sc_{c['reference']}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
