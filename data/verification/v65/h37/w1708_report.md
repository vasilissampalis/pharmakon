# Writer 1708, batch h37: report (18 December 2026)

Three new answers, all from PMC full text (`page: "PMC HTML"`), 23 anchors, anchor check clean, schema valid, three slim cards (check_card ok;
the ashford card warns on 'substance abuser', the study's own subject, quoted).

- **cl_mph_school_learning** (methylphenidate, m-stimulants; pelham_2022, 9 anchors, low). Triple-masked crossover, 173 children: work done and
  behaviour improved every day, learning over three-week units did not differ (p = .73, .75). Imprecision downgraded: the size and interval of the
  learning difference are in Table 3 and the supplement, not in the text. Side effects not reported (said as such). notes.md says "Miami": the paper
  names Miami-Dade only as the source of the vocabulary books, so no city is given for the camp.
- **cl_gen_addict_word_snap_judgments** (general, m-policy; ashford_2018, 8 anchors, low). Leans on, does not repeat, cl_gen_words_labels_stigma
  (whose limits say it never compared person-first words with labels for the person, except Kelly 2010). The timed task shows labels tied to 'bad';
  the story task found no difference between wordings, which the abstract omits; both are stated. Paper inconsistencies: Discussion ¶3 says only
  'addict' and 'alcoholic' differed from their counter-terms, while Results ¶2 and ¶6 show 'substance abuser' and 'opioid addict' did too;
  'addict' + good and person-first + good are both printed as 1.584. Groups were filled one after another, not at random.
- **cl_scb_prison_paper** (synthetic-cannabinoids, m-policy; vaccaro_2025, 6 anchors, very low). One sheet, 39 squares all positive, 119% RSD;
  no amount per square in any line or card (only the editors' ratio, about 212-fold). Prevalence and deaths are second-hand and labelled. Paper slips:
  spiked papers given in mg/cm2 (abstract, results, Table 2) but about the same numbers in micrograms in the methods; "4F-MDMB-PINACA" once in the
  results; "55 μg/mL" for μg/cm2; the second abstract names the drug 5F-ADB (a synonym). How the papers are used or dried is left out (no how-to).

Builder: `data/verification/v65/h37/w1708_make.py` (checks every locate against pmc.txt before writing).
