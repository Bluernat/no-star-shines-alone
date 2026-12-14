# Experiment record — optional simulation module

Use this file for a simulation-heavy project. Write the important choices down
before running a large experiment, then add the result afterwards. This helps
separate a planned test from a story invented after seeing the plot.

Use IDs `EXP-001`, `EXP-002`, and so on.

## Experiment index

The experiments of Section 6 of the report. The exploratory experiments before the report
(EXP-001 to EXP-011 on stars, EXP-I01 to EXP-I12 on the configuration model) are
recorded on the branches of the original repository.

| ID | Question | Observable | Main parameter range | Status | Output |
|---|---|---|---|---|---|
| EXP-R0 | λ₅₀ of SIS and SIRS | survival at T = 1000 | τ ∈ {2.5, 3.3}, η ∈ {1, 0.2, SIS}, n = 10⁴ | run, checked | `results/lambda50/` |
| EXP-R1 | Does the largest hub explain survival? | fraction alive against t | τ ∈ {2.5, 3.3}, SIS and SIRS η = 1 at 1.5 λ₅₀ | first version in report (final) | `network_vs_star.png` |
| EXP-R2 | Where does the infection sit? | ρ(d), S(x), G | τ ∈ {2.5, 3.3}, SIS, SIRS η = 1, 0.2, at λ₅₀ and 1.5 λ₅₀ | first version in report (final) | `Localisation1.png`, `Localisation2.png` |
| EXP-R3 | Hubs vs random vertices removed | survival at T = 100 | SIRS η = 1, τ = 2.5, n ∈ {2500, 10⁴, 4·10⁴}, q 0.04–10% | run | `fig_removal_sirs.png` |
| EXP-R4a | Extinction time against n with penalty | median and quartiles of τ_ext | SIS and SIRS, μ 0.35–0.65, λ 0.3–4, n 100–51 200 | run | `fig_penalised_times_*.png` |
| EXP-R4b | Share of infected time with penalty | S(x) | SIS and SIRS, μ 0–2, λ = 1.5 λ₅₀(μ), n = 10⁴ | run | `fig_infection_share.png` |

## Shared settings

- Graphs: erased configuration model of `code/generate_cm.py`, minimum degree 3.
- Simulator: `code/simulate_sirs_cm.py`, or its per-edge-rate copy in the notebooks.
  Both are checked against exact mean extinction times by `code/check_simulator.py`
  (2026-12-14: all three checks within one standard error, 20 000 runs each).
- SIS = SIRS with η = 10⁶.
- Environment: Python 3.12.0, numpy 2.3.5, numba 0.62.1, matplotlib 3.11.2 (local);
  Kaggle CPU sessions for the long runs.

## Experiments

### EXP-R0 — λ₅₀ calibration

- **Code:** `code/lambda50_calibration.py`.
- **Design:** the 5 standard graphs (seed `[n, round(100 τ), g]`), 40 runs per graph,
  5 random infected vertices, T = 1000; logistic fit of survival against log λ by
  maximum likelihood; 90% interval by bootstrap over runs.
- **Result** (`results/lambda50/lambda50.csv`): τ = 2.5: SIS 0.171, SIRS η = 1 0.181,
  SIRS η = 0.2 0.243; τ = 3.3: SIS 0.406, SIRS η = 1 0.491, SIRS η = 0.2 0.611.
  Survival at T/2 is about survival at T.
- **Limitation:** an effective threshold at n = 10⁴ and T = 1000, not a critical value.
  At τ = 2.5 the fitted curves are shallow, because survival depends on the graph
  (d_max from 404 to 5029 on the 5 graphs).

### EXP-R1 — Star against network

- **Code:** `code/exp1_star_vs_network.py` (Kaggle: `code/kaggle_exp1_star_vs_network.py`).
- **Design:** network started at its largest hub vs isolated star with K = d_max, 100 runs
  per graph and arm, T = 1000, each process at 1.5 λ₅₀. Seeds
  `[1, arm, round(100 τ), round(10 η), g, r]`.
- **Status:** the report shows the first version (one λ per τ: 0.271 and 0.647); on
  2026-12-14 the group decided to keep it. The design above was not used in the report.
  A partial local run of the new design (τ = 2.5) gave: SIRS network alive 97–100%,
  star 0–1%; SIS both 96–100%.

### EXP-R2 — Where the infection sits

- **Code:** `code/exp2_where_infection_sits.py` (Kaggle: `code/kaggle_exp2_where_infection_sits.py`).
- **Design:** 40 runs per graph from 5 random infected vertices, T = 1000, surviving runs
  only; ρ_v over [0, T]; degree classes [2^j, 2^(j+1)); G = 2·mean(S) − 1 − 1/n.
- **Status:** as EXP-R1, the report shows the first version (λ* near each process's
  threshold, 20 runs per graph).

### EXP-R3 — Removing hubs against random vertices

- **Code:** `code/kaggle_removal_sirs.ipynb`.
- **Design:** 20 graphs × 25 runs per point, 5 random infected vertices among those kept,
  T = 100; λ = 0.394 calibrated so that the intact network with n = 10⁴ survives in about
  90% of the runs (bisection on log λ).
- **Result:** intact ≈ 0.88 at all sizes; hubs removed: about 0.7 at q = 0.4%, 0.43–0.49
  at 1%, 0.02–0.03 at 2%, 0 from 4%; random: 0.85–0.90 up to 4%, above 0.8 at 10%.
  Sizes agree within error bars. Removing 1% hubs removes 24–27% of the edges.
- **Claims not supported:** which edges matter (an edge-matched control was not run).

### EXP-R4a — Extinction time against n, degree penalty

- **Code:** `code/kaggle_extinction_times.ipynb`, figure `code/fig_penalised_extinction_times.py`.
- **Design (as in the report):** all vertices infected, a new graph per run, 200 runs per
  point, cap T = 3·10⁴. The notebook in this repository holds the settings of a later
  rerun (T = 3000, μ from 0.05 to 0.8). The data behind the report's figure are
  `results/figure_5/SIS.csv` and `results/figure_5/SIRS.csv`.
- **Result:** SIS changes between μ = 0.4 and 0.5 at λ = 0.9, as Thm 2.3 of SRC-005
  predicts; SIRS similar, needs larger n; at λ = 1.5 and 3 the change moves above 1/2.
- **Claims not supported:** exponential vs fast polynomial growth cannot be separated at
  these sizes.

### EXP-R4b — Share of infected time, degree penalty

- **Code:** `code/infection_share.ipynb`.
- **Design:** 4 graphs × 10 runs, all vertices infected, infected time counted on
  [20, 100], λ = 1.5 λ₅₀(μ) with λ₅₀(μ) estimated in the notebook.
- **Result:** curves fall to the diagonal as μ grows, crossing between μ = 0.75 and 1
  (SIS) and near 1 (SIRS). At μ = 0.5 the top 10% of vertices still hold about 14%.
