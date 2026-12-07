# v65 writer 1008, batch h05 (7 December 2026)

## Myth 1: "Is ecstasy harmless in the long run?" (parrott_2013b)

**Patch** of `cl_mdma_neurotoxicity_contested` (0.6.0 to 0.7.0), 2 anchors, both p. 298: higher cortical 5-HT2A binding
in women with light MDMA use (Di Iorio et al., 2012, second-hand), and another group's explicit contention that MDMA
does not damage serotonin neurones in people with this review's answer (Green et al., 2012; Parrott, 2012b). Labelled as
the review's account; statement and debate box only.

**New** `cl_mdma_long_term_harm_case` (section 9, describes, very low, single study, 7 anchors): the review's verdict
that the harms are far wider than was realized, and the strands existing answers lack — hormones (cortisol 800% above
baseline in 12 people clubbing on MDMA; higher 3-month hair cortisol in heavier use, against Gerra's lower resting
cortisol), sleep apnoea (Table 1 counts one study; the text calls the sleep research surprisingly limited), complex
vision and simulated driving, and its rejection of the 18th-of-20 harm ranking with its own revision to fifth. Memory and
transporter findings left to the existing answers.

Editor: this is Parrott's Human Psychopharmacology paper, not the Neuroscience & Biobehavioral Reviews paper carded as
`parrott_2013`.

## Myth 2: "What do psychedelics actually do in the brain?" (nichols_2016)

**New** `cl_xc_how_they_work` (psilocybin, section 4, describes, very low, single study, 7 anchors; lines on lsd,
psilocybin, dmt-ayahuasca, mescaline): the 5-HT2A consensus (p. 266), human blocking studies (p. 280), receptor location
(p. 300), glutamate in rat slices (p. 290), tolerance and cross-tolerance (p. 281), body safety with its qualifications
(pp. 274-275), imaging with the review's BOLD and fMRI/PET cautions (pp. 339, 343). Each point marked people, animals or
cells; no amounts.

**Page numbering.** The prepared nichols_2016 text was one page out (`pcover1` was printed 264; `p264.txt` held 265). I
renamed the scratch files so `pN.txt` = printed page N (erratum page now `perratum356.txt`), verified against the PDF
(PDF p. 12 = printed 275). My anchors cite true printed pages; re-running `v65_prep.py` would shift packets by one.

**Corrections.** nichols_2016's erratum replaces Figure 4 (structures); nothing cited rests on it.

**Left to the editor.** Adding both answers to `data/site/pages.json` "myths".

## Fix pass after checker 1016 (7 December 2026)

Six corrected anchors followed through. `cl_mdma_long_term_harm_case` 0.3.0: the driving-simulator finding is now an
acute-dose study, not a single dose (statement, magnitude, study card); the plain line no longer calls the apnoea study
good on our own account, says weekend not night, drops "opposite" for the contrary cortisol study and attributes the
ranking argument to the review. `cl_xc_how_they_work` 0.3.0: the plain line now says the dopamine blocker made
psilocybin's effects stronger (the page says enhanced), drops the "go signal" and "inward thought" glosses, names the
intravenous route, and gives tolerance as the fourth day of daily LSD with the two cross-tolerance pairs the review
states. Facts the packets cut are restored as four new ai-located anchors, not by editing corrected text: the ranking's
place and pleasure score (parrott_2013b p. 301); the antibody work placing the receptor on apical dendrites in rat
cortex (nichols_2016 p. 300); the dependence reasoning with the self-administration, fatalities and supervised-study
caveats (p. 274); the ego-dissolution finding (p. 344). The corrected safety anchor is now cited to p. 275 alone, since
its checked text holds no p. 274 material. Lines: the "12 men abstinent a year" point is re-sourced to selvaraj_2009
(it was vegting_2016 in error). Cards: every page carries two again — a second contested card on the before-and-after
scan study, and a tolerance card on each of the four psychedelic pages, both from lines the answers carry.

No fix patch for `cl_mdma_neurotoxicity_contested`: both its new anchors were confirmed, its statement already reads
"had said they had not reviewed the empirical evidence", and the checker's corrections to it fell on the lines, which
the editor has already written. Nothing in that claim rests on changed text, so a patch would have been a no-op.
