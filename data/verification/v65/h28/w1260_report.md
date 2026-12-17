# Writer 1260, h28 report (2026-12-18)

All three answers are new; no answer on file covers the same thing (`cl_caf_periop_tablets` is about withdrawal headache).

- **cl_mdma_social_functioning** (mdma, section 9, m-stimulants; pages mdma, lsd, mescaline): jones_2023, 11 anchors, very low, single-study. Also gives LSD's result in the other direction (1.13, 1.11). The harms the authors list come from other studies and are labelled second-hand.
- **cl_caf_after_surgery** (caffeine, section 12, m-everyday): eamudomkarn_2018, 14 anchors, low (randomized; rated down for no blinding and few, small trials), replicated. "No adverse events reported" is not stated as "safe", although the abstract says "safe". After caesareans the first bowel movement did not come significantly sooner. One trial was not in a peer-reviewed journal.
- **cl_gen_overdose_at_work** (general, section 10, m-opioids; pages general, heroin, prescription-opioids): tiesman_2019, 7 anchors, low, single-study.

**tiesman_2019's text in PMC is the authors' manuscript (2011–2015: 543 deaths).** The published version's figures (2011–2016: 760 deaths, 0.9 per million, a 24% rise a year, heroin in 17%) are now anchored at PubMed's abstract (anchor 7, fix pass) in a sentence of their own. v65_anchorcheck cannot read PubMed: I checked the locate words (exact) and every number by hand against the abstract, saved at `/home/claude/v65-scratch/h28/pubmed/tiesman_2019/abstract.txt`.

The manuscript disagrees with itself in two places:
- It says "nearly 50%" of deaths were in three industries, but its own counts give 43% (editors' calculation). Not used.
- Its drug-category percentages (320, 45%) are not shares of the 543 deaths. Not used.

Fix pass (checker 1270): statement 'the highest numbers of deaths'; coffee plain: half the trials after caesareans, more than 15 hours, no side effects reported. Checks: the anchor check (32 anchors, 0 to fix; the new PubMed anchor checked by hand), the schema (valid), and check_card on 3 slim cards (all pass). No patches.
