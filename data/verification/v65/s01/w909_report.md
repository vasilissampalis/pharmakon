# Writer 909, batch s01: report (2026-12-05)

## Myth 1: GHB or Rohypnol in spiked drinks. NEW `cl_ghb_drink_spiking` (18 anchors)
- **Hughes et al. 2007** (7 anchors): Wrexham emergency department. 75 people, urine from 42. 8 had drugs of misuse, none had GHB, Rohypnol or ketamine. Alcohol was in 32 of 34 blood samples.
- **Scott-Ham & Burton 2005** (8 anchors): 1,014 police cases. 21 (2%) counted as possible spiking: benzodiazepines in 12, GHB in 2, flunitrazepam in none. GHB could be ruled out in only 35% of cases.
- **Hall & Moore 2008** (3 anchors): narrative review, second-hand only (US series, Operation Matisse). Marked as second-hand.

**Page numbers.** The prep took Hughes PDF page 1 as a cover. It is in fact printed p. 89, and PDF page 4 is the publisher's sheet. Every page was off by one. I renamed the scratch text files so they match the printed pages (originals in `text/hughes_2007b/_orig/`). `prep.json` still says `cover1`.

**Where papers disagree with each other or with themselves.**
- Hughes (p. 89) calls the London series "more than 1000 women" with 2% spiked "with sedative drugs". Scott-Ham says complainants, not only women, and its 2% includes 3 ecstasy cases.
- Scott-Ham's text gives 187 cases (18%) with a sedative (p. 180). Table 11 totals 226 (22%) because it counts drugs. Table 9 sums to 188.
- Abstracts agree with the tables.

## Myth 2: drugs and violence. PATCHED `cl_gen_violence_three_ways` (18 anchors added, minor bump)
- **Boles & Miotto 2003** is a narrative review. It gives a drug-by-drug summary and a second-hand New York count of drug-related murders: 74% from the drug trade, 3% from drug effects.
- I patched the existing answer instead of writing a new one: the review fills the gap Goldstein named (no count of each type).
- The review's Table 1 marks were lost in the text layer, so I read them on the page image. The table marks cannabis both "pharmacological" and "none". It lists economic-compulsive violence only for cocaine and opioids, but the text (p. 160) says it applies to every drug without a legal market. The statement flags both.

Papers that added nothing: none.
