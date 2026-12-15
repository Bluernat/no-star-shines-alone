# No star shines alone

Code and report for Project 1 of WI4465 *Advanced Topics in Probability* (TU Delft,
2026/27): *"Can a hub keep an epidemic alive? SIS versus SIRS on star graphs and random
networks"*, extension 3(b).

Group: Bernat Cots, Davide Lauro, Ian Fontana Rava.

On a single star, SIS survives for a time exponential in the degree of the hub, but SIRS
only for a polynomial time. On a heavy-tailed configuration model SIRS nevertheless
survives (nearly) exponentially long. The report brings together the theory of why (a
core of vertices of moderate degree for τ < 3, hierarchical stars for τ > 3), tests the
picture with simulations, and adds a degree penalty λ/(d_u d_v)^μ on the infection rates.

The report is [`report/report.pdf`](report/report.pdf) (source:
[`report/report.tex`](report/report.tex)).

## Getting started

Python 3.12 with the versions we used:

```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd code
python check_simulator.py      # about 10 seconds
```

`check_simulator.py` compares both simulators with exact mean extinction times on small
graphs (from the linear equations of the Markov chain). It should end with
`all checks passed`.

The scripts write to `results/` and must be run from `code/`. The notebooks whose name
starts with `kaggle_` are self-contained (one notebook, no imports from this repository)
and were run on Kaggle CPU sessions; they can also run locally, but take hours.

## Layout

```
code/       simulation code (listed below)
results/    calibration data and check figures
report/     report source, PDF and figures
AI/         project records required by the course: sources, decisions, attempts,
            experiments, AI prompt records (AI/PROMPTS/) and the AI-use summary
AGENTS.md, CLAUDE.md, instructions-*.md
            the course template for AI-assisted projects
project-sheet.pdf
            the project handout
```

## The code

Basic pieces, used by all scripts:

| file | what it does |
|---|---|
| `code/graph_format.py` | graph as two arrays (`start`, `neighbors_flat`), neighbours of vertex `i` are `neighbors_flat[start[i]:start[i+1]]` |
| `code/generate_cm.py` | erased configuration model: degrees `d = 2 + floor(U^(-1/(τ-1)))`, uniform pairing of half-edges, self-loops and multiple edges removed (Definition 2.2 of the report) |
| `code/simulate_sirs_cm.py` | exact SIRS simulation (Gillespie), one rate λ on every edge; SIS is SIRS with η = 10^6 (Experiment 4) |
| `code/simulate_sis_cm.py` | the same algorithm for SIS, without the recovered state (Experiments 1 and 2) |
| `code/run_point.py` | the five standard graphs of each (n, τ), `make_graphs`, used by Experiments 1 and 2 |
| `code/check_simulator.py` | exact checks of the simulators on a star with 3 leaves (SIRS, SIS as η = 10^6, and `simulate_sis_cm.py`) and on a path with two different edge rates |
| `code/check_heavy_tail.py` | checks the degree law of the generated graphs (tail, Hill estimator, growth of d_max); writes `results/check_degree_distribution.png` and `results/check_max_degree.png` (about 6 minutes) |

The degree-penalised experiments need a different rate on every edge. The notebooks use
a copy of the simulator in which each infection attempt is made at the largest rate and
accepted with probability `rate[p] / r_max`; `check_simulator.py` tests that copy too.

Each part of Section 6 of the report and the code behind it:

