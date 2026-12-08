# Writer 1059, batch h10 (8 December 2026)

## Myth 1: "Do study drugs make healthy people smarter?"
New answer `cl_mph_modafinil_enhancement` (methylphenidate, section 5), not a patch of `cl_amph_smart_drugs`: that
answer covers single doses of amphetamine or methylphenidate in rested adults, and cannot hold Repantis's modafinil
arm, its sleep-deprivation and repeated-dose results or its self-monitoring findings. The new answer leans on it and
repeats none of it. Eight anchors, all `repantis_2010`, pp. 188-190, 196, 202-205. Card `sc_repantis_2010`.

Where the pages differ from the abstract: the abstract reports an improvement of memory for methylphenidate, while
the Discussion (p. 204) calls the evidence insufficient for or against any effect of the drug in healthy people; the
figure and that verdict stand together. The abstract says modafinil improves attention in rested people; the Results
(p. 203) give one significant figure, at the later of two testing points, and a significant negative wakefulness
effect that the Discussion declares not valid as it came from one trial: reported with that retraction beside it.

## Myth 2: "Can ecstasy kill you by overheating?"
Patch to `cl_mdma_overheating`, minor bump, six anchors (`hall_2006b` pp. 678-681, `parrott_2006` pp. 150, 157);
statement, plain, magnitude, indirectness note, reasoning and flag note followed through. Both are narrative reviews
and every figure is marked second-hand. Status stays mixed: Parrott's two field studies of clubbers disagree. Cards
`sc_hall_2006b`, `sc_parrott_2006`.

Not used: Hall's clinical-management section and its dantrolene case counts (p. 681, p. 683) are treatment, not risk,
and the site gives no such guidance; Parrott's survey of 205 volunteers (p. 158) is about self-reported memory, not
overheating. No retraction or correction notice appears on any page read. No filter stopped a step.

## Checks
`v65_anchorcheck.py`: 14 anchors, 0 to fix on the first run. Claim valid against the schema; patch dry-run clean;
three cards pass `check_card.py`.
