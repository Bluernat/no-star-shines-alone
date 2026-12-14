# Decisions

| ID | Date | Decision | Reason | By |
|---|---|---|---|---|
| DEC-001 | 2026-11-21 | A run survives if infected at T = 100, from 5 random initial infections, n = 10⁴ | At n = 10⁴, runs alive at t ≈ 20 were still alive at t = 1000, so T = 100 gives the same answer at a tenth of the cost. It measures whether the epidemic establishes, not the exp(Θ(n)) times of the theorems. | Bernat |
| DEC-002 | 2026-12-05 | Degree penalty: product form λ/(d_u d_v)^μ only | Keeps Section 5 to one model | Bernat |
| DEC-003 | 2026-12-06 | Run each process at 1.5 × its own λ₅₀ (Experiment 4b, later 1–2) | SIS and SIRS have different thresholds; one fixed λ puts them at different distances from it | Bernat |
| DEC-004 | 2026-12-14 | Keep the first version of Experiments 1–2 in the report | The rerun with the 1.5 λ₅₀ rule was not finished | Bernat |
| DEC-005 | 2026-12-14 | Merge the methods and results sections; details of the code in this repository | Shorter report | Bernat |

Details in `PROMPTS/2026-11-20-part3b-setup.md` (DEC-001) and
`PROMPTS/2026-12-03-interventions.md` (the others).
