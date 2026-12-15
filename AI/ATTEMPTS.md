# Attempts

Approaches that failed, were corrected, or were not used. Details in the linked records.

| ID | Date | Attempt | Outcome | Record |
|---|---|---|---|---|
| ATT-001 | 2026-11-12 | Round-failure test of the SIRS star heuristic; the AI's critique misread the role of η | Davide corrected it; η is the rate of losing immunity | `2026-11-12-round-failure-probability.md` |
| ATT-002 | 2026-12-04 | Error bars of the λ₅₀(n) slope from per-point binomial fits | Too small by 2–10×, since they ignore variation between graphs; replaced by the scatter of the log–log fit | `2026-12-03-interventions.md` |
| ATT-003 | 2026-12-04 | Exponent β of λ₅₀ ∝ n^α against a star heuristic β ≈ max(1 − 2μ, 0) | Matches trend and scale, not details; no sharp kink at these sizes. Not in the report | `2026-12-03-interventions.md` |
| ATT-004 | 2026-12-13 | Report said penalised SIS dies in time O(log n) | Not what the paper proves; the report now states the polynomial bound | `2026-12-03-interventions.md` |
| ATT-005 | 2026-12-13 | Bartha et al. Thm 2.3(a) cited for unpenalised SIS | Needs μ > 0; replaced by Mountford et al. Thm 1.4 (SRC-009) | `2026-12-03-interventions.md` |
| ATT-006 | 2026-12-09 | Rerun of Experiments 1–2 with every process at 1.5 λ₅₀ | Not finished; the report keeps the first version (DEC-004) | `2026-12-03-interventions.md` |
| ATT-007 | after 2026-12-07 | Rerun of Experiment 4a with T = 3000 and a finer μ grid | Not used; Figure 5 uses the earlier run (`results/figure_5/`) | — |
