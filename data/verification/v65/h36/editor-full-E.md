# h36 editor's full read, group E, 18 December 2026

I read writer 1659's two new answers in full (`data/claims/_incoming/v65_w1659.json`) against each paper's PMC full text
(`v65-scratch/h36/text/<reference>/pmc.txt`), and the parts his patches added this batch to two published answers: Xu & Sturman 2025 in
cl_can_sleep_midlife_actigraphy (`data/claims/cannabis.json`) and Tucci 2017 in cl_inh_sudden_collapse (`data/claims/alkyl-nitrites-and-inhalants.json`).
For each I checked the statement, PECO fields, plain, magnitude, limits, grade notes and reasoning, the lines (q, short, but, how, rate) and every
myth-or-fact card (`w1659_simple.json`). The fixes were applied by `scripts/editor/apply_h36_E.py`, which writes nothing unless every replacement
matches exactly once.

- 23 problems in 4 answers; 7 new anchors (listed below), each `ai-located` by "AI reader (v65 editor's full read E)". One checked anchor narrowed to
  the paper's words (sleep, anchor 16: "although reported prevalence rates vary" restored); no other checked anchor changed.
- No question, line or card names an amount, dose, timing, route or how-to-take. Joshi's study amounts (eye-drop strengths, THC and CBD doses,
  cigarette strengths) stay in no field but the anchors' study conditions; the new Tiedeman anchor names no dose. Medicines (cannabinoids for
  glaucoma): findings only, no advice to start, stop or change a treatment.
- Case report (Tucci): one case, said as such in the statement, plain, how-point, card and rate line.
- At most one quotation per answer, none over 15 words (none of the four quotes the paper in a visible field). After the fixes every question is
  at most 12 words and every short answer at most 30 (28, 29, 30, 30).

## cl_nic_smokefree_heart_attacks (w1659; Lightwood & Glantz 2009), 0.2.2 → 0.2.3

