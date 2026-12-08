# Writer 1071, batch h11 (rest of the myth list, batch 11; 8 December 2026): your task

Read `data/verification/v65/ROLE-writer.md` first: it is your whole rulebook. Then `data/verification/v65/h11/_common.md` (paths, files,
hand-over; N = 1071 there). Then this file. Date to write: 2026-12-08. Every answer's lines list in `pages` every drug page it bears on (v65_publish places the question on each).
For each myth, first search `data/claims/*.json` for answers on the same thing (ids, statements): patch, never repeat.

## Myth 1: "Is laughing gas harmless because dentists use it?"
- Papers: Tshagharyan et al. 2025 (`tshagharyan_2025`; Neurological Research and Practice, neurological disorders caused by recreational nitrous oxide)
  and Chiew et al. 2022 (`chiew_2022`; Internal Medicine Journal, "Just 'nanging' around", likely an Australian case series or review). The site has
  `cl_n2o_nerve_damage`, `cl_n2o_harms_beyond_nerves`: read them. PATCH `cl_n2o_nerve_damage` with what these add, or NEW `cl_n2o_dentist_vs_recreational`
  if they carry the difference between brief medical use and heavy repeated recreational use that the present answers cannot (what was found, in whom,
  how many, how the harm comes about, recovery as reported). Case series are not rates: say so. `myth_section`: `m-everyday`; pages: nitrous-oxide.
## Myth 2: "Can laughing gas kill you?"
- Paper: Wagner et al. 1992 (`wagner_1992`; Journal of Forensic Sciences, asphyxial deaths from the recreational use of nitrous oxide). NEW `cl_n2o_deaths`:
  how many deaths, the circumstances as the paper gives them (for example a closed space or a bag over the head, lack of oxygen), in whom, and the limits
  (a small forensic series from one area and era). Risk facts only, never how to use. `myth_section`: `m-everyday`; pages: nitrous-oxide.