| report | code | output |
|---|---|---|
| λ₅₀ of SIS and SIRS (η = 1, 0.2), τ = 2.5 and 3.3 | `code/lambda50_calibration.py` | `results/lambda50/` |
| Experiment 1, star vs network (Fig. 2) | `code/item3_network_vs_star.py main` (SIRS), `code/item3_sis_network_vs_star.py main` (SIS), `code/item3_sirs_vs_sis_plot.py` (figure) | `results/item3/`, `results/item3_sis/`, figure `results/item3_sis/sirs_eta1_vs_sis.png` = `network_vs_star.png` |
| Experiment 2, where the infection sits (Fig. 3, Table 4) | `code/localisation_sis_vs_sirs.py` (uses `code/item6_infection_by_degree.py` for the SIRS runs) | `results/localisation/`, figures `localisation_rho_by_degree.png` = `Localisation1.png` and `localisation_cum_share_linear.png` = `Localisation2.png`; λ*, surviving runs and G in `concentration_index.csv` |
| Experiment 3, removing hubs vs random vertices (Fig. 4) | `code/kaggle_removal_sirs.ipynb` | `results/figure_4/figure_4.csv`, `fig_removal_sirs.png` |
| Experiment 4a, extinction time against n with penalty (Fig. 5) | `code/kaggle_extinction_times.ipynb` (data), `code/fig_penalised_extinction_times.py` (figure) | `results/figure_5/SIS.csv`, `results/figure_5/SIRS.csv`, `fig_penalised_times_SIS.png`, `fig_penalised_times_SIRS.png` |
| Experiment 4b, share of infected time with penalty (Fig. 6) | `code/infection_share.ipynb` | `results/figure_6/infection_share_curves.csv`, `fig_infection_share.png` |

The figures used in the report are in `report/figures/`. To redraw them from the data:

- Figure 2: `python item3_sirs_vs_sis_plot.py` from `code/`. It reruns the runs (fixed seeds) and checks
  them against the CSVs of `results/item3/` and `results/item3_sis/`.
- Figure 3: `python localisation_sis_vs_sirs.py plot` from `code/` draws it from the CSVs in
  `results/localisation/`; without `plot` it redoes all runs.
- Figure 4: copy `results/figure_4/figure_4.csv` to `code/removal_sirs_raw.csv` and run
  `code/kaggle_removal_sirs.ipynb`. It finds every point already done and only draws the figure.
- Figure 5: `python code/fig_penalised_extinction_times.py`.
- Figure 6: run `code/infection_share.ipynb` from `code/` (about an hour on 4 cores). The seeds
  are fixed, and a rerun gives the same numbers. The notebook does not save the curves;
  `results/figure_6/infection_share_curves.csv` holds them (every fifth point of the grid),
  written by a short script around the notebook code when it was rerun on 2026-12-14.

## Conventions

- Time unit: recovery rate 1. η is the rate of losing immunity. SIS is simulated directly
  in Experiments 1 and 2 and as SIRS with η = 10^6 in Experiment 4.
- Extinction time: first time with no infected vertex. Runs alive at the horizon T are
  censored, so we report survival fractions, medians and quartiles, not means.
- λ₅₀: the rate at which half of the runs are alive at T = 1000, from 5 random infected
  vertices, n = 10^4, by a logistic fit of survival against log λ (90% interval by
  bootstrap).
- Seeds are fixed in every script and notebook; the rule is written in its header. The
  same graphs are reused across compared settings, so comparisons are paired.

## What is not in this repository

- `code/kaggle_extinction_times.ipynb` holds the settings of a later rerun (T = 3000, a
  finer μ grid). The data of Figure 5, `results/figure_5/`, come from the earlier
  configuration (T = 3·10^4, μ ∈ {0.35, …, 0.65}, n up to 51 200).
- Exploratory work that did not go into the report (star-graph experiments, other
  intervention studies, the first notebooks). It is in the original group repository,
  `github.com/davidelauro/SIRS-on-STARS`, together with the full Git history.

## Who did what

See [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md): a timeline from the project sheet to the
report, and the work of each of us.

## Use of AI

We used Claude Code throughout the project, as the course allowed, following
[`AGENTS.md`](AGENTS.md). The prompt record of every substantial session is in
[`AI/PROMPTS/`](AI/PROMPTS/), and [`AI/AI_USE_SUMMARY.md`](AI/AI_USE_SUMMARY.md) summarises
what the AI did, what we changed or rejected, and how we checked it.