1. **The growth of the fall with time given as one place followed month by month** (statement lead, "the rate falling further with every month a law
   had been in force"; plain "the fall kept growing the longer the law was in place"; how[0]; card "kept growing the longer the laws were in place").
   It is a meta-regression across studies: "a significant relationship between the duration of study follow-up and RRAMI" (RESULTS > Meta-analysis ¶3).
   Fix: "studies that looked longer after a law found larger (bigger) falls", in each place; "per month of follow-up".
2. **"The fitted line started at no change ..., so the fall built up over time rather than appearing at once" (statement); how[2] "The fall built up
   month by month".** The intercept was "not significantly different from 0" (−0.046, P = 0.242); the build-up is the authors' reading, with the New
   York study (DISCUSSION ¶1). Fix: stated as the authors' reading with the intercept figures; how[2] "The review's trend line suggests the fall built up over time".
3. **The model "fits what is known about the heart risk of breathing other people's smoke" (plain, how[3]).** Only 8 of 48 scenarios fell within the
   pooled range, all with the cotinine-based risk of 1.95/1.94 (RESULTS > Simulation Results ¶1; DISCUSSION ¶2). Fix: "fits best with the higher heart
   risk ... seen in a study that measured exposure with a blood test"; the statement adds "8 of 48 modelled scenarios ..., all of them with that risk".
4. **Plain: "followed by fewer of them, and quickly".** Beside a non-significant intercept and no immediate shift, "quickly" says more than the data. Fix: "within a year".
5. **"About 17 in 100 lower" with no comparison (short, plain, card).** Fix: "lower than before".

Every figure stands against the Abstract, main text ¶1, METHODS, RESULTS and DISCUSSION (2004; 9 papers, 3 at meetings; 11% to 40%; 0.81, 0.78–0.85;
0.0113, SE 0.002, P < .0005; −0.046, P = 0.242; 76%; 0.83, 0.80–0.87; 15%, 36%, 3 years; 8 and 28 of 48; 1.31, 1.49, 1.95, 3.73; five countries).
The q, but, how[1], rate and the grade (low; replicated) stand.

## cl_can_glaucoma_eye_pressure (w1659; Joshi 2024), 0.1.3 → 0.1.4

1. **Harms of Tomida's trial reduced to one panic-like reaction.** "photopsia with the former (3 patients)" (Safety Data ¶4): 3 of 6 had side effects
   with THC (dizziness, hypotension, nausea, panic, photopsia), some with CBD and placebo, most mild, none serious. Fix: added to the statement (new anchor).
2. **Tiedeman's harms left out.** "syncopal episode, orthostatic blood pressure drop, slight tachycardia" with an oral THC derivative that lowered eye
   pressure (Safety Data ¶3; Table 1). Fix: added to the statement (new anchor).
3. **Statement "it does not show that cannabis harms the eyes"; but "the review does not say cannabis harms the eyes".** The review lists eye side
   effects of marijuana or THC from early studies (conjunctival hyperaemia, less tear flow, diplopia, impaired accommodation, photophobia, nystagmus,
   blepharospasm; Safety Data ¶2) and names ganglion cell dysfunction among the harms of non-medical use it set aside (¶1). Fix: the statement says
   the answer is not about sight and names both (new anchor); the but and plain name eye side effects such as red eyes and double vision.
4. **The authors' open questions and "currently uncertain" left out.** "it is to be assessed whether cannabinoids would be useful as an add-on drug"
   in resistant glaucoma, and for acute use in angle-closure glaucoma (Status ¶2); "their potential role for treating glaucoma is currently uncertain"
   (Conclusion). Fix: added to the statement, "uncertain" to the plain (new anchor).
5. **"Both ruling out long-term use".** The paper: "precluding long-term clinical use" (Efficacy Data ¶1). Fix: "long-term clinical use".
6. **Plain: "after two hours the difference had gone".** The paper: "no statistically significant difference between the test and control eyes" (Efficacy Data ¶2). Fix: "no longer clearly differed".
7. **Short "lowered eye pressure only briefly"; card "the effect wore off quickly".** Shown in one eye-drop study; Flach's patients were treated for
   months and Tomida's maximum came at 6–12 h. "Short-lived" is the review's key message. Fix: both give it as the review's word ("a 2024 review says the effect is short-lived").

Every figure stands against the Methodology, Table 1 and Discussion (428, 182, 246, 293, 26, 7; 8; 15%, 23%, 20%, 31%, 2 h; 9, 4, 1–9 months, 1–5 mm Hg,
3–36 weeks; 6; 18: 8, 5, 18, 9; 11 and 3; 5.61 and 2.49 mm Hg; 8.5%, 35.2%, 20.3%). The q, how-points, rate, the other card and the grade (very low; single study) stand.

## cl_can_sleep_midlife_actigraphy, Xu & Sturman 2025 part (patch of w1659), 0.2.2 → 0.2.3

1. **"A second study ... points the same way" (statement), "points the same way for whole populations" (plain), and the grade reasoning's "supports the
   direction".** Xu measured reported sleep length (5.37 minutes less with recreational laws); the cohort's recent users slept longer (0.33 h), more
   brokenly. Fix: "measured something else, how long people said they slept"; the reasoning says it neither replicates the cohort nor counts against it.
2. **"6.21 minutes in men against 4.36 in women (not significant)".** No men-against-women test; the women's figure is the non-significant one (Table 4). Fix: "the women's figure not significant".
3. **"Only eating and drinking changed".** The paper: "the only activity significantly affected" (RESULTS ¶2). Fix: "changed significantly".
4. **The authors' second word on size left out.** Beside "small nonclinically significant" (Conclusions): "Although the observed reduction in sleep is
   modest, it may still be meaningful at an individual level over time" (DISCUSSION ¶3). Fix: added (new anchor).
5. **The 80% figure without the paper's hedge.** "Although reported prevalence rates vary" (INTRODUCTION ¶2). Fix: statement and anchor 16 (narrowed to the paper's words).
6. **No comparison named for the laws' effect (how[3], card why).** A difference-in-differences against states without such laws. Fix: "against states without such laws".

Every figure stands against the Abstract, METHODS, RESULTS, Tables 3 to 6, DISCUSSION and CONCLUSIONS (175,493; 2003–2021; 18–65; 5.37, 0.91–9.83;
5.69; 4.44; 1.79; 7.14, 3.12–11.16; 3.31, 0.69–5.93; 6.21, 4.36, 6.06, 2.71; 10.6, 0.80–20.40; 1.90, 0.45–3.35; 38 minutes; 80%). The Vu part, q,
short, but, how[0]–[2], rate and the other card are outside this read and were not changed.

## cl_inh_sudden_collapse, Tucci 2017 part (patch of w1659), 0.3.2 → 0.3.3

1. **"Six months after he stopped".** The paper: "Six months after reportedly no longer 'sniffing'" (Case Report ¶5). Fix: "after he reportedly stopped".
2. **A recovery the case report gives left out.** "In February 2014 ... F- 2.9 umol/L (Nl, 0-4)" (Case Report ¶8): his blood fluoride was back in range.
   Fix: added (new anchor).
