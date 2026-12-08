# Writer 1074, batch h11 (2026-12-08)

## Myth 1 -> NEW `cl_can_driving_crash_risk` (11 anchors)
Brubacher et al. 2019 only. PDF p. 1 shows an **accepted manuscript**; PDF pages cited. New, not a patch: the existing answers carry pooled odds (`cl_mix_cannabis_driving_alone`), lab skills (`cl_can_driving_skills`, `cl_can_thc_impairment_duration`) and the combination (`cl_mix_cannabis_alcohol_driving`), none blood-THC bands against alcohol in the same drivers; they are named by id, not repeated.
- Abstract and key points say "no increased risk" below 5 ng/mL; Table 3 gives non-significant adjusted ORs (1.09, 1.16, 1.74) with wide intervals: the answer says "not detectably" and gives the power limit (20 drivers against 51 planned).
- Manuscript table inconsistencies: Table 2's two cannabis-with-alcohol rows are identical (24/21/1/2), as are Table 3's two interaction rows (n = 22, 95.5%); Table 1's Fraser and Vancouver Island rows are identical (319/161/98/60) while Table 3 gives 259 and 250. Likely copying errors; no figure used depends on them (Table 2's is named in the answer).
- No funding statement on the manuscript pages. Simmons 2022 not read (mis-saved).

## Myth 2 -> NEW `cl_can_legal_more_use` (12 anchors)
Hall & Lynskey 2020 and Assanangkornchai et al. 2023, both narrative reviews: second-hand, `draft`. Covers adult use and use disorder; youth points to `cl_can_legal_young_people` and `cl_can_legal_teens`.
- Both cite the same Cerdá et al. 2020 NSDUH analysis (Hall ref. 81, Assanangkornchai ref. 16): counted once.
- Assanangkornchai prints "5.65–7.10%" without saying from–to; read as from–to, said so.
- Assanangkornchai calls the YRBS study 1993–2017, but its ref. 14 is Anderson et al. 2021 (1993–2019); not used.
- Thailand named in the introduction only, no data; said so.

No patches (patch file `[]`). No automatic filter stopped anything.

## Fix pass (checker 1075)
Applied: "judged responsible", never "caused", through `cl_can_driving_crash_risk` statement, plain, reasoning, short line and card 2; the 5.65–7.10 / 0.90–1.23 ranges worded as printed (no from–to reading, editors' change figures removed) in `cl_can_legal_more_use` plain and magnitude; the limits sentence now names each review's own words on the short time.

### Restored
- `cl_can_legal_more_use`, new anchor hall_2020 p. 182 (Health effects ..., 1st paragraph): "about five years ago" in Washington State and Colorado, "probably too short a period to judge the full effects". The checker cut it as not in the packet, but the page carries it; the limits sentence uses it.

No disagreements.
