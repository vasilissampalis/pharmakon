# Writer 895, batch b00-build (5 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then this file. Date to write: 2026-12-05.

- Project: `/home/claude/pharmakon`. Scratch (not saved; page texts are there): `/home/claude/v65-scratch/b00-build/`.
  Page texts: `/home/claude/v65-scratch/b00-build/text/<ref>/p<N>.txt` and `p<N>.layout.txt`; N is the PRINTED page for all five
  papers (cite "p. N"). PDFs (for page pictures only): `/mnt/user-data/uploads/DrugEncyclopedia/<pdf path in prep.json>`.
  Paper list, paths and page ranges: `data/verification/v65/b00-build/prep.json`.
- Your files: claims `data/claims/_incoming/v65_w895.json`; lines `data/verification/v65/b00-build/w895_simple.json`;
  report `data/verification/v65/b00-build/w895_report.md`. Cards: the papers already have first-pass cards (below): do not
  rewrite them; if a card is wrong on a point you use, say so in your report (the PDF wins). Anchors cite those card ids.
- Neither myth has an answer on the site yet (checked by the editor). Two new claims.

## Myth 1: "Do colourful brain scans prove that drugs damage the brain?"
- id `cl_gen_brain_scans`, file/substance `general`, section 14; pages `general` and the drug pages a person would look on
  when told "this scan shows what drugs do to your brain" only if a paper names that drug (none of these four does: then
  `general` only, and say so in the report). In each lines entry add `"topic": "Scare stories and urban legends"` and
  `"myth_section": "m-stories"`.
- Papers (cards in `data/study-cards/_incoming/`): McCabe & Castel 2008 (`sc_mccabe_2008`, `mccabe_2008`), Farah & Hook 2013
  (`sc_farah_2013`, `farah_2013`), Racine et al. 2005 (`sc_racine_2005`, `racine_2005`), Button et al. 2013 (`sc_button_2013`,
  `button_2013`). The first reader's verdict, which the answer must follow unless the pages say otherwise: the "brain pictures
  fool readers" effect did NOT replicate in larger studies (Farah, second-hand: say so); what stands is that brain-imaging
  studies are often small and underpowered (Button: median power 21%, 8% in brain-volume studies; no drug studies among
  them; predictive values and inflation are model outputs) and that news coverage of brain scans was mostly uncritical
  (Racine: 67% never explained the method's limits, 79% optimistic, 5% critical; "neuro-realism" shown by examples, never
  counted). McCabe: ratings rose only 0.12 to 0.26 on a 1 to 4 scale; means shown only as bars on an axis starting at 2.50.
  The honest answer is about what a scan can and cannot show and how these studies get reported; none of the four papers
  measured drug effects on the brain, so the answer must not say drugs do or do not damage the brain.
- Button's erratum (10.1038/nrn3502) is not on file: p. 371 swaps two effect sizes (Table 2 is right): use Table 2.

## Myth 2: "What did the 'Faces of Meth' posters really show?"
- id `cl_meth_faces_of_meth`, file/substance `methamphetamine`, section 14; pages `methamphetamine` (and `general` if the
  answer is about anti-drug campaigns in general). Lines: `"topic": "Myths and facts"`, `"myth_section": "m-stimulants"`.
- Paper: Linnemann 2013 (`sc_linnemann_2013`, `linnemann_2013`), an essay about images and texts, not health; no methods,
  nothing counted. The campaign paired jail booking photos taken 3 months to just over 2 years apart, of people booked into
  one Oregon jail and chosen by a deputy. "Cherry picked" and the other drug use are the author's inferences, not data;
  deterrence was never evaluated. The claim rests on one essay: it stays `draft`, relation `describes`, and every line says
  what the essay reports and argues, never more. The question to answer for a person: do those before-and-after photos show
  what meth does to everyone's face?

Hand over as the role sheet says (anchor check clean, schema valid, commit and push your files only).
