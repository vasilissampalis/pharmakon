#!/usr/bin/env python3
"""Writer 1455 (v65 h32): slim study cards for the five papers of myths 1-3."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[3]
D = "2026-12-18"
def ver(pmc): return {"status": "first-pass", "first_pass_by": "AI reader 1455 (v65 writer)", "first_pass_on": D, "source_read": f"PMC full text {pmc}"}
cards = {}
cards[("prescription-opioids", "lagisetty_2019")] = {
 "design": "cross-sectional",
 "design_detail": "Simulated-patient telephone audit ('secret shopper') of randomly selected Michigan primary care clinics, June to October 2018; callers randomized to Medicaid or private insurance (Lagisetty et al., JAMA Network Open 2019).",
 "can_establish": "How often clinic staff in Michigan in 2018 said a new patient on long-term opioids for pain would not be accepted, and which clinic features went with acceptance.",
 "cannot_establish": "What doctors would decide in person, what happened to real patients, or the picture outside Michigan.",
 "sample": {"n_total": 194, "recruitment": "667 clinics randomly drawn from a commercial database, stratified by size; 219 eligible; 194 completed the scripted call.",
            "inclusion_exclusion": "Clinics serving adults that accepted new patients with both Medicaid and private insurance and could be recontacted.",
            "selection_effects": "Many clinics excluded because the screening call could not be completed."},
 "exposure": {"measurement": "Scripted request for an appointment for an older woman taking long-term opioids for chronic pain.", "polysubstance": "Not applicable."},
 "comparison": {"controls": "Clinics compared by size, community health centre status, insurance arm, urban setting and opioid use disorder treatment.", "unmeasured_premorbid": "Not applicable (clinics, not patients)."},
 "outcomes": {"instruments": "Caller's record of the clinic's answer.", "operationalization": "Would not accept; willing to schedule; asked for more information.", "n_outcomes_tested": 1, "multiplicity_correction": "None reported."},
 "analysis": {"effect_sizes": "Not accepted 79/194 (40.7%); scheduled 81 (41.8%); more information 33 (17.0%). Acceptance OR: >3 vs 1 practitioner 2.99 (1.48-6.04); community health centre 3.10 (1.11-8.65); Medicaid 0.92 (0.52-1.64).", "preregistration": "none"},
 "interpretation_gap": {"results_show": "About four in ten eligible clinics said they would not take the patient on.", "claimed": "The authors suggest reduced access may lead to unintended consequences such as conversion to illicit substances (Conclusions), not measured.", "gap_assessment": "minor"},
 "replication": {"status": "not-attempted", "where_it_stands": "One state; an earlier North Carolina practitioner survey (cited) found 13%."},
 "funding": {"funder": "Not stated in the PMC text read.", "declared_conflicts": "Not stated in the PMC text read."},
 "what_would_settle_it": "Audits in several states, including what doctors decide at a first visit and what happens to patients turned away.",
 "risk_of_bias": {"instrument": "JBI-prevalence", "domains": [
   {"domain": "Sample frame appropriate", "judgment": "partial-yes", "note": "Commercial database last updated 2014."},
   {"domain": "Participants sampled appropriately", "judgment": "yes", "note": "Random selection stratified by size."},
   {"domain": "Adequate sample size", "judgment": "yes", "note": "Powered for 93 clinics per arm."},
   {"domain": "Valid methods for identifying the condition", "judgment": "partial-yes", "note": "Front-desk answers may not reflect prescribers."},
   {"domain": "Adequate response rate", "judgment": "partial-yes", "note": "219 of 667 eligible; 194 of 219 completed."}],
   "overall": "moderate", "reasoning": "A randomized, scripted audit; answers from staff on the telephone and many clinics excluded."},
 "key_findings": [
   {"finding": "79 of 194 clinics (40.7%) would not accept; 81 (41.8%) would schedule; 33 (17.0%) wanted more information.", "page": "PMC HTML", "locator": "Results, 1st paragraph"},
   {"finding": "Larger clinics and community health centres more likely to accept; no difference by insurance.", "page": "PMC HTML", "locator": "Results, 2nd paragraph; Table"}],
 "verification": ver("PMC6628590")}
cards[("cannabis", "bauer_2015")] = {
 "design": "modelling",
 "design_detail": "Remote sensing of cultivation sites on aerial imagery in four north-western California watersheds, with an assumed per-plant water use compared with gauge-based low-flow estimates (Bauer et al., PLoS One 2015; correction PLoS One 2015;10(9):e0137935 fixes equations, results unchanged).",
 "can_establish": "Estimated irrigation demand of visible cannabis cultivation as a share of streams' annual seven-day low flow in four watersheds.",
 "cannot_establish": "Measured withdrawals, measured harm to fish or amphibians, or the picture for regulated or indoor cultivation elsewhere.",
 "sample": {"n_total": 4, "recruitment": "Four watersheds chosen for widespread cultivation, sensitive aquatic species and gauge data.",
            "inclusion_exclusion": "Plants in areas served by municipal water excluded.", "selection_effects": "Watersheds chosen because cultivation was widespread."},
 "exposure": {"measurement": "Plant counts and greenhouse areas from aerial images, times an assumed daily water use per plant.", "polysubstance": "Not applicable."},
 "comparison": {"controls": "Gauge-based annual seven-day low flows (minimum to maximum years).", "unmeasured_premorbid": "Not applicable."},
 "outcomes": {"instruments": "USGS gauges and regression estimates for ungauged streams.", "operationalization": "Demand as percent of annual seven-day low flow.", "n_outcomes_tested": 1, "multiplicity_correction": "Not applicable."},
 "analysis": {"effect_sizes": "Demand 2-23% (Upper Redwood Creek), 34-165% (Redwood Creek South), 36-173% (Salmon Creek), 17% to >100% (Outlet Creek) of the seven-day low flow.", "preregistration": "none"},
 "interpretation_gap": {"results_show": "Estimated demand is a large share of, or exceeds, dry-season flow in three of four watersheds.", "claimed": "Abstract: diminished streamflow is likely to have lethal or sub-lethal effects on listed salmon and steelhead and amphibians, an inference not measured.", "gap_assessment": "minor"},
 "replication": {"status": "not-attempted", "where_it_stands": "One modelling study of four watersheds."},
 "funding": {"funder": "Not stated in the PMC text read.", "declared_conflicts": "Not stated in the PMC text read."},
 "what_would_settle_it": "Measured diversions and stream flows and fish counts below grow sites through dry seasons.",
 "risk_of_bias": {"instrument": "none-applicable", "domains": [
   {"domain": "Inputs and assumptions", "judgment": "high", "note": "Water use per plant uncertain (published range 3.8 to 56.8 liters a day); all demand assumed from surface water."},
   {"domain": "Exposure measurement", "judgment": "some-concerns", "note": "Plant counts likely minimum values."}],
   "overall": "high", "reasoning": "A transparent estimate whose results rest on assumptions the authors name."},
 "key_findings": [
   {"finding": "About 23,000 to 32,000 plants per watershed.", "page": "PMC HTML", "locator": "Results, 1st paragraph"},
   {"finding": "Demand as a share of the annual seven-day low flow: 2-23%, 34-165%, 36-173%, 17% to >100%.", "page": "PMC HTML", "locator": "Results, 3rd paragraph; Table 4"}],
 "verification": ver("PMC4364984")}
cards[("cannabis", "gabriel_2015")] = {
 "design": "case-series",
 "design_detail": "Necropsy, histology, toxicology and molecular study of fishers found dead in two California populations, 2007-2014, mostly radio-collared (Gabriel et al., PLoS One 2015).",
 "can_establish": "Causes of death among fishers found dead in these populations, and how often poisoning occurred.",
 "cannot_establish": "That the poisons came from a particular grow site, or effects on whole populations.",
 "sample": {"n_total": 167, "recruitment": "Carcasses from three long-term fisher projects, plus opportunistic finds.",
            "inclusion_exclusion": "Cause-of-death shares from 129 collared fishers with a determined cause.", "selection_effects": "Collared animals found by telemetry; some carcasses too decomposed."},
 "exposure": {"measurement": "Toxicology of liver and other tissues; grow sites and toxicants within home ranges.", "polysubstance": "Exposure to several anticoagulant rodenticides common."},
 "comparison": {"controls": "Other causes of death in the same animals.", "unmeasured_premorbid": "Not applicable."},
 "outcomes": {"instruments": "Necropsy by veterinary pathologists, toxicology, forensic DNA.", "operationalization": "Predation, natural disease, poisoning, vehicle, human-caused, unknown.", "n_outcomes_tested": 1, "multiplicity_correction": "Model selection by AICc."},
 "analysis": {"effect_sizes": "Poisoning 10% (13 of 129); yearly toxicosis incidence 5.6% (2007-2011) vs 18.7% (2012-2014); OR 2.75 (1.25-6.07) per extra anticoagulant type, poisoning vs disease.", "preregistration": "none"},
 "interpretation_gap": {"results_show": "One in ten collared fishers with a known cause died of poisoning; all poisoned fishers had trespass grows in their home ranges.", "claimed": "Abstract: a 57% increase in mortality from pesticides in the past three years; the Discussion's own figures (5.6% to 18.7% a year) do not match that number.", "gap_assessment": "minor"},
 "replication": {"status": "not-attempted", "where_it_stands": "Extends the team's 2012 report of rodenticide deaths."},
 "funding": {"funder": "Not stated in the PMC text read.", "declared_conflicts": "Not stated in the PMC text read."},
 "what_would_settle_it": "Tracing poisons in dead fishers to specific grow sites, and population trends where sites are cleaned up.",
 "risk_of_bias": {"instrument": "JBI-prevalence", "domains": [
   {"domain": "Participants sampled appropriately", "judgment": "partial-yes", "note": "Collared animals; recovery depends on telemetry."},
   {"domain": "Valid methods for identifying the condition", "judgment": "yes", "note": "Full necropsy and toxicology."},
   {"domain": "Adequate sample size", "judgment": "partial-yes", "note": "13 poisoning deaths."}],
   "overall": "moderate", "reasoning": "Careful necropsies; small numbers of poisoning deaths and a link to grows by place only."},
 "key_findings": [
   {"finding": "Of 129 collared fishers with known cause: predation 70%, disease 16%, poisoning 10%.", "page": "PMC HTML", "locator": "Results > Necropsy-determined causes of mortality, 1st paragraph"},
   {"finding": "All 13 poisoned fishers had trespass cannabis grows and toxicants in their home ranges; 11 by anticoagulant rodenticides.", "page": "PMC HTML", "locator": "Results > Poisoning, 1st paragraph"}],
 "verification": ver("PMC4633177")}
cards[("alcohol", "kypri_2011")] = {
 "design": "registry",
 "design_detail": "Non-equivalent control group design with before and after police-recorded assault counts, Newcastle city centre against Hamilton, 2001-2009 (Kypri et al., Addiction 2011).",
 "can_establish": "The change in night-time assaults in the city centre after earlier pub closing with a lockout and service rules, relative to a comparison area.",
 "cannot_establish": "The effect of the closing time alone, apart from the lockout and other rules, or results in other cities.",
 "sample": {"n_total": 14, "recruitment": "The 14 city-centre pubs placed under the restriction; police-recorded assault incidents 10 p.m. to 6 a.m.",
            "inclusion_exclusion": "Non-domestic assaults in the city centre and Hamilton postcodes.", "selection_effects": "One comparison area; its patrons were older."},
 "exposure": {"measurement": "Closing moved from 5 a.m. to 3 a.m., then 3.30 a.m., with lockout and service conditions.", "polysubstance": "Not applicable."},
 "comparison": {"controls": "Hamilton, a nearby entertainment area without the restriction; secular trend and season.", "unmeasured_premorbid": "Policing levels not measured."},
 "outcomes": {"instruments": "NSW police records.", "operationalization": "Assault incidents per quarter.", "n_outcomes_tested": 3, "multiplicity_correction": "None."},
 "analysis": {"effect_sizes": "City centre 99.0 to 67.7 per quarter (IRR 0.66, 0.55-0.80); relative 37% (IRR 0.63, 0.49-0.81; abstract 0.47-0.81); 3-6 a.m. IRR 0.33.", "preregistration": "none"},
 "interpretation_gap": {"results_show": "A relative fall of about a third in night-time assaults after the package of restrictions.", "claimed": "Abstract: the closing-time restriction produced the reduction, though the restriction came with a lockout and other rules (Discussion, 12th paragraph).", "gap_assessment": "minor"},
 "replication": {"status": "partially-replicated", "where_it_stands": "Consistent with an 18-city Norwegian study (Rossow & Norström, 2012)."},
 "funding": {"funder": "National Health and Medical Research Council fellowship for the first author.", "declared_conflicts": "None declared."},
 "what_would_settle_it": "Several cities with planned evaluations separating closing time from lockouts and service rules.",
 "risk_of_bias": {"instrument": "ROBINS-I", "domains": [
   {"domain": "Confounding", "judgment": "serious", "note": "One control area; co-interventions; voluntary adoption in Hamilton."},
   {"domain": "Measurement of outcomes", "judgment": "moderate", "note": "Police records; reporting by pub staff checked."}],
   "overall": "serious", "reasoning": "A controlled before-and-after study with a single comparison area and bundled interventions."},
 "key_findings": [
   {"finding": "Relative reduction of 37% in night-time assaults, about 33 per quarter.", "page": "PMC HTML", "locator": "Results > Test of primary hypothesis, 1st paragraph; Table 2"},
   {"finding": "Share of assaults after 3 a.m. fell from 27% to 12%; no displacement to Hamilton.", "page": "PMC HTML", "locator": "Results > Test of secondary hypothesis, 1st paragraph"}],
 "verification": ver("PMC3041930")}
cards[("alcohol", "rossow_2012")] = {
 "design": "registry",
 "design_detail": "Pooled time-series of police-recorded assaults in 18 Norwegian cities that changed on-premise closing hours by 2 hours or less, 2000-2010, with fixed effects, ARIMA and change models (Rossow & Norström, Addiction 2012).",
 "can_establish": "The association between an hour more or less of bar opening and city-centre weekend night assaults.",
 "cannot_establish": "Mechanisms (intoxication, crowding), effects outside Norway or beyond 3 a.m.",
 "sample": {"n_total": 18, "recruitment": "The 31 largest Norwegian cities, 13 excluded.", "inclusion_exclusion": "Cities with a change in closing hours and reliable data.", "selection_effects": "Six cities without change and others with poor data excluded."},
 "exposure": {"measurement": "Latest permitted on-premise trading hour, 1 a.m. to 3 a.m., some interpolated values.", "polysubstance": "Not applicable."},
 "comparison": {"controls": "Each city's own earlier and later periods; assaults outside the centre as control.", "unmeasured_premorbid": "Not applicable."},
 "outcomes": {"instruments": "Norwegian Police Directorate records.", "operationalization": "Assaults per 100 000 inhabitants per quarter, city centre, 10 p.m. to 5 a.m., weekends.", "n_outcomes_tested": 1, "multiplicity_correction": "Not applicable."},
 "analysis": {"effect_sizes": "4.8 per 100 000 per quarter per hour (2.60-6.99), 16% (9-24%); ARIMA 22%, change model 13%.", "preregistration": "none"},
 "interpretation_gap": {"results_show": "Each extra hour went with about 16% more assaults; extensions and restrictions alike.", "claimed": "Abstract conclusion speaks of association; Discussion recommends restrictions as a policy.", "gap_assessment": "none"},
 "replication": {"status": "partially-replicated", "where_it_stands": "Consistent with Kypri et al. (2011) in Newcastle, Australia."},
 "funding": {"funder": "Norwegian Institute for Alcohol and Drug Research; Swedish Council for Working Life and Social Research.", "declared_conflicts": "No connections with alcohol or related industries."},
 "what_would_settle_it": "Similar pooled analyses elsewhere with emergency-room data and patron intoxication.",
 "risk_of_bias": {"instrument": "ROBINS-I", "domains": [
   {"domain": "Confounding", "judgment": "moderate", "note": "City fixed effects and peripheral assaults as control; informants reported no other licensing changes."},
   {"domain": "Measurement of interventions", "judgment": "moderate", "note": "Some interpolated closing hours."}],
   "overall": "moderate", "reasoning": "Many natural experiments with controls and three methods; observational."},
 "key_findings": [
   {"finding": "Each 1-hour extension associated with 4.8 more assaults per 100 000 per quarter, about 16%.", "page": "PMC HTML", "locator": "Results, 2nd paragraph; Table 3"},
   {"finding": "Extensions and restrictions of similar size, in opposite directions.", "page": "PMC HTML", "locator": "Results, 3rd paragraph; Table 4"}],
 "verification": ver("PMC3380552")}
for (sub, ref), c in cards.items():
    card = {"id": "sc_" + ref, "substance": sub, "reference": ref}
    card.update(c)
    d = ROOT / "data/study-cards/_incoming" / sub
    d.mkdir(parents=True, exist_ok=True)
    (d / f"sc_{ref}.json").write_text(json.dumps(card, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(d / f"sc_{ref}.json")
