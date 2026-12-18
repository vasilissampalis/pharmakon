# Writer 1653, batch h36: report

## Myth 1, new answer `cl_mph_brain_disease` (methylphenidate, section 12, m-stimulants, page methylphenidate)
Rests on park_2025 (PMC12438567), a systematic review and meta-analysis of 33 randomised trials (1,369 people) in brain injury, stroke,
Parkinson's, Alzheimer's, other dementias and multiple sclerosis; 13 anchors. Small gains in attention (brain injury only), daily activities,
apathy (Alzheimer's) and depression; no change in consciousness, global cognition, executive function, fatigue, quality of life. The harms
stay: pulse rise, mild side effects, and from Table 1, stopping for delusions, hallucinations and irregular heartbeat in one Alzheimer's
trial, more falls in another. Grade: high, down for risk of bias, inconsistency and publication bias, so very low; status mixed.
No existing answer covers methylphenidate in brain disease.
- Paper against itself: the Fugl-Meyer effect is called an SMD in the Results text and an MD in Table 2 and the Discussion (both noted in the
  statement); attention I² 82.89% in the text, 82.80% in Table 2. The highlights say the "overall safety profile is favorable" while Table 1
  records stopping for adverse events and more falls; the answer keeps both.
- Pages: only `methylphenidate`. notes.md also proposed `amphetamine`, but the paper is on methylphenidate alone, so a card there could
  not name its drug.

## Myth 2, patch `patch_v65_w1653.json` to `cl_mdma_social_functioning` (dry run clean)
Adds wunderli_2018 (PMC5888715) with 11 anchors: better cognitive empathy (d .62) and fairer money-game play in 38 people who mainly used
MDMA against 56 who never had; no difference in emotional empathy; within the MDMA group, more hair MDMA went with lower cognitive empathy.
Also kept: more ADHD symptoms, impulsivity and novelty seeking in the MDMA group. Plain is rewritten; status goes from single-study to
mixed; certainty stays very low; bump minor. The lines entry replaces the old one in full. It keeps pages mdma, lsd and mescaline,
now with two cards each (the mdma cards are on the Zurich study).
- Paper against itself: the abstract gives β -.34, t -2.12; the Results give β -.324, t -2.13 (both stated).

## Checks
Anchor check: 13 + 11 anchors, 0 to fix. Schema: the claim and the patched claim are valid. Both cards pass `check_card.py`. The word
counts were checked by the script. Generators are in `scripts/editor/w1653/`.
