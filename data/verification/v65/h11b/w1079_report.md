# Writer 1079, batch h11b (2026-12-08): "Is driving high safe, or safer than driving drunk?"

Paper: Simmons et al. (2022), journal version (pp. 1843–1856; page 1 is the published article, not an accepted manuscript). Tables 1–4 checked on rendered pages; supplements (Appendices A–H, incl. the alcohol-band subgroup tables G1–G6) not read.

## Where it went, and why
- Not into `cl_can_driving_crash_risk`: that answer is one crash-responsibility study (outcome: judged responsible; relation: does not detectably change). Simmons pools experiments (lane weaving, speed), not crashes, so it would change the answer's outcome and relation. Its statement already points to `cl_can_driving_skills`; its short line stays true untouched.
- `cl_can_driving_skills` (patch, minor → 0.2.0; 9 anchors): pooled cannabis-against-sober effects, the authors' indirect comparison with blood-alcohol bands, speed down vs alcohol up, limits. Rating stays very low.
- `cl_mix_cannabis_alcohol_driving` (patch, minor → 0.2.0; 5 anchors): combination against alcohol, cannabis and sober driving. It does not test additivity; it includes Hartman 2015 (already in the answer), so it is not independent. Rating very low and status mixed unchanged; short line reworded (lines file).

## Where the paper's text disagrees with its tables
- p. 1848 text: cannabis lowered speed "by approximately 0.3 SDs"; Table 1 gives g −0.176 to −0.205 (abstract agrees with the table). Table used.
- p. 1849, "Cannabis and alcohol versus cannabis" paragraph says "more detrimental … than alcohol alone"; Table 4 is against cannabis. Slip; table used.
- Abstract's "combination more detrimental than either" rests on k ≤ 4 with prediction intervals spanning zero widely (e.g. −1.045 to 2.006).

## For the editor
- Simulator-crash and hazard-RT results flip significance with the assumed pre–post correlation; stated at 0.5 with 0.0/0.9 where it matters.
- The "similar to low alcohol" comparison is indirect and its tables are in the supplement: anchored to the text only.
- Mix answer's verification status shows `metadata-verified` after the dry-run patch (tool behaviour); check.
