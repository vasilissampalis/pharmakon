# Writer 1122, batch h18 (new myth papers, round of 9 December; 10 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h18/_common.md` (paths, files,
hand-over; N = 1122 there). Then this file. Date to write: 2026-12-10. Every answer's lines list in `pages` every drug page it bears on (v65_publish places
the question on each). For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat; a new
answer may lean on an existing one but not repeat it. All myths here are NEW answers unless an existing answer already says the same thing. The editor's
descriptions below are leads written before reading: the paper wins.

## Myth 1: "Can psychedelics stop cluster headaches or migraines?"
- Papers: Schindler et al. 2021 (`schindler_2021`; Neurotherapeutics; an exploratory, randomized, double-blind, placebo-controlled crossover study of a
  single psilocybin session in people with migraine, headache diaries before and after) and Schindler et al. 2022 (`schindler_2022`; Headache; an
  exploratory randomized, double-blind, placebo-controlled trial of a short "pulse" of low psilocybin doses in cluster headache, modelled on what
  patients reported doing themselves; cite PDF pages). The myth people repeat in forums: that mushrooms or LSD "stop" these headaches. Say what each
  trial found (how many people, which outcome, how much it moved against placebo, whether it reached significance, for how long), the side effects, and
  what they cannot show (tiny samples, exploratory, many dropped or excluded, blinding hard with a psychedelic, short follow-up, one drug). Both trials
  excluded people on some medicines and with some histories: say who was studied. No amounts outside the anchors' study conditions; never how to take,
  time or space sessions. Check `cl_psi_*` and `cl_xc_*` first.
  `myth_section`: `m-psychedelics`; pages: `psilocybin`.

## Myth 2: "Does pleasure ever come back after quitting?"
- Paper: Garfield, Lubman & Yücel 2014 (`garfield_2014`; Australian & New Zealand Journal of Psychiatry; a systematic review of anhedonia, the loss of
  pleasure, in substance use disorders: how common, whether it lifts with time off drugs, what it predicts). The point people want: whether the flat,
  joyless feeling after stopping lasts. Give what the review found by substance where it splits them (how many studies, what kind, what changed over how
  long of abstinence), what it links anhedonia to (craving, relapse) as associations, and its limits (study designs, measures, which drugs have few
  studies; animal findings labelled as animal). Hope and limits side by side. Check `cl_coc_first_weeks`, `cl_coc_crash`, `cl_gen_dopamine` first: lean,
  never repeat. `myth_section`: `m-addiction`; pages: `general` plus each drug page the review gives findings for (from the list of pages that exist:
  ls data/claims).

## Myth 3: "Why does weed make some people paranoid?"
- Paper: Freeman et al. 2015 (`freeman_2015`; Schizophrenia Bulletin; a randomized, placebo-controlled study in which people who had used cannabis
  before were given THC or placebo into a vein, then paranoia and possible psychological causes were measured). Say how many took part, how often
  paranoia rose with THC against placebo, and which psychological changes (worry, negative thoughts about oneself, odd perceptual experiences, others)
  explained the rise in the paper's analysis, as associations within a trial. Limits: THC given into a vein in a laboratory is not how people use
  cannabis (say so without comparing routes for strength), one amount (study condition only), who was recruited. Check `cl_can_*` for paranoia or
  psychosis answers (`cl_can_cbd_with_thc`, psychosis, schizophrenia) first.
  `myth_section`: `m-cannabis`; pages: `cannabis`.
