# Writer 1114, batch h17 — report (2026-12-10)

Three new answers, 28 anchors, all located from the PDFs' page text; anchor check clean (28/28). Five slim cards written
(none of the five papers had one): `sc_kowal_2015`, `sc_lafrance_2017` (cannabis), `sc_mason_2021` (psilocybin),
`sc_wiener_2022`, `sc_grumann_2020` (lsd, new folder). `check_card.py`: all pass.

**cl_can_creativity** — "Does weed make you more creative?" (cannabis, section 5, 10 anchors). Rests on Kowal et al. (2015),
the only trial: 54 people who use cannabis regularly, three randomized groups of 18, where the stronger amount lowered
Alternate Uses fluency, flexibility and originality against both placebo and the weaker amount, the weaker amount raised
nothing, and the 14-item Remote Associates score did not move (a null the authors themselves say may be insensitivity).
LaFrance & Cuttler (2017) carries the sober-comparison half: no divergent-thinking difference, a small convergent one, both
removed by openness to experience. One quote shown to readers (Kowal p. 1132, 11 words). Certainty low, status mixed.

**cl_xc_creativity** — "Do psychedelics make you more creative?" (substance psilocybin, section 5, pages psilocybin + lsd,
10 anchors). Mason et al. (2021) and Wießner et al. (2022). The two trials agree only on convergent thinking falling; the
generating side moves differently (psilocybin lowered fluency with the originality ratio unchanged; LSD left fluency alone
and raised rated novelty and symbolic thinking), so the relation is recorded as insufficient evidence and the status as
mixed. Imaging kept to one qualifying anchor: canonical correlations in the same sample, the authors' own "preliminary".
`cl_psi_microdosing` read first; no overlap (it is about microdoses against dummy capsules, and finds no creativity benefit)
and it is not repeated here. `cl_lsd_microdosing` not used or mentioned.

**For the editor — a contradiction inside Wießner et al. (2022).** Its Results section (p. 351) says LSD "increased
convergent thinking in PCT (p = 0.023)". The title, the abstract (p. 348), the caption of Figure 1(c) (p. 353) and the
Discussion (p. 355) all say decreased, and on the page picture (150 dpi) the LSD bar in panel (c) sits below placebo. The
figure and the rest of the paper are taken as right, in the answer, the lines and the card; the anchor records both readings.

**cl_lsd_1p_lsd** — "Is 1P-LSD a different drug from LSD?" (lsd, section 3, 8 anchors). Grumann et al. (2020): no 1P-LSD at
all in serum or urine after swallowing, a few hours of it after injection, stable in acid and hydrolysed at about pH 8,
calculated LSD bioavailability 100% and 92%, and the authors' conclusion that the two cannot be told apart by current tests.
Section 3 rather than 7: the point is what the body does with it, not a comparison of forms or routes; the two routes are
never compared for strength or speed in the statement, lines or cards, and amounts appear only as study conditions in the
claim and anchors. The paper's only statements about the law are reported as it states them. Its animal and cell background
(mouse head-twitch, receptor affinities) is one anchor, labelled as earlier work reported second-hand. Certainty very low.
Also noted on the card: the accepted manuscript carries no funding, competing-interest or ethics statement, and one author is
affiliated with the company that supplied the 1P-LSD.

No paper in my task added nothing; all five are anchored. No automatic filter stopped a step.

## Fix pass after checker 1118 (2026-12-10)

All 13 corrected anchors kept as the checker wrote them. Eight new anchors for facts their packets did not carry but that
stand on the page, so the editor's whole-page re-check can read them: Kowal p. 1128 (procedure, two blinded raters, the sex
difference χ²(2, N = 54) = 7.875, p = 0.019), p. 1132 Conclusion (the one quotation moved here from the Limitations anchor,
which no longer carries it) and p. 1132 Conflict of interest; LaFrance p. 74 (student sample, self-report, intoxicated
moments, the "spurious correlation" conclusion); Mason PDF p. 4 (baseline-change scores and the mixed-model analysis);
Wießner p. 348 (title and abstract: decreased convergent thinking) and p. 353 (Figure 1's caption, with the bar heights
marked as the editors' reading of the page at 150 dpi, since they are not in the text); Grumann PDF p. 13 (the rest of the
Conclusions: cannot reliably distinguish oral intake, the controlled-substance remark, effects comparable, the absence of
bad drug effects as a consequence of the setting). Still one quotation per answer.

Followed through: p = 0.033 reassigned to relative elaboration in cl_xc_creativity's statement and magnitude (elaboration
fell in three tasks, relative elaboration in a fourth); the imaging sentence cut back to what Mason's authors state; "every
30 minutes" removed from cl_lsd_1p_lsd's statement; the setting explanation given with the authors' hedge; the statement now
names the pages on both sides of Wießner's contradiction. Versions 0.2.1 with changelog lines.

Lines: how_src extended to the five points the checker's new `how` lists for cl_xc_creativity and cl_lsd_1p_lsd. Note for
the editor: those two `how` lists now hold five points, against the role sheet's two to four; kept as applied. Card 6
(rejected) replaced on the lsd page so cl_xc_creativity again has two cards there: "On LSD, people in a trial came up with
fewer ideas than on a dummy" — false, fluency did not change. No disagreement with any verdict.
