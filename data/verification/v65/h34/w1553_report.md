# Writer 1553, batch h34: report (2026-12-18)

Three new answers in `data/claims/_incoming/v65_w1553.json` (36 anchors, all PMC HTML; anchor check clean; schema valid), lines and
14 cards in `w1553_simple.json`, four slim cards (`sc_barbosa_2018`, `sc_zupan_2017`, `sc_pechey_2016`, `sc_brunson_2023`; check_card ok).
Built by `w1553_make.py`. No patch: no existing answer covers these myths (cl_aya_addiction is leaned on, not repeated).

- **cl_aya_church_alcohol_tobacco** (dmt-ayahuasca, section 10; m-psychedelics; pages dmt-ayahuasca, alcohol, nicotine): barbosa_2018,
  12 anchors. Very low, single study. Surprise: more lifetime use, far fewer current disorders than 2005 national norms; within-church
  dose-like links. Limits kept: volunteers who stayed, church helped recruit, crude comparison with older norms, rules and support not
  separable from the brew, authors' causal reading against their own caveat, no harms asked.
  Paper disagreements: Methods give the norms' age bands as 18-25/26-34/over 34, tables 18-24/25-34/35+; the text says every lifetime
  difference but tobacco 18-24 had p < 0.001, Table 3 gives p 0.029 for alcohol 18-24 (members lower; table followed); Table 4 prints "0,5".
- **cl_alc_wine_glass_size** (alcohol, section 10; m-everyday; page alcohol): pechey_2016 (8 anchors) and zupan_2017 (6). Very low,
  single study. +9.4% wine sold with larger glasses, same pours; smaller glasses inconclusive; sevenfold growth of glasses (6.8 by
  editors' calculation). The replication "in one of two additional bars" is second-hand, not read. The papers share two authors.
- **cl_opi_ambulance_race_pain** (prescription-opioids, section 12; m-opioids; pages prescription-opioids, ketamine, general):
  brunson_2023, 10 anchors. Very low, single study. AOR 0.53 stated as odds; the paper's "about half as likely" is noted as odds
  (editors' note, no recalculation). 63.2% of high-pain patients got neither drug. Limits: missing race 15.6% (4.1-48.7% by region),
  race possibly crew-judged, no insurance, patients' refusals unseen. Ketamine's 100 mg cut-off appears only in an anchor (study
  definition), not in the statement or lines. Funding is not stated in the PMC text.

No automatic filter stopped any step.

## Fix pass after checker 1563 (2026-12-18; `w1553_fix.py`, applied once to the checked file)
- Ayahuasca (0.1.2): the church's part in the study is now its Scientific Commission's authorization and logistic support (checked
  anchor 1), and the recruitment help is dropped. The authors' causal reading follows corrected anchor 10, without the quotation.
  Removed nicotine card replaced: tobacco problems were rarer still in members of more than 3 years.
- Wine (0.2.1): ISRCTN registration and "no competing interests" dropped; "bowl" dropped; the plain says fortnights, not weeks.
  New anchor (ai-located), pechey_2016, Methods > Design, 1st to 9th paragraphs: the eight two-week periods in a fixed order.
- Ambulance (0.1.2): the lead now says "much lower odds of being given", and that half the odds is not half the chance (also in the plain).
  "American Indian and Alaska Native" is used throughout. The bias-toward-the-null limit is dropped. The plain now says "about 6 in 10 of
  people with pain 7 to 10", not "nearly 2 in 3". Removed ketamine card replaced: Black patients were not the only group with lower odds.
- Checks: the anchor check found 0 to fix and the schema is valid. validate.py has 13 hard failures, all from cl_ghb_alcohol_medicine /
  sc_guiraud_2022 (another writer's patch), none from my files.