3. **The bone-strength model's hedge dropped.** "the patient's bone material quality was likely not normal", inferred with his fracture (Results > C) ¶1). Fix: "likely", tied to the fracture.
4. **A point against the cause the paper reports left out.** The duster maker's toxicologists "indicated that the difluoroethane was poorly metabolized",
   not entirely to fluoride, and mostly breathed out after a short inhalation (Discussion ¶7); the authors write he "apparently had SF due to inhalation
   abuse" (¶6). Fix: both added (new anchor).
5. **A harm the paper cites left out.** "Serious and fatal automobile accidents occurred due to driver unconsciousness ... from inhalation of a
   difluoroethane duster" (Discussion ¶4; anchor 14 carried it). Fix: added, second-hand.

Every figure stands against the Abstract, Case Report and Discussion (28; two years; 3 to 4 years; May and October 2011; +6.2, +4.8, +3.0, −0.2; February
2012; 16.4 g/kg, 0.5–1.2; 0.16 and 0.08; 18.9 and 0.2–3.2; January 2013; 2014; 33-year-old; 72-year-old, two years). The how[3], the card, the rate line
and the grade (very low; single study) stand; the plain's case report sentences stand. The Berling part is outside this read.

## New anchors

- `cl_can_glaucoma_eye_pressure`: joshi_2024, Discussion > Safety Data from Clinical Studies, 4th paragraph (Tomida: 3 of 6 with side effects on THC, most mild, none serious).
- `cl_can_glaucoma_eye_pressure`: joshi_2024, Discussion > Safety Data from Clinical Studies, 3rd paragraph; Table 1, row 'Tiedeman et al. [38] (1981)' (fainting episode, orthostatic drop).
- `cl_can_glaucoma_eye_pressure`: joshi_2024, Discussion > Safety Data from Clinical Studies, 2nd paragraph (1st sentence); 1st paragraph (early eye side effects; ganglion cell dysfunction set aside).
- `cl_can_glaucoma_eye_pressure`: joshi_2024, Discussion > Status of Cannabinoid Use in Glaucoma, 2nd paragraph; Conclusion, 1st paragraph (add-on and acute use still to be assessed; role currently uncertain).
- `cl_can_sleep_midlife_actigraphy`: xu_2025, DISCUSSION, 3rd paragraph (a modest loss may still be meaningful for a person over time).
- `cl_inh_sudden_collapse`: tucci_2017, III) Case Report, 8th paragraph (serum fluoride in range by February 2014).
- `cl_inh_sudden_collapse`: tucci_2017, V) Discussion, 7th paragraph; 6th paragraph (1st sentence) (the maker on difluoroethane's metabolism; the authors' "apparently").

## Counts

23 problems in 4 answers: smoke-free laws 5, glaucoma 7, sleep (Xu part) 6, inhalants (Tucci part) 5. Seven new anchors; one checked anchor narrowed
(sleep 16). No certainty, status or direction changed. Changed lines: 2 short answers (smoke-free, glaucoma), 1 but (glaucoma), 4 how-points
(smoke-free how[0], how[2], how[3]; sleep how[3]). Changed cards: 4 (smoke-free statements of both cards and one why; glaucoma statement; sleep why).
Plain changed in all four.

Most serious: the glaucoma answer said it "does not show that cannabis harms the eyes", and its but that the review "does not say cannabis harms the eyes",
while the review lists eye side effects from early studies, and it left out most of the side effects in two of its trials; the sleep answer called a
laws study that found shorter reported sleep "the same way" as a cohort whose recent users slept longer; the smoke-free answer turned a comparison
across studies into a fall growing month by month in each place.

Checks:
- `scripts/editor/v65_anchorcheck.py data/claims/_incoming/v65_w1659.json --text /home/claude/v65-scratch/h36/text --all`: 29 anchors, 0 to fix.
- The same on the xu_2025 and tucci_2017 anchors of the two published answers (copied to a scratch file): 24 anchors, 0 to fix.
- Schema (`schema/claim.schema.json`): 0 errors on all four answers.
- `python3 -I scripts/validate.py`: 90 hard failures, all the known ones (this batch's patched answers pointing to study cards still in `_incoming`:
  sc_tucci_2017, sc_xu_2025, sc_wunderli_2018, sc_rodda_2026, sc_cochran_2024, sc_jones_2022c, sc_schwensohn_2022, sc_bala_2014, sc_walsh_2023,
  sc_fritz_2024; merged at publishing).
