# v65 writer 1008, batch h05 (7 December 2026)

## Myth 1: "Is ecstasy harmless in the long run?" (parrott_2013b)

**Patch** of `cl_mdma_neurotoxicity_contested` (0.6.0 to 0.7.0), two anchors, both p. 298: the higher cortical 5-HT2A
binding reported in women with light MDMA use (Di Iorio et al., 2012, second-hand), and the explicit contention by other
researchers that MDMA does not damage serotonin neurones in people, with this review's answer (Green et al., 2012;
Parrott, 2012b). Both labelled as the review's account; no other field touched.

**New** `cl_mdma_long_term_harm_case` (section 9, describes, very low, single study, 7 anchors): the review's own verdict
that the harms are far wider than was realized, and the three strands the existing answers do not carry: hormones
(cortisol 800% above baseline in 12 people clubbing on MDMA, higher 3-month hair cortisol in heavier use, set against
Gerra's lower resting cortisol), sleep (sleep apnoea; the review's Table 1 counts it as one study and the text calls the
sleep research surprisingly limited), and complex vision and simulated driving; plus its rejection of the 18th-of-20 harm
ranking and its own revision to fifth. The memory and transporter side is left to `cl_mdma_memory`,
`cl_mdma_sert_binding`, `cl_mdma_holes_in_brain` and the patched answer.

Note for the editor: this review is Parrott's Human Psychopharmacology paper, not the Neuroscience & Biobehavioral
Reviews paper already carded as `parrott_2013`; the two overlap but differ in content.

## Myth 2: "What do psychedelics actually do in the brain?" (nichols_2016)

**New** `cl_xc_how_they_work` (substance psilocybin, section 4, describes, very low, single study, 7 anchors), lines on
lsd, psilocybin, dmt-ayahuasca and mescaline: the 5-HT2A consensus and layer-V location (p. 266), the human blocking
studies (p. 280), where the receptor sits in human tissue and one human PET study against rat antibody work (p. 300),
the glutamate work in rat slices (p. 290), tolerance and human cross-tolerance (p. 281), the review's body-safety
statements with its own qualifications (pp. 274-275), and human imaging with the review's cautions on the BOLD signal and
the fMRI/PET discrepancy (pp. 339, 343). Each point marked as people, animals or cells. No amounts.

**Page numbering, important.** The prepared text for nichols_2016 was one page out: `pcover1.txt` was printed p. 264 and
`p264.txt` held printed p. 265, and so on. I renamed the files in the scratch folder so that `pN.txt` is printed page N
(the erratum page is now `perratum356.txt`), checked against the PDF (PDF page 12 = printed 275). My anchors cite true
printed pages. If `v65_prep.py` is re-run before the checker's packets are built, the packets will be one page off.

**Corrections.** nichols_2016's erratum replaces Figure 4 (chemical structures); nothing cited rests on it. parrott_2013b
has no notice.

**Not done by me.** The two new answers are not yet in `data/site/pages.json` "myths".
