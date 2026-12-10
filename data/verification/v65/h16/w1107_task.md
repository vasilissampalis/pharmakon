# Writer 1107, batch h16 (new myth papers, round of 9 December; 10 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h16/_common.md` (paths, files,
hand-over; N = 1107 there). Then this file. Date to write: 2026-12-10. Every answer's lines list in `pages` every drug page it bears on (v65_publish places
the question on each). For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat; a new
answer may lean on an existing one but not repeat it. All myths here are NEW answers unless an existing answer already says the same thing.

## Myth 1: "Is weed a performance-enhancing drug in sport?"
- Paper: Kennedy 2017 (`kennedy_2017b`; Journal of Science and Medicine in Sport; a systematic review of cannabis and exercise performance). How many
  studies, how old, how many people, what was measured (strength, endurance, heart rate), what was found, and the review's view on whether it enhances
  performance (and on why sport bodies ban it), each as the review's. A review's view is a view. `cl_can_*`: check for sport or exercise answers.
  `myth_section`: `m-cannabis`; pages: `cannabis`.

## Myth 2: "Does daily weed change your brain for good, or does it bounce back after a break?"
- Papers: Hirvonen et al. 2012 (`hirvonen_2012`; Molecular Psychiatry; PET imaging of CB1 receptors in men who smoked cannabis daily, compared with controls,
  and again after about four weeks of supervised abstinence) and D'Souza et al. 2016 (`dsouza_2016`; Biological Psychiatry: CNS; CB1 availability over the
  first days and weeks of abstinence). Sizes, who (men only?), the regions, how large the drop was and how fast it came back, and the limits (small groups,
  receptors are not behaviour or thinking, one measure). Check `cl_can_*` for brain or tolerance answers (tolerance returning is a standing theme of his: if
  an answer on cannabis tolerance exists, patch it with these; otherwise new). No timing advice ("take a break of X days"): state what was measured.
  `myth_section`: `m-cannabis`; pages: `cannabis`.

## Myth 3: "Do steroids cause 'roid rage'?"
- Paper: Pope et al. 2000 (`pope_2000`; Archives of General Psychiatry; a randomised, placebo-controlled crossover trial of testosterone in healthy men;
  PDF page numbers). How many men, the measures of aggression and mood, the average finding and the few men with large reactions, and the limits (doses in
  the study are study conditions only: name none beyond "high, above the body's own levels" if the paper says so; lab measures; healthy volunteers; short).
  There is no steroids page: see _common.md. Claim id `cl_aas_roid_rage`.
  `myth_section`: `m-stories`; pages: `general`.
