# Writer 1059, batch h10 (8 December 2026)

## Myth 1: "Do study drugs make healthy people smarter?"
New answer `cl_mph_modafinil_enhancement` (methylphenidate, section 5), not a patch of `cl_amph_smart_drugs`, which
covers single doses in rested adults and cannot hold Repantis's modafinil arm, sleep deprivation, repeated doses or
self-monitoring. Anchors all `repantis_2010`. Card `sc_repantis_2010`.

Pages against abstract: the abstract reports an improvement of memory for methylphenidate; the Discussion
(pp. 203-204) finds no consistent evidence of enhancement and calls the evidence insufficient either way. Both stand
together. The abstract says modafinil improves attention in rested people; the Results (p. 203) give one significant
figure, plus a negative wakefulness effect the Discussion declares invalid as it came from one trial.

## Myth 2: "Can ecstasy kill you by overheating?"
Patch to `cl_mdma_overheating` (`hall_2006b` pp. 678-681, `parrott_2006` pp. 150, 157). Both narrative reviews, every
figure second-hand; status stays mixed, as Parrott's two field studies of clubbers disagree. Cards `sc_hall_2006b`,
`sc_parrott_2006`. Not used: Hall's clinical management (treatment); Parrott's p. 158 survey (self-reported memory).
No retraction notice on any page read.

## Fix pass (checker 1065)
Repeated-dose counts corrected (four methylphenidate trials; 17 of 28 modafinil sleep-loss trials) through statement,
plain, indirectness note and card; "people who died" became "serious effects"; the hot, crowded place is no longer
the hospital cases' shared pattern; the table's reasons carry no measured contribution; one methylphenidate card
added for two per page.

Restored anchors, for the whole-page re-check: `repantis_2010` p. 189 (quality, extraction, analysis), pp. 189-190
(search yield), pp. 203-204 (Discussion verdict, baseline limits), p. 204 (reviewers' conclusion); `parrott_2006`
p. 157 (rats are not people; the human expectation is a prediction).

Disagreement: the reviewers' conclusion on methylphenidate stands on p. 204, not p. 205 as my first anchor had it.

## Checks
Anchor check clean in both passes (14, then 5). Claims schema-valid, patches applied (both 0.3.0), cards pass
`check_card.py`.
