# v65 writer 1022, batch h06 (7 December 2026)

## Myth 1: leaving prison (binswanger_2007)

**Patch** `cl_gen_release_deaths` (0.5.2 to 0.6.0), 8 anchors, pp. 158–164. Patched, not new: this Washington cohort
is already inside both meta-analyses, so not independent. It adds the comparison with other residents (3.5 times
overall, 12.7 times in weeks 0–2, overdose 129 times), overdose as leading cause (27 of 38 early deaths) and the drugs
named (cocaine first). Rating and status unchanged; page `cocaine` added. Table 3 gives 56 cardiovascular and 54
homicide deaths against 57 and 55 in Table 2; two intervals in Table 3 are misprinted. The site's current question
("Does prison help people get off drugs?") is replaced by the task's.

## Myth 2: legal weed and crime (dragone_2019, accepted manuscript, PDF pages)

**New** `cl_can_legal_crime_washington` (section 10, is-associated-with, very low, 10 anchors). Not a patch:
`cl_can_border_crime` is medical laws at the Mexican border. The abstract says rapes and property crimes fell; in the
baseline table burglary is not significant and the conclusion says thefts drive the property effect. Rapes lose
significance in the latitude-longitude model, thefts on the log scale: both stated.

## Myth 3: mephedrone (winstock_2011)

**New** `cl_cath_mephedrone_effects` (section 5, describes, very low, 9 anchors). The lead said online survey; the
paper is a phone interview of 100 people drawn from it, with urine tests in 14. It does not compare the high or
comedown with other stimulants; only its introduction cites the earlier survey's "better high" than cocaine, marked
second-hand. The abstract lists insomnia as acute; Table 1 has it as an after-effect. 29 of 98 printed as 29.5%.

Slim cards: sc_binswanger_2007, sc_dragone_2019, sc_winstock_2011. No retractions or corrections seen.

## Fix pass after checker 1026

- Not-found, kept (page pictures at 150 dpi confirm): binswanger_2007 p. 163, Table 3: row "Overdose*", columns overall / within 2 weeks / more than 2 weeks: 103, 181 (149–219) / 27, 1840 (1213–2677) / 76, 137 (109–171); row "All causes" 405, 729 (661–803) in the last column; Other opioids 13, Alcohol 20, Antidepressants (tricyclic or tetracyclic) 13 in the overall column. dragone_2019 PDF p. 17, Table 5, row β̂: rape −2.88** (0.92), robbery −2.25* (0.83), property −112.12* (41.55), burglary −25.46* (10.44), theft −88.50* (33.44); row N: 95 in every column.
- cl_gen_release_deaths: no text follows from the corrections (the lines changes need none), so no patch_v65_w1022b.
- Dragone: ordinary drinking now "marginally significant" in statement and magnitude; police-effort and legal-seller suggestions back as a NEW anchor (PDF p. 20); "not studied" and "did not test" reworded to "cannot separate".
- Winstock: piperazine sentence no longer says nobody reported them; plain opens with the new question.
- Cards: cocaine and synthetic-cathinones each get one replacement card.
