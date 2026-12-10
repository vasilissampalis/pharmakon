# Writer 1147, batch h22: report (2026-12-10)

## Myth 1: "Are opioids the strongest painkillers?" (patch to `cl_opi_long_term_pain_relief`, 0.2.3 to 0.3.0)
- Rests on Chang et al. 2017 (`chang_2017b`), 6 new anchors (PDF pp. 1-6), plus the existing Krebs and Busse anchors. The question is widened from long-term
  pain to painkillers in general; the statement opens with the emergency trial (sudden arm or leg pain, one dose, 2 hours) and then goes on with the
  long-term evidence unchanged. Population, exposure, comparator, outcome, magnitude, plain and grade notes updated; certainty stays moderate.
- Leaves out: every study amount (the limit is given as "only one amount of each medicine tested"), side effects (not recorded by the trial).
- Paper disagreements: the flow Figure (PDF p. 4) gives the analysed numbers as 103, 103, 101, 104 by group, while Tables 1, 2 and 4 give 101, 104, 103, 103.
  The claim uses the tables (411 in all either way); the group labels in the Figure may be swapped. No effect on the results.
- Slim card `sc_chang_2017b`.

## Myth 2: "Did the crackdown on OxyContin push people to heroin?" (new `cl_opi_oxycontin_reformulation`, section 10)
- Rests on Cicero & Ellis 2015 (`cicero_2015`), 7 anchors (PDF pp. 1-6), one quote ("may have hastened this transition in some individuals").
  Leans on `cl_opi_painkillers_to_heroin` and `cl_opi_three_waves` by id, no repetition.
- Surprise led: few people stopped (5 of 153); a third switched, mostly to heroin by those who said which (26 of 37), mainly for price and availability;
  a third kept using OxyContin. Self-report throughout; not cause.
- Paper disagreements: the demographic Table (PDF p. 3) gives the survey n as 11,782 against 10,784 in the text and abstract (stated in the limits).
  The authors' "direct result" wording (PDF p. 5) is not adopted: they also say heroin kept rising independently. "11.0% increase in 2011" is given as printed:
  the paper does not say whether points or relative.
- Funding through fees from 14 pharmaceutical firms and the first author's advisory role are stated.
- Slim card `sc_cicero_2015`.

## Checks
Anchor check: 13 anchors, 0 to fix. Claims valid against the schema (patched claim also checked after a simulated apply). Patch dry-run clean. Cards pass
`check_card.py`. Build script kept: `data/verification/v65/h22/w1147_build.py`.

## Fix pass after checker 1150 (2026-12-10)
- All of checker 1150's corrections, line fixes and rate fixes are kept as the checker wrote them. Two new anchors in `patch_v65_w1147b.json` keep the facts the packets left out, on the pages where they appear: PDF p. 2 (double-blind; 2 EDs of Montefiore Medical Center) and PDF p. 3 (identical capsules, pharmacist masking). Recreational narcotic use is now marked as reported by patients.
- The authors' "alternative to opioids" conclusion was not in the claim text; nothing was removed for it.
- `cl_opi_oxycontin_reformulation`: the statement already gave the 153 as the denominator; no text change.
- Cards: one new card added on `prescription-opioids` for each answer (extra pain medicine, not significantly different; OxyContin kept being misused, some got past the barrier), so each answer again has two cards on every page in its `pages`.
