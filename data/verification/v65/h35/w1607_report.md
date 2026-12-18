# Writer 1607, batch h35: report

Files: `data/claims/_incoming/v65_w1607.json` (2 new answers), `data/claims/_incoming/patch_v65_w1607.json` (patch,
dry-run clean, not applied), three slim cards (`_incoming/alcohol/sc_gawrylowicz_2017.json`,
`methamphetamine/sc_koncsol_2026.json`, `nitrous-oxide/sc_dawudi_2024.json`), `w1607_simple.json`, built by `w1607_make.py`.

**cl_alc_witness_misinformation** (gawrylowicz_2017; 18 anchors, one quote; section 5; m-everyday; page alcohol). A
randomised lab experiment, 83 people: alcohol after a filmed crime went with fewer planted false details repeated next day
(.30 and .27 against .50). Correct answers and confidence showed no significant difference. The paper's cited harms of
drinking before an event are stated as second-hand. Very low (high, down three). Relation "reduces" (randomised).
Reporting: Table 2's testified-misled proportions are the same as Table 1's misled proportions; 79 error degrees of
freedom for 82 people.

**cl_meth_street_purity** (koncsol_2026, the journal version; 20 anchors; section 10; m-stimulants; pages
methamphetamine, fentanyl-and-analogues, heroin, mdma, drug-checking). In samples bought as meth, 387 of 432 had
nothing else detected, with a mean purity of 78.2%. Meth was found in 8.5% of samples expected to be fentanyl, 16.4%
heroin and 14.0% MDMA/MDA. Very low. Three places where the paper disagrees with itself, stated in the answer: the
highlights give 72% against 78.2%; the text gives n = 172 and Table 3 gives 145; the text swaps the SDs of fentanyl and
heroin against Table 3 (the table is used).

**Patch to cl_n2o_nerve_damage** (dawudi_2024; 10 anchors; bump minor; rating and status unchanged). In 20-to-25-year-olds
in Greater Paris, nitrous oxide-linked spinal-cord and nerve disease had higher rates than two similar diseases. The
patch also states that the rates across all adults stayed under 1 per 100,000, the disability and poor recovery, and the
authors' limits. Paper inconsistencies, stated: cases were collected "from 2018" but none was detected before late 2019;
143/178 is given both for those admitted and for the 2021 cases; the area counts sum to 198 (29/181 is printed as 6%).
The text read holds no funding or conflict statement. The lines replace the old entry. The new question uses the myth's
wording. Two new cards are given; the six existing cards still stand (the editor decides whether to keep them).

Checks: anchor check 48/48 clean; claims and patched claim schema-valid; cards pass check_card.py.
