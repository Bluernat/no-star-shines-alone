# Source record

Use this file for papers, books, datasets, and software documentation that
matter to the project. A search result or AI suggestion is only a **lead** until
a group member has opened and checked the source.

Suggested statuses are `LEAD`, `CHECKED`, `USED`, and `REJECTED`.

## Quick index

| ID | Short name | Type | Status | Main use |
|---|---|---|---|---|
| SRC-001 | Chatterjee–Durrett 2009 | paper | LEAD | SIS exponential survival on power-law graphs / stars |
| SRC-002 | Lam–Nguyen–Yang 2024 | paper | LEAD | sharp SIRS survival time on a star |
| SRC-003 | Friedrich–Göbel–Klodt–Krejca–Pappik 2024 | paper | LEAD | SIRS survival time via expansion |
| SRC-004 | Lam–Nguyen 2026 | paper | LEAD | SIRS supercriticality on random networks |
| SRC-005 | *(reserved — unidentified)* | — | — | the sheet cites [5] but lists no [5] |
| SRC-006 | Ferreira–Sander–Pastor-Satorras 2016 | paper | LEAD | hub vs. collective epidemic activation |
| SRC-007 | Hulshof–Jorritsma–Komjáthy 2020 | paper | LEAD | simulation approach for interventions / second peak |
| SRC-008 | He–Dhara–Mukherjee 2026 | paper | CHECKED (AI, student to confirm) | SIRS threshold zero for τ > 2; hierarchical stars |
| SRC-009 | Mountford–Mourrat–Valesin–Yao 2016 | paper | CHECKED (AI, student to confirm) | SIS on power-law CM survives exp(cn) for every λ > 0 |

**Numbering.** `SRC-00n` mirrors the reference number `[n]` used in
`project-sheet.pdf`. The sheet's reference list has no `[5]`, although its text
on p. 4 cites one, so SRC-005 is deliberately left blank. The committed source
PDFs (`SRC-00n.pdf`) use the same numbering.

## Entry template

### SRC-___ — Short name

- **Status:** LEAD / CHECKED / USED / REJECTED
- **Full citation or dataset/software name:**
- **Stable link, DOI, or version:**
- **Checked by and date:**
- **Exact relevant location:** theorem, section, page, table, or documentation heading
- **What it supports:**
- **What it does not support or important limitations:**
- **Where it is used in the report or code:**
- **Related prompt log:**

For a dataset, also record the provider, licence or terms, access date, exact
files used, and any restrictions. More detailed data provenance belongs in
`DATA.md`.

---

## Sources

### SRC-001 — Chatterjee–Durrett 2009

- **Status:** LEAD
- **Full citation:** Chatterjee, S. and Durrett, R. (2009). Contact processes on random graphs with power law degree distributions have critical value zero. *Annals of Probability* 37, 2332–2356.
- **Stable link, DOI, or version:** link given in `project-sheet.pdf`, not yet independently verified by the group
- **Checked by and date:** not yet checked
- **Exact relevant location:** Lemma 1.1 is flagged in the project sheet as the model for the §1 heuristic
- **What it supports:** exponential-in-λ²K lower bound on SIS survival time on a star / power-law graph
- **What it does not support or important limitations:** not yet assessed
- **Where it is used in the report or code:** not yet used
- **Related prompt log:** `AI/PROMPTS/2026-10-08-repo-scaffold.md`

### SRC-002 — Lam–Nguyen–Yang 2024

- **Status:** LEAD
- **Full citation:** Lam, P., Nguyen, O. and Yang, I. (2024). Optimal bound for survival time of the SIRS process on star graphs. arXiv:2412.21138.
- **Stable link, DOI, or version:** arXiv:2412.21138 (not yet independently verified)
- **Checked by and date:** not yet checked
- **Exact relevant location:** the sharp `E[τ]` formula quoted in `project-sheet.pdf` eq. (2)
- **What it supports:** polynomial-in-K SIRS survival time on a star, and the "rounds" heuristic with failure probability `(λ²K)^{-η}`
- **What it does not support or important limitations:** not yet assessed
- **Where it is used in the report or code:** not yet used
- **Related prompt log:** `AI/PROMPTS/2026-10-08-repo-scaffold.md`

