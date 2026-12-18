#!/usr/bin/env python3
"""Writer 1351 (batch h30): builds data/claims/_incoming/v65_w1351.json."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
D = "2026-12-18"
BY = "AI reader 1351 (v65 writer), from the PMC full text"

def A(ref, loc, locate, ext, role="supports", src=None):
    return {"reference": ref, "study_card": "sc_" + ref, "page": "PMC HTML", "locator": loc, "locate": locate,
            "extracted": ext, "role": role, "anchor_status": "ai-located", "located_by": BY, "located_on": D,
            "source_read": src}

def dom(**kw):
    out = {}
    for k in ["risk_of_bias", "inconsistency", "indirectness", "imprecision", "publication_bias"]:
        lv, note = kw[k]
        out[k] = {"levels": lv, "note": note}
    for k in ["large_effect", "dose_response", "plausible_confounding"]:
        out[k] = {"levels": 0}
    return out

VB = "PMC full text PMC12426793 (JAMA Network Open research letter), all sections and Tables 1 and 2"
LU = "PMC full text PMC4062705 (BMJ), all sections and Tables 1 and 2"
NE = "PMC full text PMC6724149 (JAMA Network Open), all sections and Tables 1 to 3"

c1 = {
 "id": "cl_psi_shop_edibles",
 "substance": "psilocybin",
 "section": 6,
 "statement": "In 12 products sold as 'magic mushroom' sweets (11 gummies and 1 chocolate) bought in retail shops in Portland, Oregon, USA, and analysed in a laboratory by chromatography and mass spectrometry against reference standards (a case series published as a research letter; van Breemen et al., 2025), none contained psilocybin, the main active compound of magic mushrooms, including the one gummy whose label said it held psilocybin; muscarine and muscimol, the fly agaric (Amanita muscaria) compounds listed on one label, were not found in any product either. 7 gummies and the chocolate (8 of the 12, editors' count) held active ingredients their labels did not list: caffeine (1 gummy); kava compounds, kavalactones (1 gummy); cannabis compounds including delta-9 THC (1 gummy); psilocin, the compound the body makes from psilocybin, but without psilocybin or the mushroom's precursor compounds baeocystin and norbaeocystin (2 gummies and the chocolate), which the authors read as suggesting that synthetic psilocin had been added; and synthetic psychoactive tryptamines that do not occur in Psilocybe mushrooms, mipracetin and 4-hydroxy-diethyltryptamine and an isomer of each (2 gummies). No active ingredient was detected in 4 of the 12 (gummies 1, 5, 7 and 10). Harms: the authors write that the synthetic tryptamines, whose toxicology and pharmacology are unknown, raise significant safety concerns, and that the other adulterants also pose risks, especially when eaten without knowing; kava, they note, has been linked to liver damage. The paper reports, from the US Centers for Disease Control and Prevention, 180 emergency cases, 73 hospital admissions and 3 deaths associated with such products in 34 states during 2024 (second-hand; not measured in this study). Limits: 12 products from one city, bought once, chosen in a way the paper does not describe; the authors name the small number of products as a limitation; the study reports which compounds were found, not how much of each, and tested what was in the products, not what happened to people who ate them. It does not show how common such products are elsewhere.",
 "plain": "Do the 'magic mushroom' gummies and chocolates sold in shops really contain magic mushrooms? In one US laboratory test of 12 such sweets bought in shops in Portland, Oregon, none held psilocybin, the main active compound of magic mushrooms, not even the one whose label said it did. 8 of the 12 held ingredients their labels did not list: caffeine, kava, cannabis compounds including THC, or psilocin (the compound the body makes from psilocybin) without the mushroom's other compounds, which suggests it was made in a lab. Two held man-made psychedelic compounds that do not come from mushrooms at all, whose effects and poisoning risks are unknown, the authors write, and 4 held no active ingredient that the tests found. So people buying these sweets may be eating something quite different from what they think, and the paper cites US health officials reporting emergency visits, hospital stays and deaths linked with such products in 2024. This was a small test of 12 products from one city, bought once: it shows what was in them, not how common this is elsewhere, and not what happened to people who ate them.",
 "population": "12 retail products sold as 'magic mushroom' edibles (11 gummies, 1 chocolate) bought in shops in Portland, Oregon, USA (not people)",
 "exposure": "Laboratory analysis of each product's active compounds (Oregon-accredited HPLC for psilocybin and psilocin; GC-MS; UHPLC with high-resolution and tandem mass spectrometry; comparison with standards)",
 "comparator": "The active ingredients listed on each product's label",
 "outcome": "Presence of psilocybin, psilocin and other active compounds, and whether they matched the label (amounts not reported)",
 "relation": "describes",
 "magnitude": "Psilocybin detected in 0 of 12 products (including gummy 7, labelled as containing psilocybin). Undisclosed active ingredients in 7 gummies and the chocolate (8 of 12, editors' count): caffeine (gummy 3); kavalactones (gummy 2); cannabinoids incl. delta-9 THC (gummy 4); psilocin without psilocybin, baeocystin or norbaeocystin (gummies 6 and 11, chocolate); synthetic tryptamines mipracetin and 4-hydroxy-diethyltryptamine with isomers (gummies 8 and 9). No active ingredient detected: gummies 1, 5, 7 and 10 (4 of 12). Second-hand (CDC, cited in the Introduction): 180 emergency cases, 73 hospitalizations, 3 deaths in 34 states during 2024.",
 "evidence": [
  A("vanbreemen_2025", "Methods, 1st paragraph; Table 1",
    "Samples of 12 magic mushroom products (11 gummies and 1 chocolate) were purchased",
    "Case series of a select group of consumer products (no human participants; exempt by the Oregon State University review board): 12 magic mushroom products, 11 gummies and 1 chocolate, bought at retail shops in Portland, Oregon. Psilocybin and psilocin tested by an Oregon-accredited HPLC method; extracts also analysed by GC-MS with mass spectral libraries, and compounds confirmed or further identified by UHPLC with high-resolution mass spectrometry and with tandem mass spectrometry on 3 instruments, compared with standards (Table 2).", src=VB),
  A("vanbreemen_2025", "Results, 1st paragraph; Table 1",
    "but none was detected in this or any of the products",
    "Most labels listed confectionery ingredients; some listed active ingredients that were not detected, or none. The label of gummy 7 indicated psilocybin, but none was detected in it or in any of the products. Muscarine and muscimol, Amanita muscaria compounds listed on the label of gummy 1, were not detected in any product.", src=VB),
  A("vanbreemen_2025", "Results, 2nd paragraph; Table 1",
    "We found 7 gummies and the chocolate were adulterated because they contained ingredients",
    "7 gummies and the chocolate held ingredients not disclosed on their labels: gummy 3 caffeine; gummies 6 and 11 and the chocolate psilocin but not psilocybin or its biosynthetic precursors baeocystin and norbaeocystin, which the authors say suggests adulteration with synthetic psilocin; gummy 2 a kava extract (kavalactones: kavain, dihydromethysticin, yangonin, methysticin), kava being linked to hepatotoxicity (liver damage), the authors note; gummy 4 a cannabis extract (cannabidiol, cannabidivarin, cannabichromene, delta-9 THC, cannabinol). Editors' count: 8 of the 12 products.", src=VB),
  A("vanbreemen_2025", "Results, 3rd paragraph; Tables 1 and 2",
    "Gummies 8 and 9 contained synthetic psychoactive tryptamines or syndelics that do not occur",
    "Gummies 8 and 9 held synthetic psychoactive tryptamines ('syndelics') that do not occur naturally in Psilocybe mushrooms: mipracetin (4-acetoxy-N-methyl-N-isopropyltryptamine), 4-hydroxy-diethyltryptamine, and isomers of each. No active ingredients were detected in gummies 1, 5, 7 and 10.", src=VB),
  A("vanbreemen_2025", "Discussion, 1st paragraph",
    "Other adulterants also pose potential risks, especially when consumed unknowingly",
    "The authors write that many unregulated retail magic mushroom edibles lack psilocybin and are adulterated with synthetic tryptamines, botanicals or other undeclared compounds; that syndelics, with unknown toxicology and pharmacology, raise significant safety concerns; that other adulterants also pose potential risks, especially when consumed unknowingly; and that mislabelling endangers consumers. They call for better testing standards, stricter regulation and enforcement.", src=VB),
  A("vanbreemen_2025", "Discussion, 1st paragraph",
    "One study limitation is the small number of products tested",
    "The authors name the small number of products tested as a limitation, and say the findings agree with earlier studies of mislabelling and adulteration of Amanita muscaria and Psilocybe products, including edibles (not read here).", role="qualifies", src=VB),
  A("vanbreemen_2025", "Introduction, 1st paragraph",
    "Centers for Disease Control and Prevention reported 180 emergency cases, 73 hospitalizations, and 3 deaths",
    "Background, second-hand: during 2024 the US Centers for Disease Control and Prevention reported 180 emergency cases, 73 hospitalizations and 3 deaths associated with these products in 34 states. Psilocin is described as the metabolite of psilocybin, both produced by Psilocybe mushrooms; unregulated products marketed as magic mushroom edibles are said often to contain no psilocybin and instead muscimol, synthetic tryptamines or other adulterants.", src=VB),
 ],
 "grade": {
  "starting_level": "low",
  "domains": dom(
    risk_of_bias=(1, "12 products bought in one city in a way the paper does not describe; not a representative sample of the market."),
    inconsistency=(0, "Not rated: one study."),
    indirectness=(0, "Rated as worded: what these products held, not what happened to people who ate them."),
    imprecision=(1, "12 products; how common this is cannot be estimated with any precision."),
    publication_bias=(0, "Not assessed for a single study.")),
  "certainty": "very-low",
  "reasoning": "A descriptive laboratory case series starts low; one level off for an unexplained, small sample from one city and one for imprecision, giving very low as a measure of how common such products are. The chemistry itself, compounds confirmed by several mass spectrometry methods against standards, is sound for these 12 products: none held psilocybin and most held undisclosed compounds. The harm figures from the CDC are second-hand. Status single-study."
 },
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "Drafted by AI reader 1351 (v65 writer) from van Breemen et al. (2025), read in full from the PMC full text; anchors ai-located."}],
 "verification": {"status": "draft", "drafted_by": "AI reader 1351 (v65 writer)", "drafted_on": D}
}

c2 = {
 "id": "cl_gen_antidepressant_warnings_youth",
 "substance": "general",
 "section": 12,
 "statement": "In people enrolled in 11 US health plans of the Mental Health Research Network (about 10 million members in 12 states; health-care claims from 2000 to 2010, deaths to 2008), a quasi-experimental interrupted time-series study (Lu et al., 2014) compared quarterly rates after the widely publicised US Food and Drug Administration (FDA) warnings of 2003–2004 that antidepressants might raise the risk of suicidal thoughts and behaviour in young people, with the media coverage around them, against what the trends before the warnings predicted. In the second year after the warnings, antidepressant use was 31.0% lower than expected in adolescents aged 10–17 (about 1.1 million per quarter; 95% CI −33.0% to −29.0%), 24.3% lower in young adults aged 18–29 (about 1.4 million; −25.4% to −23.2%) and 14.5% lower in adults aged 30–64 (about 5 million; −16.0% to −12.9%), who were not the warnings' target. At the same time, poisonings with psychotropic medicines treated in hospital or an emergency room, which the authors use as a validated stand-in for suicide attempts, were 21.7% higher than expected in adolescents (4.9% to 38.5%) and 33.7% higher in young adults (26.9% to 40.4%), about 2 and 4 more per 100,000 people, or about 77 more poisonings among 2.5 million young people, with no clear change in adults (5.2%, −6.5% to 16.9%). Among adolescents the rise was clear in males (104.3%, 26.7% to 181.9%) but not in females (1.7%, −3.4% to 6.9%); among young adults it was clear in both. Deaths by suicide, far rarer, showed no change in any age group. The authors suggest the rise in poisonings might be one consequence of less treatment of depression, noting that earlier studies found no increase in other treatments for young people after the warnings. The paper reports, second-hand, that the warnings rested on an FDA-solicited meta-analysis of trials in which young people given antidepressants had about twice the rate of suicidal thoughts or behaviour of those given placebo (relative risk 1.95, 1.28 to 2.98), mostly thoughts rather than attempts, in trials not designed to measure this. Limits: observational: the design compares with earlier trends and cannot by itself prove that the warnings caused the changes, and other events at the same time may count; poisonings stand in for suicide attempts (in a validation study 79.7% of such poisonings were suicide attempts, and they make up about 38% of attempts), and only attempts that received medical care were counted, so the authors judge the rise underestimated; the people studied were mostly insured; population rates cannot show what happened to any one person. This answer reports what followed a warning; it gives no advice on starting, stopping or changing any medicine, which is a decision to make with a doctor.",
 "plain": "Did the 2003 US warnings that antidepressants might raise suicidal thoughts in young people make them safer? In one large study of 11 US health plans, after the widely publicised warnings fewer young people took antidepressants: in the second year, use was about 31% below the earlier trend among 10- to 17-year-olds and 24% below among 18- to 29-year-olds. At the same time, poisonings with medicines that needed hospital or emergency care, which the authors use as a stand-in for suicide attempts, rose above the earlier trend by about 22% and 34%. In real numbers that is small, about 2 and 4 more per 100,000 young people, but it went the opposite way from what the warnings intended. Deaths by suicide did not change. The study follows whole populations over time, so it shows a link, not proof that the warnings caused the rise, and other things changing at the time may have played a part. The warnings themselves rested on trials in which young people on antidepressants reported suicidal thoughts or behaviour about twice as often as those on dummy pills, as the paper describes. Nothing here is advice to start or stop a medicine: that is a decision to make with a doctor.",
 "population": "Enrollees of 11 US health plans in the Mental Health Research Network (about 10 million people in 12 states), 2000–2010: adolescents 10–17 (about 1.1 million per quarter), young adults 18–29 (about 1.4 million) and adults 30–64 (about 5 million)",
 "exposure": "The period after the widely publicised FDA antidepressant warnings of 2003–2004 and their media coverage (first quarter of 2005 to last quarter of 2010)",
 "comparator": "Expected rates from each age group's pre-warning trend (first quarter of 2000 to third quarter of 2003); adults 30–64, not targeted by the warnings, as a comparison group",
 "outcome": "Antidepressant dispensing; psychotropic drug poisonings treated in hospital or emergency rooms (a proxy for suicide attempts); deaths by suicide",
 "relation": "is-associated-with",
 "magnitude": "Second year after the warnings, against expected (Table 2): antidepressant use −30.97% (−33.0 to −28.96) adolescents, −24.29% (−25.42 to −23.16) young adults, −14.46% (−16.04 to −12.88) adults; absolute −696, −1216, −1621 dispensings per 100,000. Psychotropic poisonings +21.70% (4.94 to 38.45) adolescents, +33.68% (26.93 to 40.43) young adults, +5.19% (−6.51 to 16.89) adults; absolute 2 (0.73 to 3.30), 4 (3.33 to 4.73), 0.52 (−0.60 to 1.64) per 100,000. Adolescent males +104.30% (26.65 to 181.91), females +1.74% (−3.41 to 6.88); young adult males +33.84%, females +35.94%. About 77 additional poisonings among 2.5 million young people (22 adolescents, 55 young adults). Suicide deaths: no change in any age group. Second-hand (Introduction): FDA meta-analysis relative risk for suicidal behaviour or ideation 1.95 (1.28 to 2.98).",
 "evidence": [
  A("lu_2014", "Methods > Health plans and data source, 1st and 2nd paragraphs",
    "provide care to a diverse population of 10 million people in 12 states",
    "11 geographically distributed US healthcare organisations in the Mental Health Research Network, caring for about 10 million people in 12 states; members enrolled through employer-sponsored insurance, individual plans, and Medicare and Medicaid programmes; data from the HMO Research Network Virtual Data Warehouse (demographics, enrolment, inpatient and outpatient care, outpatient pharmacy, causes of death from state death registries); deaths analysed up to and including 2008 because of reporting lag.", src=LU),
  A("lu_2014", "Methods > Study cohorts and outcome measures, 1st and 3rd paragraphs",
    "Non-fatal poisoning by psychotropic drugs (predominantly tranquilizers) has a positive predictive value of 79.7%",
    "Cohorts: adolescents 10-17, young adults 18-29, adults 30-64; adults were not targeted by the warnings and served as a control group; cohorts not limited to people with a depression diagnosis. Suicide attempts measured by poisoning by psychotropic agents (ICD-9 969) treated in hospital or emergency rooms, used instead of self-harm codes that are incompletely recorded; such poisoning has a positive predictive value of 79.7% for suicide attempts (sensitivity 38.3%, specificity 99.3%).", src=LU),
  A("lu_2014", "Methods > Study design and statistical analysis, 1st to 3rd paragraphs",
    "comparing the overall changes in outcome attributable to the warnings with counterfactual estimates",
    "Interrupted time series with segmented regression, adjusted for baseline trends, season and autocorrelation: pre-warning period first quarter of 2000 to third quarter of 2003; phase-in period (last quarter of 2003 to last quarter of 2004) excluded; post-warning period first quarter of 2005 to last quarter of 2010. Absolute and relative differences given for the second year after the warnings (last quarter of 2006), against counterfactual estimates of what would have happened without the warnings.", src=LU),
  A("lu_2014", "Results > Effects of the warnings > Adolescents, 1st paragraph; Table 2",
    "significant relative increase of 21.7% in psychotropic drug poisonings in the second year",
    "Adolescents: relative reduction in antidepressant use of 31.0% in the second year after the warnings (95% CI −33.0% to −29.0%); relative increase in psychotropic drug poisonings of 21.7% (4.9 to 38.5), absolute 0.002 percentage points (Table 2: 2 per 100 000 people, 0.73 to 3.30). Increases significant among males (Table 2: males 104.30%, 26.65 to 181.91; females 1.74%, −3.41 to 6.88). Sensitivity analysis: poisonings by any drugs up 13.9% (10.0% to 17.8%).", src=LU),
  A("lu_2014", "Results > Effects of the warnings > Young adults, 1st paragraph; Table 2",
    "with a relative increase of 33.7% in the second year after the warnings",
    "Young adults: relative reduction in antidepressant use of 24.3% (−25.4% to −23.2%); relative increase in psychotropic drug poisonings of 33.7% (26.9% to 40.4%), absolute 0.004 percentage points (Table 2: 4 per 100 000 people, 3.33 to 4.73); increases significant in both sexes (Table 2: females 35.94%, males 33.84%). No change in poisonings by any drugs in the sensitivity analysis.", src=LU),
  A("lu_2014", "Results > Effects of the warnings > Adults, 1st paragraph; Table 2",
    "There was a statistically insignificant increase in the trend of psychotropic drug poisonings",
    "Adults: relative reduction in antidepressant use of 14.5% (−16.0% to −12.9%); relative increase in psychotropic drug poisonings of 5.2% (−6.5 to 16.9), not statistically significant; no change in completed suicides.", src=LU),
  A("lu_2014", "Abstract, 6th paragraph (Results); Results > Effects of the warnings > Adolescents, 2nd paragraph, and Young adults, 2nd paragraph",
    "Completed suicides did not change for any age group",
    "Completed suicides did not change in any age group; they were rare (adolescents 0.31 to 0.82 per 100 000 per quarter before the warnings and 0.28 to 0.68 after; young adults 1.25 to 1.76 before and 1.33 to 1.85 after).", src=LU),
  A("lu_2014", "Discussion, 3rd paragraph",
    "These reflected absolute increases of 77 poisonings in our cohort of 2.5 million young people",
    "The relative increases (21.7% in adolescents, 33.7% in young adults) reflect 77 additional poisonings among 2.5 million young people (22 adolescents and 55 young adults; 2 and 4 per 100 000). The authors say the excess is an underestimate (second year only, poisonings only) and that, being simultaneous with reduced antidepressant use, it might be one consequence of under-treatment of mood disorders, supported by other studies finding no compensating increase in alternative treatments.", src=LU),
  A("lu_2014", "Discussion > Strengths and limitations of this study, 2nd paragraph",
    "cannot be used to make inferences about patient level outcomes",
    "Limitations: only medically treated poisonings were measured, and only about a third of suicide attempts are medically treated; psychotropic poisonings account for about 38% of suicide attempts, so increases are underestimated; mostly insured people; no reliable data on socioeconomic status or race for the early 2000s; population rates cannot be used for inferences about individual patients.", role="qualifies", src=LU),
  A("lu_2014", "Introduction, 1st and 2nd paragraphs",
    "relative risk for suicidal behavior or ideation of 1.95",
    "Background, second-hand: FDA health advisories in 2003-2004 warned of increased suicidality (ideation and behaviour) in children and adolescents taking antidepressants; a boxed warning followed in October 2004, extended to young adults in May 2007. An FDA-solicited meta-analysis gave a relative risk for suicidal behaviour or ideation of 1.95 (1.28 to 2.98) with antidepressants against placebo in young people; the trials were not designed to estimate suicidality and most events were ideation, not attempts or suicides. Media coverage was widespread and often alarming.", role="qualifies", src=LU),
 ],
 "grade": {
  "starting_level": "low",
  "domains": dom(
    risk_of_bias=(0, "Interrupted time series on whole populations, adjusted for earlier trends and season, with adults as a comparison group; other events at the same time cannot be excluded, which the 'linked with' wording reflects."),
    inconsistency=(0, "Not rated: one study; the authors report consistent increases across regional sites (data not shown)."),
    indirectness=(0, "Rated as worded: poisonings with psychotropic medicines treated in hospital or emergency care, a validated stand-in for suicide attempts, named as such."),
    imprecision=(0, "Very large populations; the adolescent interval is wide (4.9% to 38.5%) but excludes no change."),
    publication_bias=(0, "Not assessed for a single study.")),
  "certainty": "low",
  "reasoning": "An observational quasi-experimental study starts low and is not rated down: the design controls for earlier trends, the populations are very large, and the claim is worded as a link with poisonings as a named stand-in for attempts. It is not raised either: the absolute changes are small and other events at the time cannot be ruled out. Rated as worded: after the warnings, antidepressant use fell and treated psychotropic poisonings in young people rose above trend; suicide deaths did not change. Status single-study."
 },
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "Drafted by AI reader 1351 (v65 writer) from Lu et al. (2014), read in full from the PMC full text; anchors ai-located."}],
 "verification": {"status": "draft", "drafted_by": "AI reader 1351 (v65 writer)", "drafted_on": D}
}

c3 = {
 "id": "cl_opi_appointment_time",
 "substance": "prescription-opioids",
 "section": 12,
 "statement": "In 678,319 primary care appointments in 2017 with 5,603 US primary care doctors (internal medicine, family or general practice) whose practices use one health-record company's services (athenahealth), for 642,262 adults (61.1% women) with a newly recorded painful condition (back pain, headache, joint disease, other musculoskeletal pain or other pain) who had had no opioid prescription in the past year and no current cancer, a cross-sectional study (Neprash & Barnett, 2019) compared each doctor's prescribing with their own at different points of the working day. Allowing for patients' age, sex, insurance, pain type and long-term illnesses, appointment length, season and the doctor, the chance that an appointment ended with an opioid prescription rose over the day, from 4.0% of the 1st to 3rd appointments to 5.3% of the 19th to 21st, 1.3 percentage points or a 33% relative rise; and, at the same hour of day, with lateness, from 4.4% of appointments starting 0–9 minutes late to 5.2% of those starting 60 minutes or more late, a 17% relative rise. Prescriptions of non-opioid anti-inflammatory painkillers (NSAIDs; 14.3% of appointments) and referrals to physical therapy (6.8%) showed no similar pattern (14.3% against 14.6% and 6.8% against 6.7%, first against last appointments), nor did first prescriptions of blood-pressure medicines and statins. The pattern held in Medicare-only and commercially insured-only samples and in 15-minute appointments only. Had the first 3 appointments' rate held all day, the authors estimate 4,459 fewer opioid prescriptions in the sample in 2017 (a model estimate). The authors call the effect modest, small next to the wide differences between doctors, hospitals and regions, and read it as consistent with tiredness or rushed decisions when running late, while stating that they cannot confirm the mechanism because they could not observe doctors' reasoning. They note, citing other studies, that even short opioid prescriptions can play a substantial role in a move to long-term opioid use. Limits: observational, and by the authors' own statement not to be read as cause; pain severity and how well earlier treatment had worked were not recorded, so whether each prescription was appropriate cannot be judged; patients seen later may differ in ways not measured (later in the day they were more often women and less often had long-term illnesses), though the lateness analysis, at the same hour, gave similar results; the outcome is the doctor's order, not whether it was filled; the doctors were a convenience sample of one company's clients and care outside that system was not seen.",
 "plain": "Does a doctor's choice to prescribe strong painkillers depend only on your pain? In a study of 678,319 US primary care visits in 2017 by adults with a new pain who had not had opioids in the past year, the same doctors were more likely to prescribe an opioid later in their working day: 4.0% of their first three appointments ended with one, against 5.3% of the 19th to 21st. Opioid prescribing also rose when appointments ran late, from 4.4% of those under 10 minutes late to 5.2% of those an hour or more late. Other pain treatments, anti-inflammatory painkillers and referrals to physiotherapy, did not rise over the day. The authors say this fits with tiredness or time pressure but could not prove why. The change is small in real numbers, and the study shows a link, not a cause: it could not see how bad each person's pain was, so it cannot say which prescriptions were right or wrong. The authors note, from other studies, that even short opioid prescriptions can play a part in long-term opioid use.",
 "population": "Adults with a newly recorded painful condition and no opioid prescription in the past year (no current cancer), seen in 678,319 weekday primary care appointments in 2017 by 5,603 US internal medicine, family or general practice physicians using athenahealth (642,262 patients, 61.1% women)",
 "exposure": "Later appointment order within the physician's workday (19th to 21st appointment), or later start against the scheduled time (60 minutes or more late)",
 "comparator": "The same physician's 1st to 3rd appointments, or appointments starting 0–9 minutes late",
 "outcome": "Opioid prescription ordered at the appointment; NSAID prescription and physical therapy referral as comparison treatments",
 "relation": "is-associated-with",
 "magnitude": "Adjusted opioid prescribing (Table 2, main model): 1st–3rd appointments 4.03% (3.94–4.13) against 19th–21st 5.34% (5.11–5.57), +1.3 percentage points, 33% relative; Medicare only 4.43% against 5.94%; commercial only 3.10% against 4.20%. By lateness (Table 3, main model, adjusted for start hour): 0–9 minutes 4.45% (4.33–4.56) against 60 or more minutes 5.18% (4.97–5.40), 17% relative. NSAIDs 14.3% against 14.6% (P = .12) by order, 14.3% against 14.4% (P = .52) by lateness; physical therapy 6.8% against 6.7% (P = .28), 6.8% against 6.8% (P = .98). Model estimate: 4459 fewer opioid prescriptions in 2017 if the first-3-appointment rate had held. Overall opioid prescribing 4.7% of appointments.",
 "evidence": [
  A("neprash_2019", "Methods > Study Population, 1st and 2nd paragraphs",
    "retained only appointments where a new painful diagnosis was recorded",
    "Claims and EHR data from athenahealth, a company providing billing, practice management and EHR services. Sample: 2017 outpatient office appointments with physicians in internal medicine, family practice or general practice recording a painful diagnosis (CDC chronic pain codes, grouped as back pain, headache, joint disease, other musculoskeletal conditions including fibromyalgia, and other pain syndromes); only new painful diagnoses (none in the same category in the prior 12 months); patients with no opioid prescription from any clinician in the data set in the past year; current cancer excluded.", src=NE),
  A("neprash_2019", "Results, 1st and 2nd paragraphs",
    "Our sample consisted of 678 319 appointments for 642 262 opioid-naive patients",
    "678 319 appointments for 642 262 opioid-naive patients (392 422, 61.1%, women) with painful conditions, seen by 5603 primary care physicians in 2017; patients older and more often on Medicare than a national sample. Overall, opioids were prescribed in 4.7% of appointments.", src=NE),
  A("neprash_2019", "Methods > Statistical Analysis, 1st paragraph",
    "With physician fixed effects, our estimates represent average within-physician estimates",
    "Multivariable linear probability models, controlling for patient characteristics (age, sex, primary insurer, pain category and status, chronic condition count), scheduled appointment duration and quarter-year; lateness models also adjusted for appointment start hour; physician fixed effects so that estimates are within-physician.", src=NE),
  A("neprash_2019", "Results > Appointment Timing and Opioid Prescribing, 1st paragraph; Table 2",
    "representing a 33% relative increase in opioid prescribing over the day",
    "Against the 1st to 3rd appointments, the 19th to 21st were 1.3 percentage points more likely to result in an opioid prescription (5.3%, 95% CI 5.1%-5.6%, against 4.0%, 3.9%-4.1%; P < .001), a 33% relative increase; robust to restricting to Medicare (Table 2: 4.43 against 5.94) or commercial insurance (3.10 against 4.20) and to 15-minute appointments, and to logistic regression. If the first 3 visits' rate had held all day, 4459 fewer opioid prescriptions in 2017 (an estimate from the adjusted rates).", src=NE),
  A("neprash_2019", "Results > Appointment Timing and Opioid Prescribing, 2nd paragraph; Table 3",
    "Controlling for appointment start hour, opioid prescribing increased as appointments started later",
    "Controlling for start hour, opioid prescribing rose from 4.4% (4.3%-4.6%) for appointments starting 0 to 9 minutes late to 5.2% (5.0%-5.4%) for those 60 minutes or more late (P < .001), a 17% relative increase; robust in the Medicare, commercial and 15-minute subsamples and in logistic regression (Table 3).", src=NE),
  A("neprash_2019", "Results > Appointment Timing and Other Ordering Behavior, 1st and 2nd paragraphs",
    "we did not observe a similar association between appointment timing and NSAID prescribing",
    "NSAIDs prescribed in 14.3% of appointments, with little change over the day (1st to 3rd 14.3% against 19th to 21st 14.6%; P = .12) or with lateness (14.3% against 14.4%; P = .52). Physical therapy referral in 6.8% of appointments, no significant change over the day (6.8% against 6.7%; P = .28) or with lateness (6.8% against 6.8%; P = .98). Initial antihypertensive and statin orders did not increase with appointment order or lateness.", src=NE),
  A("neprash_2019", "Discussion, 1st and 3rd paragraphs",
    "We are unable to confirm the exact mechanisms driving these findings",
    "The authors call the 1.3 percentage-point difference modest but similar in size to the 0.9% national fall in monthly initial opioid prescribing from 2012 to 2017, and relatively small against the wide variation across physicians, hospitals and regions. They cannot confirm the mechanism, not observing physicians' reasoning, but find the results consistent with physical or cognitive fatigue for effortful decisions such as declining opioid therapy, or rushed decision-making when running late.", role="qualifies", src=NE),
  A("neprash_2019", "Discussion > Limitations, 1st paragraph",
    "The results of this observational study should not be interpreted causally",
    "Limitations stated: observational, not to be interpreted causally; there could be unobserved reasons why patients more likely to receive opioids have later appointments, though lateness analyses controlling for hour gave similar results; a convenience sample of athenahealth clients may not generalise; care and prescriptions outside the system not seen, so some patients may not have been opioid-naive; pain severity and effectiveness of prior treatment not observed, so the clinical appropriateness of prescriptions could not be assessed.", role="qualifies", src=NE),
  A("neprash_2019", "Results, 2nd paragraph; Table 1",
    "seen during the first 6 appointments of the day were less likely to be female",
    "Patients in the first 6 appointments of the day were less likely to be female than those in the 13th to 21st (58.6% against 62.5%), less likely to have no chronic conditions (30.1% against 37.2%) and less likely to have a short appointment of 15 minutes or less (75.2% against 79.9%).", role="qualifies", src=NE),
  A("neprash_2019", "Methods > Outcomes and Patient Covariates, 1st paragraph",
    "we could not observe whether the prescription was filled",
    "Primary outcome: an opioid prescription ordered by the primary care physician and linked to the appointment; without pharmacy data, whether it was filled is unknown, so the outcome is the physician's intention for the patient to receive opioids.", role="qualifies", src=NE),
  A("neprash_2019", "Introduction, 3rd paragraph",
    "even short, self-limited prescriptions of opioids can play a substantial role",
    "Background, citing other studies: defaulting to an opioid prescription has clinical consequences, because even short, self-limited opioid prescriptions can play a substantial role in patients moving to long-term opioid use; an earlier study found inappropriate antibiotic prescribing rose over the workday.", src=NE),
 ],
 "grade": {
  "starting_level": "low",
  "domains": dom(
    risk_of_bias=(0, "Within-physician comparison with patient covariates, a same-hour lateness analysis and negative-control outcomes (NSAIDs, physical therapy, antihypertensives, statins); pain severity unmeasured, which the 'linked with' wording and the limits reflect."),
    inconsistency=(0, "Not rated: one study; consistent across insurance and appointment-length subsamples."),
    indirectness=(0, "Rated as worded: US primary care clients of one company, new pain, opioid orders rather than fills."),
    imprecision=(0, "Very large sample; intervals narrow."),
    publication_bias=(0, "Not assessed for a single study.")),
  "certainty": "low",
  "reasoning": "A cross-sectional observational study starts low and is not rated down: the within-doctor design, the same-hour lateness analysis and the flat comparison treatments make simple patient-mix explanations less likely, and the claim is worded as a link. It is not raised: the absolute change is small and pain severity was not measured. Rated as worded: later and late-running appointments are linked with modestly more opioid prescribing for new pain, not with more of other pain treatments. Status single-study."
 },
 "status": "single-study",
 "version": "0.1.0",
 "changelog": [{"version": "0.1.0", "date": D, "change": "Drafted by AI reader 1351 (v65 writer) from Neprash & Barnett (2019), read in full from the PMC full text; anchors ai-located."}],
 "verification": {"status": "draft", "drafted_by": "AI reader 1351 (v65 writer)", "drafted_on": D}
}

out = ROOT / "data/claims/_incoming/v65_w1351.json"
json.dump([c1, c2, c3], open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("wrote", out)
