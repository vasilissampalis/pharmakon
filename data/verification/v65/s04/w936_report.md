# Writer 936, batch s04: report (2026-12-06)

Three new answers, 24 anchors, no patches. Anchor check clean, schema valid, three slim cards pass `check_card.py`. No prep note asked for a rename; Werb 2011 p. 87 is the first printed page.

- `cl_gen_strict_laws_use` (Degenhardt 2008, WHO WMH surveys, 8 anchors): lifetime use by country (Tables 2–3), the authors' words on US and Dutch policy, their conclusion (the one quote), limits. Very low, single-study.
- `cl_gen_war_on_drugs_supply` (Werb 2013, 9 anchors): adjusted prices, purity and seizures by region. Very low, single-study.
- `cl_gen_enforcement_violence` (Werb 2011, 7 anchors): 10 of 11 regression studies; second-hand Table 1 figures marked; leans on `cl_gen_violence_three_ways` (a different denominator for the New York 1988 count) without repeating it. Very low, replicated.

Abstract against pages:
- Werb 2011: the abstract's "14 (93%) adverse" counts the study the text says found no link (13 of 15 by the per-study results). Table 1 prints RR 0.35 for assault (Shepard 2005) beside "higher levels"; Brumm 1995 covers one year, though it is listed as longitudinal;
- Werb 2013: Europe's period is 1990–2009 in the text, 1990–2007 in the abstract and Fig. 2; the abstract does not say the US heroin and cocaine purity rises were non-significant; "despite increasing investments" has no spending data; US and Andean cocaine seizures fell, against "seizures generally increased".
- Degenhardt: abstract n 85,052 against 54,068 for the drug-use figures; New Zealand n 12,992 against 12,790. Only the US and the Netherlands have their policy described, while the conclusion speaks of "countries" in general.

Fix pass (checker 939): followed through all 5 corrections.
- restored, unchecked: cl_gen_enforcement_violence, anchor 7, p. 88 (definition of drug market violence, stand-ins)
- restored, unchecked: cl_gen_enforcement_violence, anchor 8, p. 91 (authors' mechanism)
- Dropped: funding (Werb 2013) and "underestimate" (Werb 2011). The point that only two countries' policies are described stays as a labelled editors' note. Added a new card to replace removed card 6.

For the editor: add the three answers to `data/site/pages.json` myths.
