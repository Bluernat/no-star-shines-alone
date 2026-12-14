# Current status and handoff

- **Last updated:** 2026-12-14
- **Updated by:** Bernat, with Claude Code (creation of this repository)
- **Current branch:** main
- **Current stage:** final report

## Done and checked

- Theory sections of the report (star, configuration model, degree penalty) with
  citations checked against the papers.
- Simulators checked against exact small cases (`code/check_simulator.py`).
- λ₅₀ calibration (`results/lambda50/`).
- Experiments 3, 4a, 4b in the report.

## In progress

- Kaggle rerun of Experiments 1 and 2 with the final design
  (`code/kaggle_exp1_star_vs_network.py`, `code/kaggle_exp2_where_infection_sits.py`).
  When it finishes: replace Figures 2–3, the numbers in Sections 6.1–6.2, Table 3 rows
  1–2, and the sentences of the discussion that quote them.

## Blockers or open questions

- None blocking.

## Unverified claims or results

- SRC-008 (He–Dhara–Mukherjee) and SRC-009 (Mountford et al., Theorem 1.4) were checked
  by the AI only.
- The penalised core threshold μ = (3 − τ)/2 is a heuristic of ours (Section 5).

## Next three actions

1. Put the Kaggle results of Experiments 1 and 2 into the report.
2. A group member confirms SRC-008 and SRC-009.
3. The group writes the reflection in `AI/AI_USE_SUMMARY.md` and checks its wording.

## Files to open first

- `README.md`, `report/report.pdf`, `AI/EXPERIMENTS.md`
