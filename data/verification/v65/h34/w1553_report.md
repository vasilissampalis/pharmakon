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
