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
- Experiments 3, 4a, 4b in the report. Figures 4–6 redrawn with larger text on 2026-12-14
  from `results/figure_4/`, `results/figure_5/` and a local rerun of
  `code/infection_share.ipynb` (`results/figure_6/`).
- Experiments 1 and 2: the group keeps the first version in the report (decision of
  2026-12-14).

## In progress

- None.

## Blockers or open questions

- None blocking.

## Unverified claims or results

- SRC-008 (He–Dhara–Mukherjee) and SRC-009 (Mountford et al., Theorem 1.4) were checked
  by the AI only.
- The penalised core threshold μ = (3 − τ)/2 is a heuristic of ours (Section 5).

## Next three actions

1. A group member confirms SRC-008 and SRC-009.
2. The group writes the reflection in `AI/AI_USE_SUMMARY.md` and checks its wording.
3. Push this repository to GitHub so that the link in the report works.

## Files to open first

- `README.md`, `report/report.pdf`, `AI/EXPERIMENTS.md`
