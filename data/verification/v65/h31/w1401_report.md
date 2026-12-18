# Writer 1401, batch h31 (2026-12-18): report

## Myth 1: fentanyl in cocaine and meth on purpose (kelly_2025)
New answer `cl_fent_stimulant_lacing_myth` (fentanyl-and-analogues, section 10, very low, m-stories; pages fentanyl-and-analogues, cocaine, methamphetamine). 13 anchors, PMC HTML. The finder's note said "some had heard" of deliberate lacing. The paper says 24 of 30 (80%) had heard of it, and none knew of it first-hand. The answer gives the 80%. Watch for a second "96.7%" in the paper: that is the share who believe fentanyl is put into drugs on purpose in general, for example into pain pills. The answer keeps it apart from the stimulant finding. The drug-checking figures (21.5% of cocaine samples, 8.9% of meth samples) come from the paper's Introduction and are marked second-hand. One limit is in the answer: the authors say participants may have kept back beliefs that seemed risky to share, such as deliberate adding.

## Myth 2: police busts and overdose (kral_2025)
`cl_gen_drug_busts_overdoses` (Indianapolis, ray_2023) already answers this myth, so this is a patch, not a new answer: `patch_v65_w1401.json`. It adds 10 anchors and widens the statement, plain paragraph, population, exposure, comparator, outcome, magnitude and grade notes to cover two cities. Status changes from single-study to replicated: two cities, two different teams. Certainty stays very low. The dry run is clean. My lines entry for this claim replaces the w937 entry (s04), with a new question and new cards.

Where the paper disagrees with itself:
- The abstract counts 2653 seizure events; the Results section says 2674. The answer gives both.
- Results paragraph 1 says "713 deaths (37.9%)" of 1833. That works out to 38.9% (editors' calculation), so the number is not used.
- For fentanyl deaths, the 100 m results are not significant, and the day-1 model did not converge. The answer says so.

The paper gives no funding statement.

## Myth 3: opioid marketing to children (yakubi_2022)
New answer `cl_opi_marketing_children` (prescription-opioids, section 10, low, m-opioids). It leans on `cl_opi_marketing_deaths` (marketing to doctors) but does not repeat it. 13 anchors and one quotation ("reach early").

The abstract says companies "sought to recruit coaches and school nurses to encourage opioid use by children". The body text is narrower:
- Coaches were named as a channel for a message about pain.
- The school-nurse programme was presented publicly as being about prescription drug abuse, while Janssen's own documents filed it as unbranded pain marketing.
- The body describes Growing Pains as encouraging young people to seek help for pain, with a page on talking with health care providers. It quotes no request for medication.

The answer uses the body's wording.

## Checks
- Anchor check: 26 + 10 anchors, 0 to fix.
- Claims and the patched claim are valid against the schema.
- 3 slim cards pass `check_card.py`.
- The builder script for the patch is `w1401_mkpatch.py`.
