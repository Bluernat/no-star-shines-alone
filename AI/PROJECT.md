# Project

WI4465 Advanced Topics in Probability, Project 1 (`project-sheet.pdf`).
Group: Bernat Cots, Davide Lauro (Dada), Ian Fontana Rava.

## Question

On a star, a hub keeps SIS alive for time exp(cλ²K). Does this still work under SIRS,
where recovered vertices are immune for a while? If not, what keeps SIRS alive on a
heavy-tailed network?

## Scope

- Parts 1–2 of the sheet: SIS and SIRS on a star (simulation and heuristics).
- Extension (b): SIRS on the power-law configuration model, plus the degree penalty
  λ/(d_u d_v)^μ and removal of hubs.

## Conventions

- Exact continuous-time simulation (Gillespie). Recovery rate 1, infection rate λ per
  edge, loss of immunity at rate η. SIS = SIRS with η = 10⁶.
- Degrees: P(D ≥ m) = (m − 2)^(−(τ−1)), minimum degree 3, erased configuration model.
- Extinction time: first time with no infected vertex. Runs alive at the cap are censored.
- λ₅₀: λ at which half of the runs survive to T = 1000 (n = 10⁴, 5 random initial infections).

## Where things are

- Report: `report/report.tex`, `report/report.pdf`.
- Code, and how to redraw each figure: `README.md`.
- Experiments: `EXPERIMENTS.md`. Sources: `SOURCES.md`. AI use: `AI_USE_SUMMARY.md`.
