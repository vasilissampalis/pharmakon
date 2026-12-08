# Writer 1060, batch h10 (8 December 2026)

**Myth 1.** Patch to `cl_xc_psychedelics_mental_health` (0.5.0, minor), five anchors from Shalit et al. (2019),
NESARC-III, 36,309 adults. Its "hallucinogens" also count PCP, dextromethorphan, salvia and anticholinergics, so it
stands beside the NSDUH analyses, not pooled: lifetime use 9.32%; every disorder commoner before adjustment;
after it, nothing for depressive, manic, anxiety or eating disorders or PTSD, but personality disorders 2.10
(1.81–2.44), other substance use disorders and a past suicide attempt 1.49 (1.21–1.85). Disagreement: the abstract
lists PTSD 1.86 under hallucinogen *use*; Table 5 (PDF p. 36) gives it for use *disorder* (0.92, 0.74–1.15 for use).
The table wins. Psychosis was not measured.

**Myth 2.** Patch to `cl_lsd_stays_in_body` (0.1.4, minor), four anchors from Dolder et al. (2017): 24 adults at 100 µg
and the same 16 at 200 µg remeasured; modelled peaks 1.3 and 3.1 ng/mL at 1.4 and 1.5 h, half-life 2.6 h at both,
linear elimination to 12 h, measurable at 24 h in 1 of 24 and 15 of 16; effects follow concentration within a person,
not across people; no acute tolerance. No tissue or spinal sampling. Disagreements: modelled 2.6 h against 3.6 h
measured in 2016; abstract duration after 200 µg (11.6 ± 1.7 h) against Results (11.2 ± 4.2 h), Results used. Status
now replicated-same-team.

**Myth 3.** New `cl_lsd_psychosis` (section 6, draft, very low, ten anchors) from Hinkle et al. (2024) and Strassman
(1984); leans on, without repeating, `cl_xc_research_safety` and `cl_lsd_emergency`. Strassman's Table 1 reads
0.8–1.8/1000 on the page image where the text layer gives 0.5–1.8; the image wins, and the claim says so.

**Cards:** first-pass cards for all four papers; none existed before. **Editor:** the myth 1 lines keep `mescaline`
in `pages` (the task named lsd and psilocybin; the answer already stands there). Anchor check 19/0; dry-run, schema and
cards clean. No filter stopped a step.

## Fix pass, checker 1068 (8 December 2026)

Corrections followed through into statement, plain, magnitude, limits, grade notes, lines and cards
(`patch_v65_w1060b.json`, applied; claims now 0.6.2, 0.3.1, 0.2.1). Dolder's cardiovascular equilibration half-lives
checked at Table 2 (p. 1226): 13 to 53 min across doses, 13 to 34 min at 200 µg only — now in the magnitude. "No urine
sample" corrected: LSD was measured in plasma only, urine being used for drug and pregnancy screening. The earlier
report's year, which is not on the cited pages, is gone.

**Restored (table, page picture):** Hinkle Table 1 outpatient psychotic-disorder and HPPD cells (1 of 97 on LSD, 1 of
618 on psilocybin early, 1 of 118 delayed; HPPD 0 in every cell with data) from PDF p. 6 at 200 dpi; Strassman Table 1
questionnaire rows (psychosis 0.8–1.8/1000, suicide attempts 0–1.2/1000, psychosis 9/1000, suicide 0.7/1000) from
p. 583 at 600 dpi. Also restored from the text: Shalit's abstract attributing the PTSD odds ratio to hallucinogen use
(PDF p. 3) and its authors' view that personality traits probably predate use (PDF p. 19).

**Not restored:** the fraction of previously ill people in Strassman's 9/1000 row — at 600 dpi the glyph is illegible,
so the claim, lines and card now say only that a share was described as previously ill. "No databases or search rules
described" is kept as the editors' reading of the pages read. Three removed cards replaced, so each answer again has
two per page.
