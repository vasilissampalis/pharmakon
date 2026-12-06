# Writer 944, batch s05, 6 December 2026

## Myth 1: "How often are 'spiked' drinks really spiked?" (patch `cl_ghb_drink_spiking`, 0.1.3 to 0.2.0)
- Adds 7 anchors from Quigley et al. 2009 (pp. 222–228): 9 of 97 cases judged plausible (5 alcohol, 4 drugs); no sedative put in a pub or club drink; no ketamine or flunitrazepam; the one GHB case was in a private home; 28 in 100 had illicit drugs; 35 in 100 still believed they had been spiked; the authors' limits.
- The lines' `q` is now the myth's wording. The old question is kept in `ways`. Editor: keep the old wording as another way in `questions.json`?
- The abstract's "four" drug cases include one where the person said she knowingly took ecstasy but GHB was found (Table 1, Box 1). I wrote "a drug the person said they had not taken".
- The bump makes a second "0.2.0" in the changelog: a checker entry already carries that label.

## Myth 2: new `cl_can_medical_laws_overdoses` (section 14, very low, relation insufficient-evidence, status mixed)
- 5 anchors from Bachhuber 2014 (PDF pp. 1–5) and 4 from Shover 2019 (pp. 12624–12626).
- Not in either abstract: the raw death rates were higher in law states throughout 1999–2010 (Bachhuber Figure 1), and the result weakened to borderline once state trends were allowed for. Both are in the answer.
- Status `mixed` is my choice (a reproduced result, then the opposite sign). Editor to confirm. Both question wordings are in `ways`.

## Patch: bath salts (`cl_cath_bath_salts_zombie`, 0.3.2 to 0.4.0)
- Adds 8 anchors from Prosser & Nelson 2012 (pp. 33–42). Everything from it is marked second-hand.
- Three of its four clinical series appear to be the ones Karila cites (28%, Scottish, 66%), so status stays single study. Editor to decide.
- Page disagreement in Table 3 (p. 37): the printed cardiac total is 293, but the column adds up to 232. The cells count effects, not people (44 psychiatric effects in 35 patients), so no share is taken from that table.
- No cannibalism, biting or violence anywhere in its ten pages.

## Cards
Slim cards: `sc_quigley_2009`, `sc_bachhuber_2014`, `sc_shover_2019`, `sc_prosser_2012`. One warning is left: "User" in a section heading of the paper.

No paper added nothing.

## Fix pass after checker 948 (6 December 2026)
- I took every correction (c948_applied.json). Text changes are in `patch_v65_w944_fix.json` (dry-run clean):
  - Bath salts statement: the search sentence now says only what the search passage gives.
  - Bath salts statement: the sentence on human pharmacokinetic data is gone (no anchor carries it now).
  - Bath salts statement: "people may not know what they took" now rests on the Table 4 footnote.
  - Drink spiking: no text change.
- Lines: I kept the checker's fixes (how, rate, cards). I added one new bath salts card in place of the removed one (other drugs taken too; carried by `but` and `rate`). The `v` values follow the new versions.
- The medical cannabis claim is now 0.2.1, with the restored anchors and no change of text. I checked the statement, magnitude and plain against the corrected anchors. The comment on wide intervals already applied only to recreational and low-THC laws.

### Restored (unchecked, for a whole-page re-check)
1. `cl_ghb_drink_spiking`, Quigley p. 228, Conclusion: spiking occurred but was rare, and alcohol is the likely agent.
2. `cl_cath_bath_salts_zombie`, Prosser p. 37, Table 4 and its footnote.
3. `cl_cath_bath_salts_zombie`, Prosser pp. 33–42: editors' reading of the whole text, no cannibalism. Needs all ten pages.
4. `cl_can_medical_laws_overdoses`, Bachhuber PDF p. 2: the models' four covariates.
5. `cl_can_medical_laws_overdoses`, Bachhuber PDF p. 5: further limitations and conclusions.