### SRC-003 — Friedrich–Göbel–Klodt–Krejca–Pappik 2024

- **Status:** LEAD
- **Full citation:** Friedrich, T., Göbel, A., Klodt, N., Krejca, M.S. and Pappik, M. (2024). Analysis of the survival time of the SIRS process via expansion. *Electronic Journal of Probability* 29, 1–29.
- **Stable link, DOI, or version:** not yet independently verified
- **Checked by and date:** not yet checked
- **Exact relevant location:** relevant to §3(a) if the group chooses the expander extension
- **What it supports:** exponential SIRS survival time on sufficiently good expander graphs
- **What it does not support or important limitations:** not yet assessed
- **Where it is used in the report or code:** not yet used
- **Related prompt log:** `AI/PROMPTS/2026-10-08-repo-scaffold.md`

### SRC-004 — Lam–Nguyen 2026

- **Status:** LEAD
- **Full citation:** Lam, P. and Nguyen, O. (2026). Supercriticality of the SIRS on random networks. arXiv:2604.28150.
- **Stable link, DOI, or version:** arXiv:2604.28150 (not yet independently verified)
- **Checked by and date:** not yet checked
- **Exact relevant location:** relevant to §3(b) if the group chooses the power-law/configuration-model extension
- **What it supports:** SIRS can be supercritical for every fixed λ, η on sufficiently heavy-tailed random networks
- **What it does not support or important limitations:** not yet assessed
- **Where it is used in the report or code:** not yet used
- **Related prompt log:** `AI/PROMPTS/2026-10-08-repo-scaffold.md`

### SRC-005 — reserved (unidentified reference in the project sheet)

- **Status:** *not identified*
- **Full citation or dataset/software name:** unknown. `project-sheet.pdf` p. 4 cites
  "[5]" — "For another example where individual stars cease to be the right sustaining
  structure and a high-degree core becomes important, have a look at [5]. The model
  there is different—the contact process is penalised at high-degree vertices" — but no
  `[5]` appears in the sheet's reference list.
- **Stable link, DOI, or version:** —
- **Checked by and date:** —
- **Exact relevant location:** —
- **What it supports:** per the sheet, a comparison model for §3(b): a contact process
  in which infection is penalised at high-degree vertices, where a high-degree core
  rather than a single star sustains the infection.
- **What it does not support or important limitations:** —
- **Where it is used in the report or code:** not used
- **Related prompt log:** —

**Open question for the group.** A likely candidate is Bartha, Z., Komjáthy, J. and
Valesin, D. (2026), *Degree-penalized contact processes*, Forum of Mathematics Sigma
**14**, e6, DOI 10.1017/fms.2025.10144 (arXiv:2310.07040): the model matches the sheet's
description and Komjáthy designed this project. **This identification is unverified** —
ask the lecturer before filling this entry in. Do not reuse SRC-005 for any other source.

### SRC-006 — Ferreira–Sander–Pastor-Satorras 2016

- **Status:** LEAD
- **Full citation:** Ferreira, S.C., Sander, R.S. and Pastor-Satorras, R. (2016). Collective versus hub activation of epidemic phases on networks. *Physical Review E* 93, 032314.
- **Stable link, DOI, or version:** not yet independently verified
- **Checked by and date:** not yet checked
- **Exact relevant location:** relevant to §3(c) if the group chooses the hub-vs-collective-activation extension
- **What it supports:** comparison of hub-localized vs. collective epidemic survival mechanisms
- **What it does not support or important limitations:** not yet assessed
- **Where it is used in the report or code:** not yet used
- **Related prompt log:** `AI/PROMPTS/2026-10-08-repo-scaffold.md`

### SRC-007 — Hulshof–Jorritsma–Komjáthy 2020

