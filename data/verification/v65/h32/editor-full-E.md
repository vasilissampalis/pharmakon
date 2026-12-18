# h32 editor's full read, group E, 18 December 2026

I read the three answers of writer 1459 (`data/claims/_incoming/v65_w1459.json`) in full against each paper's PMC full text
(`v65-scratch/h32/text/<reference>/pmc.txt`). For each I checked the statement, plain, magnitude, limits, grade notes and reasoning, the lines
(q, short, but, how, rate) and every myth-or-fact card (`w1459_simple.json`). The fixes were applied by `scripts/editor/apply_h32_E.py`, which
writes nothing unless every replacement matches exactly once.

- Two new anchors (pets answer), each `ai-located` by "AI reader (v65 editor's full read E)". No checked anchor's extracted text, page or locator changed.
- No answer quotes more than 15 words, and none has more than one quotation.
- No drug amount, dose, timing or how-to-take appears in any question, line or card.
- After the fixes, every question is at most 12 words and every short answer at most 30 (genetic 30, coca 26, pets 27).

## cl_gen_genetic_story_stigma (Siddiqui & Rutherford 2023), 0.1.2 → 0.1.3

1. **Statement: "attitudes, not behaviour" listed among the limits "as the authors state them".** The authors' limits (Discussion > Limitations ¶1–4)
   name one article being too weak, scale reliability, the MTurk sample, general rather than drug-specific questionnaires and no self-stigma; they do
   not name attitudes against behaviour. Fix: taken out of the authors' list; added after it as "(editors' note)".
2. **Grade, imprecision: "powered on a large effect from a study of race".** The paper says only that the sample size came from "the effect size for the
   effect of article type ... reported in Williams & Eberhardt (2008)" (Methods > Participants ¶1); 126 for three groups at 80% power is not a large effect.
   Fix: "powered on the effect size of an earlier experiment about race".
3. **Two cards (opioid 2, meth 2): "Among readers of stories about opioid / meth addiction".** A third of each sample read the dinosaur-fossil story, and the
   questionnaires asked about addiction in general (Discussion > Limitations ¶4). Fix: "In one online study about opioid / meth addiction, ...".

Every figure stands: 252 (two samples of 126), 121 and 125 analysed; F(2, 118) = 0.692, p = 0.50; F(2, 122) = 1.13, p = 0.33; manipulation check
F = 2.94, p = 0.056 (4.05, 3.57, 3.41) and F(2, 115) = 0.70, p = 0.50; r = 0.31, 0.53, 0.21, 0.42 with their intervals; z = 3.029 and 2.58; reliability
intervals. The null is worded "not detectably", the correlations as links. Short, but, how, rate and the other four cards stand.

## cl_coc_coca_deforestation (Rivadeneyra, Scaccia & Salvati 2023), 0.3.0 → 0.3.1

The answer states a link throughout, never a cause; the abstract's "it appears that coca is causing deforestation" and the Discussion's "increases notably"
are given as the authors' reading, with their own call for better data on endogeneity and reverse causality.

1. **Statement: the national spillover given as "significantly above zero" with no word on the model types where it is not.** The paper: positive and
   significant in the SDEM, SLX and SAR, but "not significantly different from zero" under the SDM and GNS (Results > Spatial modeling ¶5; anchor 4). The
   grade's imprecision note already says the claim states this; it did not. Fix: "..., as in two other model types, though not significant in the two whose
   spillovers spread across the whole country, the SDM and GNS".
2. **Plain, how[2] and cocaine card 2 (minor): laundering "in cattle ranches".** The paper speaks of converting forest "to agriculture (usually pasture or
   oil-palm plantation)" and "agribusinesses and cattle ranching for money laundering" (Introduction ¶5; Abstract); the statement already says "ranching or
   farming". Fix: "ranches and farms" / "ranches or farms".
3. **Cocaine card 2: "In Colombia, coca's link with forest loss reached beyond ..."** speaks for Colombia from one study. Fix: "In one Colombian study, ...".

Every figure stands, checked against Tables 1 and 4 and the text: 1,060 (from 1,065) municipalities; 70% canopy threshold; 44 variables, 14 components, about
70%; means 0.12 and 0.06, 755 with no coca; 0.164 (SE 0.028), 0.16 to 0.23, mean 0.19, SD 0.03; 0.784 (SE 0.253); regions 196, 173, 613, 78; -0.049 and
0.466; 0.249 (text 0.25) and 2.372; 0.303 and -0.158; -0.063 and -0.358. Short, but, how[0], how[1], how[3], rate and card 1 stand.

## cl_nic_pets_secondhand_smoke (Cerquetella et al. 2026), 0.3.1 → 0.3.2

