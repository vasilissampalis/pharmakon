# Writer 1451, batch h32 (18 December 2026)

**Myth 1, drink spiking and GHB (dalaker_2024): a patch, not a new answer.** `cl_ghb_drink_spiking` ("Is GHB the usual 'date rape drug'?") already answers this myth from UK, Australian and review data. `patch_v65_w1451.json` adds 13 anchors from the Oslo series (100 people, 2018 to 2019): GHB found in no one, a drug the person had not reported in 15, alcohol in 69, 6 sent to hospital, no deaths. The patch also covers the limits: sexual assault cases were left out, the drug panel was limited, and the time since exposure differed between groups. It follows the new data through the statement, population, outcome, magnitude, plain text and grade notes. Certainty stays very low and status stays replicated. It bumps the claim by a minor version, from 0.5.2. In the lines I kept the published q, added the myth's wording as a third "way" and rewrote the short line and two how-points around Oslo. I added "general" to the pages and gave 8 new cards across 4 pages.

**Myth 2 (tucker_2018): new `cl_gen_tainted_supplements`**, 15 anchors, very low, single-study, m-everyday, page general. Erratum read (PMC6324358): it fixes two drug spellings, a figure key and an affiliation, and touches no number I used. Note: the abstract names 146 companies, but the Results text says 147. I did not use either figure.

**Myth 3 (hughes_2014): new `cl_alc_bar_serves_drunk`**, 13 anchors, very low, single-study, m-policy, page alcohol. The paper itself does not name the city: the answer says "a city centre in North West England" (notes.md says Liverpool). Table 1's rows count 72 venues, not 73. I left out the 5 to 7 markers row (94.1% of 16 does not come out to a whole number of venues).

**Dalaker discrepancy:** p for time since exposure is 0.02 in the text and 0.033 in Table 1's note; both are given.

**Checks:** anchor check 41 of 41 clean; claims and patched claim valid against the schema; patch dry-run clean; 3 slim cards pass check_card. No paper added nothing.
