# Writer 1105, batch h16: report (2026-12-10)

**cl_alc_metronidazole** (new, section 6): Williams & Woodcock 2000 (case-report review: 8 patients, each with another possible cause; second-hand early trials and in-vitro work) and Visapää 2002 (12 healthy men, double-blind, placebo; no acetaldehyde rise, no signs, all symptom scores zero). Allocation is not described, so the grade starts low; very low. Metronidazole only. Both authors' cautions are kept, and the line is "ask the doctor or pharmacist who prescribed it". The manufacturer's 48-hour advice was left out (it is timing advice). No existing answer found in `data/claims` (grep: metronidazole, antibiotic, disulfiram).

**cl_alc_hangover_age** (new, section 5): Tolstrup 2014. The task lead says the age pattern was reported "with and without accounting for how much people drank on the occasion". The paper recorded no amount per binge. It adjusted for usual weekly intake and binge frequency, does not show unadjusted figures, and says it cannot address a given amount (p. 469). Written as the paper has it. pback1 is a copyright notice and was not cited.

**cl_opi_overdose_time_to_help** (new, section 6): Darke & Duflou 2016 (6MAM in 43% of 145 deaths; more than half survived past 20–30 min) and Sporer 1999 (second-hand: 1–3 h, citing Zador et al. 1996; witness surveys, Darke et al. 1996). The editor should check that Zador 1996 really prints "1 to 3 hours": the existing anchors for cl_opi_deaths_heroin_alone cite 14% instant deaths from that series. Neither paper looks at fentanyl separately, so the answer has the heroin page only. Not repeated here: other drugs, who was present (cl_opi_deaths_heroin_alone) and naloxone (cl_fent_naloxone_works). Sporer's naloxone and treatment sections were not used (emergency guidance is the senior author's).

**Patch cl_opi_deaths_heroin_alone** (minor): adds Darke 2016's 2013–14 other-drug findings (77% other CNS depressants; alcohol 37%; sedative-hypnotics 59%). The limit on historical series is narrowed to match. Its old card "Heroin overdose deaths are almost always instant" (v0.6.0) could move to the new answer.

**Where the pages disagree** (Darke 2016): Table 1 gives public place 25% (39); the text gives 25% (n = 36), which matches the two columns (21 + 15). Abstract M3G 0.05 against Table 1's 0.15. Series end 12 December (abstract) against 31 December (Methods). The CIs for M3G and M6G are swapped in the text. The PDF is an early-view copy paginated 1–7; it is cited by issue pages 1607–1613, as prep.json says.

No paper added nothing.
