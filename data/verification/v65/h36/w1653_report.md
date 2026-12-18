# Writer 1653, batch h36: report

## Myth 1: new answer `cl_mph_brain_disease` (section 12, m-stimulants, page methylphenidate)
Source: park_2025 (PMC12438567), 13 anchors. It is a meta-analysis of 33 randomised trials with 1,369 people who had brain injury, stroke,
Parkinson's, Alzheimer's, other dementias or MS. Gains were small: attention (in brain injury only), daily activities, apathy (in Alzheimer's)
and mood. Thinking overall, fatigue and quality of life did not change. Harms are kept: a rise in pulse, mild side effects, and from Table 1,
people stopping for hallucinations or an irregular heartbeat in one trial and more falls in another. Rated very low; status mixed. No
existing answer covers this question.
- Where the paper disagrees with itself: Fugl-Meyer is called an SMD in the text but an MD in Table 2. The attention I² is 82.89 in the text and
  82.80 in the table. The highlights call safety "favorable", but Table 1 records people stopping treatment and more falls.
- Pages: methylphenidate only. The notes also proposed amphetamine, but the paper does not study it.

## Myth 2: patch to `cl_mdma_social_functioning` (the dry run is clean)
Adds wunderli_2018 (PMC5888715), 11 anchors. Compared with 56 people who had never used MDMA, the 38 people who mainly used it read others'
thoughts and feelings better (d .62) and played the money games more fairly. Emotional empathy did not differ. Within the MDMA group, more
MDMA in hair went with lower cognitive empathy. The MDMA group also reported more ADHD symptoms and more impulsivity. The plain text is
rewritten, the status goes from single-study to mixed, the certainty stays very low, and the version takes a minor bump. The lines replace the
old entry in full: pages mdma, lsd and mescaline, two cards each.
- Where the paper disagrees with itself: the abstract gives β -.34, the Results give -.324. The statement gives both.

## Checks
Anchor check: 24 anchors, none to fix. Both claims pass the schema, and both cards pass check_card. The scripts that build these files are in
scripts/editor/w1653/.
