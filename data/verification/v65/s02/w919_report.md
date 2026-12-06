# Writer 919, batch s02: report (2026-12-06)

## What each answer rests on
- **cl_alc_brain_volume (new)**: Daviet et al. 2022 alone (UK Biobank, 36,678 people, one scan each; 7 anchors). It is an association only. "Years of ageing" is given as the authors' own benchmark.
- **cl_alc_red_wine_resveratrol (new)**: Semba et al. 2014 alone (783 older adults in Chianti; 5 anchors). Relation is `insufficient-evidence`: no association was found, which does not show there is no effect.
- **cl_alc_brain_cells (patch, minor)**: 4 anchors from Harper 2009, all second-hand review context: nerve-cell loss in particular brain regions, thiamine deficiency as the main cause in the author's view, and partial recovery with abstinence. The rating is unchanged.
- **cl_alc_low_volume_mortality (patch, minor)**: 4 anchors from Fillmore et al. 2007, giving the number of studies with each abstainer error (47 of 54 had at least one, editors' sum) and the 7 studies that had neither. The rating is unchanged.

## Where a page disagrees with the prep, an abstract or the text
- **harper_2009**: PDF page 1 is printed p. 136 (it carries the abstract). It is not a cover. PDF page 6 is blank. I relabelled the scratch text files so that pN = printed page N (originals are in `/home/claude/v65-scratch/s02/harper_orig_labels/`). Checkers must use the relabelled files.
- **fillmore_2007**: this is a commentary. It prints **no pooled relative risks** with or without the error. The task expected those, but only study counts are available. The figures are in Fillmore et al. 2006, which is not in the folder.
- **daviet_2022**: the text (PDF p. 4) gives the white-matter change from 2 to 3 units as "1.28" SD. Table 2 gives −0.129. I used the table. The paper does not say that UK Biobank participants are volunteers, so "volunteers" was not written.
- **semba_2014**: the abstract gives 34.3% deaths, the text 34.2% (268/783 = 34.2%). The text compares "782" measured people with "273" unmeasured, but 1,155 − 783 = 372. The abstract says there was no association with existing cardiovascular disease, yet Table 1 shows coronary artery disease differing across quartiles (P = .03, with no steady pattern).

## Papers adding nothing
- stockwell_2016: not used (no PDF), as the task says.
