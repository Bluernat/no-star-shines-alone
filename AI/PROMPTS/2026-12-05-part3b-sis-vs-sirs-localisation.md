# Session: Part 3(b) — where the infection sits, SIS vs. SIRS (SIS λ\* and localisation runs)

- **Date:** 2026-12-05
- **Participating student:** Ian
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Opus 5.5 (claude-opus-5-5)
- **Branch:** `ian-part3b`
- **Files affected:** `code/sis_lambda_star.py` (new), `code/localisation_sis_vs_sirs.py` (new),
  `results/sis_lambda_star/` (`scan.csv`, `lambda_star.csv`, `survival_vs_lambda.png`),
  `results/localisation/` (`rho_by_degree.csv`, `cum_share.csv`, `distance_share.csv`,
  `localisation_lambda_star.png`, `localisation_larger_lambda.png`), `AI/EXPERIMENTS.md`
  (EXP-S01-CM, EXP-S02-CM)
- **Purpose:** a figure showing where the infection is localised, for both SIRS and SIS.
- **Earlier records:** `2026-11-20-part3b-item6-infection-by-degree.md`,
  `2026-11-20-part3b-item7-where-infection-sits.md` (SIRS), `2026-12-03-part3b-item3-sis-network-vs-star.md`
  (SIS simulator).
- **Scope of this record:** the session up to the localisation runs. The later prompts of
  the same session (report draft and its one-row figure) are not covered here, at Ian's
  request.

## Prompts

> I have to plot something that shows where the infection si localised both for SIRS and for SIS, do we have that already? If not can we do it?

The AI found that SIRS already has items 6 (ρ(d) against degree) and 7 (share of infected
vertices in top-k hub sets), and that nothing exists for SIS on the configuration model.
It proposed an SIS version and asked which plot and which λ.

> Is there any other way to plot it

The AI listed options: cumulative share of infected time by degree rank, share of infected
time by distance from the largest hub, a raster of one run, and participation ratio PR/n
against n.

> What do you think out of all of this is best for the report? Which shows the difference between SIS and SIRS better?

The AI recommended the cumulative share curve with ρ(d)/maximum as companion, and argued
that the comparison must be at each model's own λ\* rather than at equal λ; it predicted
(heuristically) that SIS would be more hub-concentrated near threshold. It proposed a
SIS λ\* scan first.

> Yes do it

The AI wrote and ran the SIS λ\* scan (EXP-S01-CM).

> yes let's do b

Ian chose option (b) for the larger SIS λ: same ratio λ/λ\* as the SIRS (η = 1) runs.
The AI wrote and ran the localisation comparison (EXP-S02-CM).

## What the AI contributed

- `code/sis_lambda_star.py`: SIS λ\* at n = 10⁴, τ ∈ {2.5, 3.3}, same protocol and same
  logistic fit/bootstrap as item 9 (functions imported from `item9_threshold_vs_n.py`);
  coarse grid then 7+ fine points. Seed `[13, n, round(100τ), 999, round(10⁴λ), g, r]`.
  Result: λ\* = 0.161 [0.153, 0.168] (τ = 2.5), 0.398 [0.388, 0.408] (τ = 3.3), vs. SIRS
  η = 1: 0.177, 0.487 (EXP-I11-CM). The AI flagged that at τ = 2.5 the survival curve is
  wide and not logistic, so the bootstrap interval understates the uncertainty.
- `code/localisation_sis_vs_sirs.py`: SIS at λ\* and at λ\* × (SIRS ratio) = 0.381
  (τ = 2.5), 0.529 (τ = 3.3); SIRS (η = 1, 0.2) at the item 6 λ, using item 6's
  `runs_on_graph` with its seeds (so the runs are exactly item 6's). Three observables per
  surviving run: ρ(d)/maximum, cumulative share of infected time by degree rank, share of
  infected time by distance from the largest hub. SIS seed `[round(100τ), 999, round(1000λ), g, r]`.
- Result reported by the AI: SIS and SIRS look almost the same in all three views. Near
  λ\*, SIS puts slightly more of the infected time on the top 1 % of vertices (5.2 % vs.
  4.3 % at τ = 2.5; 3.6 % vs. 3.0 % at τ = 3.3); at the larger λ no difference. The AI's
  earlier prediction (SIS clearly more hub-concentrated) is not supported. Possible
  artefact flagged: pooling surviving runs over graphs (survival per graph not recorded).
- Entries EXP-S01-CM and EXP-S02-CM in `AI/EXPERIMENTS.md` (before and after running).

## How this was checked

- SIRS runs reproduce `results/item6/infection_by_degree.csv` in all 80 degree bins (same
  number of surviving runs, ρ within 10⁻⁴; the empty bin of EXP-I08-CM is empty again).
- SIS: mean ρ_v equals the time average of I(t)/n in every surviving run (assertion).
- λ\* scan: T_max check (survival at T_max/2 vs. T_max) passes on the fine grid; logistic
  fit and log-linear interpolation agree within 0.002 (τ = 2.5), 0.013 (τ = 3.3).
- First localisation run stopped on a wrong assumption of the AI (distance from the hub
  ≤ 8; τ = 3.3 graphs reach 9); fixed and rerun. The AI looked at the figures for plotting
  errors.
- Environment: Python 3.14.0, NumPy 2.5.3, Numba 0.68.1; Ian's laptop, 6 threads.

## Accepted, rejected, or modified

- Ian chose the larger SIS λ (option (b)). Results not yet reviewed by Ian, Bernat or Davide.

## Related commit / pull request

- not yet committed