Anchors 3 to 8 (re-checked after the checker's shifted verdicts) were each read against the review: every count, odds ratio, interval and p value matches
Table 2, Table 3 and the cited paragraphs (bladder cancer 32/88, OR 6.34, 1.16 to 34.69, 18/51 against 6/40, the text's 35.5% and 15.5% and "Scottish
Terriers" kept apart; chronic cough 19/59 against 26/109, p = 0.243; lung cancer OR 0.8 and 0.7, 39.9% returned; Taiwan PM2.5 above 35 μg/m³ in cats; cotinine
p values 0.02, < 0.001, 0.004, 0.0002; 16 e-cigarette articles, none relevant). They stand.

1. **Statement, plain, short answer and how[0]: the six positive studies called "linked with illness".** Only three link secondhand smoke with a disease
   (mouth cancer in cats, bladder cancer in dogs, non-Hodgkin lymphoma in dogs, the last through a composite index that also counted curtains, carpets,
   incense and fireplace use, "whereas none of the factors related to tobacco exposure analyzed separately reached statistical significance"); the other
   three are markers: the Ki67 growth index of lymphomas in 23 dogs, lower plasma BH4 in a mitral valve disease study, and oxidative stress and cytokines in 40
   healthy cats (Results > Effects ... ¶5; Table 2, rows 5, 6, 7 and 10). Fix: "linked with a disease or with signs of harm in the body", with the split of
   three and three and the composite index stated (new anchor 9). Short answer: "... found secondhand smoke linked with cancers or other signs of harm in over half."
2. **Statement and magnitude: "1 found changes in DNA methylation".** In the bronchitis study "methylations rates and concentrations of DNA were not
   statistically significantly associated with SHS exposure"; exposed dogs had more inflammatory cells, and 3 of 8 exposed dogs showed high methylation
   (Results > Effects ... ¶6; Table 2, row 2); the review says it "suggested" epigenetic modifications. Fix: "1 suggested possible epigenetic changes (...
   exposed dogs had more inflammatory cells, but DNA methylation did not differ significantly overall)" (new anchor 10).
3. **how[0]: "11 studies of sick pets".** The oxidative stress study was of healthy cats, and some controls were healthy (Table 2, rows 10 and 11). Fix: "pets as patients".
4. **how[1]: the cat mouth cancer and dog bladder cancer findings stated without saying each is one study** (Table 2, rows 4 and 9; a 2003 cat study found the
   link unclear). Fix: "In one study each, ...".
5. **Nicotine card 1, why: "These come from small studies".** The cat study had 100 cases and 500 controls. Fix: "These come from single studies relying mostly on owners' reports".
6. **Nicotine card 2: "Dogs and cats from smoking homes carry more ..."** speaks of all pets from a few studies. Fix: "In studies a 2026 review gathered, dogs and
   cats from smoking homes carried more ...".

The review's own conclusion ("available evidence supports the harmful effects") is not stated as a finding; its Discussion's "cannot clearly establish the
effects ... and the causal link" stays in the limits. No study on e-cigarette vapour is said as such. But, how[2], how[3] and rate stand.

## New anchors

- cl_nic_pets_secondhand_smoke [9]: cerquetella_2026, "Results > Effects of tobacco smoke on dogs and cats as patients, 5th paragraph; Table 2, rows 5, 6, 7 and 10",
  locate "whereas none of the factors related to tobacco exposure analyzed separately reached statistical significance" (qualifies).
- cl_nic_pets_secondhand_smoke [10]: cerquetella_2026, "Results > Effects of tobacco smoke on dogs and cats as patients, 6th paragraph; Table 2, row 2",
  locate "methylations rates and concentrations of DNA were not statistically significantly associated with SHS exposure" (qualifies).

## Counts

| Answer | Problems | Most serious |
|---|---|---|
| cl_gen_genetic_story_stigma | 3 (2 minor) | an editors' limit listed as the authors'; two cards spoke of "readers of stories about" a drug when a third read about fossils |
| cl_coc_coca_deforestation | 3 (1 minor) | the spillover's lack of significance in two model types left out of the statement |
| cl_nic_pets_secondhand_smoke | 6 | three marker studies counted as "illness"; a study with no significant methylation difference said to have "found changes" |

That is 12 problems in 3 answers (3 minor), with 2 new anchors and no change to any checked anchor. No certainty, status or direction changed. Changed lines:
1 short answer (pets) and 3 how-points (coca how[2]; pets how[0], how[1]). Changed cards: 5 (genetic opioid 2 and meth 2; coca cocaine 2; pets nicotine 1 and 2).

Checks:
- `scripts/editor/v65_anchorcheck.py data/claims/_incoming/v65_w1459.json --text /home/claude/v65-scratch/h32/text --all`: 34 anchors, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all three answers.
- `python3 -I scripts/validate.py`: 13 hard failures, all the known one (cl_ghb_drink_spiking points to sc_dalaker_2024, a card in `_incoming` merged at
  publishing). None comes from this read.
