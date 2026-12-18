# Writer 1408, batch h31: report

Three new answers (no existing answer covered them; `cl_opi_after_surgery` is about later misuse codes, `cl_gen_compulsory_treatment` excludes treatment offered as an alternative to punishment, so neither is repeated or patched).

- `cl_opi_leftover_after_surgery` (prescription-opioids, section 10, describes; m-opioids; page prescription-opioids): bicket_2017, PMC author manuscript, 8 anchors. Six small US studies, 810 patients: 67% to 92% with unused opioids, 42% to 71% of pills unused, mostly because pain was controlled; 73% to 77% stored unlocked, 4% to 9% FDA-recommended disposal. The misuse link is the authors' reading from a survey they cite (54% from friend or relative, second-hand). Very low (low, minus 1 risk of bias); replicated.
- `cl_alc_industry_school_lessons` (alcohol, section 11, describes; m-policy; page alcohol): vanschalkwyk_2022, 11 anchors. Discourse analysis of three industry-funded UK programmes: causes put in peer pressure and choices, advertising only as an optional home task, price and availability left out, alcohol normalised, cancer and pregnancy harms presented selectively (differences between programmes kept). Very low; single-study.
- `cl_can_legal_pressure_treatment` (cannabis, section 12, is-associated-with; m-addiction; page cannabis): copeland_2007, 12 anchors. Texas records, 27,198 adults: completion 42% vs 34%, no cannabis at 90 days 84% vs 77%, unadjusted; groups differed greatly; rule-violation discharges 21% vs 17%. Very low; single-study.

## Where leads or abstracts and the pages differ
- notes.md calls the copeland comparison group people who "came by themselves": only 20% self-referred; 26% came through social or protective services (Results, admission, 2nd paragraph). The answer says so.
- copeland: between-group outcome figures are unadjusted chi-square tests; the regression models are within each group (Tables 2, 3). Abstinence in the last month of treatment was slightly lower under legal pressure (71% vs 75%), not in the abstract. Discussion, 3rd paragraph, says "that study" where it means this one (a wording slip).
- bicket abstract says a majority stopped because pain was controlled; reasons were reported for three procedure types only. Tables and figures are not in the PMC manuscript: only text ranges used.

Checks: anchor check 31 anchors, 0 to fix; claims schema-valid; three slim cards pass check_card.py.

## Fix pass after checker 1418 (2026-12-18)
- Opioids: FDA methods dropped; storage and disposal worded as self-reported in two (storage) and five (disposal) studies, in statement, plain, magnitude, how lines and card.
- Alcohol: brand game now "learn brand names"; price and availability left out "as causes"; advertising "the only reference they identified". New anchors (ai-located): Methods > (3) Drinkaware for education, 1st paragraph (Drinkaware described as industry-funded); Discourse of self-control and personal responsibility, 4th paragraph (all three organisations place the problem in young people). "The family, poor coping" removed.
- Cannabis: "lighter treatment" now "more outpatient, less residential care"; earlier-research sentence and "legal status not a predictor" removed; models described as fitted within each group. Weak rule-violation card replaced: those without legal pressure started with more problems (true).
- Anchor check 2 new anchors, 0 to fix; schema ok; validate.py shows no failure in these files (its hard failures are other answers').