- **Status:** LEAD
- **Full citation:** Hulshof, T., Jorritsma, J. and Komjáthy, J. (2020). Not all interventions are equal for the height of the second peak. *Chaos, Solitons & Fractals* 139, October 2020.
- **Stable link, DOI, or version:** not yet independently verified
- **Checked by and date:** not yet checked
- **Exact relevant location:** suggested in the project sheet as a simulation-methodology reference
- **What it supports:** simulation methodology for epidemic interventions
- **What it does not support or important limitations:** not yet assessed
- **Where it is used in the report or code:** not yet used
- **Related prompt log:** `AI/PROMPTS/2026-10-08-repo-scaffold.md`

### SRC-008 — He–Dhara–Mukherjee 2026

- **Status:** CHECKED by AI against the arXiv PDF; a group member should confirm
- **Full citation:** He, Z., Dhara, S. and Mukherjee, D. (2026). Waning immunity fails to restore a positive epidemic threshold on power-law networks. arXiv:2604.24684.
- **Stable link, DOI, or version:** https://arxiv.org/abs/2604.24684, v1 (27 Apr 2026)
- **Checked by and date:** Claude Code (AI), 2026-12-13
- **Exact relevant location and what it supports:**
  - Theorem 2.1: for all λ, ρ > 0 (ρ = our η), δ ∈ (0,1) and τ > 2, SIRS on the power-law configuration model started fully infected has P(T ≥ exp(n^{1−δ})) → 1. This is report Theorem 4.1.
  - Remark 3: a single initially infected vertex of degree ≥ n^ε suffices.
  - Definition 4.1: hierarchical star, a centre with ⌈k⌉ first-layer neighbours, each the centre of a star with ⌈k⌉ leaves.
  - Proposition 4.4: a hierarchical star of size k stays active for time exp(k^{min(ρ,λ,1)/1600}) w.h.p.
  - Proposition 5.1 and Remark 1: at least ⌈n^{1−δ}⌉ disjoint (n^ε, n^ε)-hierarchical stars, and diameter ≤ c log n (Lemma 6.1).
  - Section 2.5: proof outline.
- **What it does not support or important limitations:**
  - Survival is stretched-exponential, not exp(Θ(n)); Lam–Nguyen (SRC-004) give exp(Θ(n)) for τ ∈ (2,3).
  - It is a preprint.
- **Where it is used in the report or code:** report Section 4 (Theorem 4.1, "SIRS." paragraph, "Hierarchical stars" paragraph)
- **Related prompt log:** `AI/PROMPTS/2026-12-03-interventions.md` (2026-12-13 entry)

### SRC-009 — Mountford–Mourrat–Valesin–Yao 2016

- **Status:** CHECKED by AI against the arXiv HTML version (v1); a group member should confirm against the journal version
- **Full citation:** Mountford, T., Mourrat, J.-C., Valesin, D. and Yao, Q. (2016). Exponential extinction time of the contact process on finite graphs. Stochastic Processes and their Applications, 126(7):1974–2013.
- **Stable link, DOI, or version:** https://arxiv.org/abs/1203.2972, v1 (13 Mar 2012)
- **Checked by and date:** Claude Code (AI), 2026-12-13
- **Exact relevant location and what it supports:**
  - Theorem 1.4: for the contact process (SIS) on the configuration model with i.i.d. degrees, p supported on {3,4,...}, p(m) ~ c₀ m^{−a}, started fully infected: for any λ > 0 there is c > 0 with P(τ ≥ e^{cn}) → 1. Their a equals our τ.
  - Improves Chatterjee–Durrett's exp(n^{1−δ}).
- **What it does not support or important limitations:**
  - The proof is given only for a > 3; the paper states without proof that the theorem holds for all a > 2. For τ ∈ (2,3) the report instead uses Lam–Nguyen (SRC-004) plus Lemma 5.2.
  - Multigraph (loops and multi-edges allowed), not the erased graph.
- **Where it is used in the report or code:** report Section 4, "SIS." paragraph
- **Related prompt log:** `AI/PROMPTS/2026-12-03-interventions.md` (2026-12-13 entry)
