# Session: SIRS scaling experiment on stars

- **Date:** 2026-11-11
- **Participating student:** Davide
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Sonnet 5.5 (claude-sonnet-5-5)
- **Branch:** `Dada` (the session started on `main`; `Dada` was then fast-forwarded to
  `main` at `4ece568`, with no commit)
- **Files affected:** `code/simulate_sirs.py` (modified: stopping rule),
  `code/check_sirs_polynomial_time.py`, `code/simulate_sirs_star.py`,
  `code/run_sirs_star_experiment.py` (created); `AI/EXPERIMENTS.md`,
  `AI/DECISIONS.md`, `AI/ATTEMPTS.md` (draft entries added, pending review).
  Results saved in `results/sirs_graph_pilot/` (EXP-001) and `results/sirs_star/`
  (EXP-002). `code/optimized_sirs_check.py` was created and deleted in the session
  and was never committed.
- **Purpose:** test numerically that the SIRS survival time on a star grows like
  `K^η` at fixed `λ` (project sheet, task 2), and prepare the final experiment.

**Status of this record: DRAFT written by the AI. Davide reviews the wording.**

## Prompts

1. Davide pasted the group's SIS scaling script and asked: "create a similar code for
   SIRS". The AI wrote `code/check_sirs_polynomial_time.py` on top of the existing
   `run_sirs_gillespie_extinction`.
2. Davide pasted the task text of the project sheet (task 2, equation (2)) and said:
   "this is the problem we want to tackle".
3. Davide specified the extinction time: "I = 0".
4. Davide corrected the direction of the work: "this is not what the project suggests
   to do". The AI had proposed a tolerance rule for `K` and a two-term fit
   `a x^η + b log K`. Davide redirected to the sheet's plan: log-log plots of `τ`
   against `K` for several `η`, with quantiles and the mean.
5. Davide asked to "keep the code as simple and intelligible as possible".
6. Davide asked for a faster simulator and a final-style experiment script ("create
   both new"). The AI wrote `code/simulate_sirs_star.py` and
   `code/run_sirs_star_experiment.py`.
7. Davide asked to delete `code/optimized_sirs_check.py` and to "scratch the SIRS
   experiments we did so far".

## What the AI contributed

- **Pilot script** (`check_sirs_polynomial_time.py`): loops over `η`, prints
  quantiles, mean, local slopes and fitted slopes, and plots `τ` against `K`.
- **One-line change to `simulate_sirs.py`**, at Davide's request: the run now stops when
  `I = 0` instead of `I = R = 0`. The docstring was updated.
- **Star simulator** (`simulate_sirs_star.py`): the same Markov chain on a star, with
  the state reduced to the hub state and the leaf counts, so each event costs O(1).
- **Experiment script** (`run_sirs_star_experiment.py`): runs all `(η, K)` points on 4
  processes, saves every raw `τ`, and prints tables, local slopes, and fitted slopes
  with 95% bootstrap intervals.
- **Analysis in chat.** Estimates of the sampling noise of the fitted slopes (from the
  interquartile range, rough), and a calculation of the slope bias that an added
  `log K` term would cause. Neither is verified by resampling or by a simulation.

The AI wrote simulation code here because Davide asked for it explicitly. The earlier
addendum of 2026-10-15 says the group writes the core simulation code. The three new
code files have **not been reviewed by Bernat or Ian**.

## What the student accepted, rejected, or modified

- Accepted: the star simulator, as a faster version of the group's own simulator.
- Rejected: the tolerance rule and the two-term fit (prompt 4), and
  `optimized_sirs_check.py` (deleted).
- Modified: the stopping rule is `I = 0` by Davide's decision (see `DEC-001`).
  `AI/PROJECT.md` still states the other convention.
- Scratched by Davide: the early pilots at `λ = 0.5` (25 trials) and `λ = 0.2`
  (80 trials). Their numbers are not used.
- Simplified at Davide's request: the experiment script (prompt 5).

## How this was checked

- **Star simulator against the graph simulator** (both with `τ` = time at which
  `I = 0`). The event rates agree to `1e-15` on 2000 random states of a 12-leaf star.
  The mean and distribution of `τ` agree over 3000 runs each at six settings
  (`|z| <= 1.6`, KS `p >= 0.21`). This supports that the chain is the same. It is
  not a proof. The comparison script is in the AI's scratchpad, not in the repository.
- **Experiment script**: smoke-tested on tiny settings (8 trials, `K <= 400`), then run
  in full by Davide (`EXP-002`). The saved raw times, `summary.txt` and `figure.png`
  are in `results/sirs_star/`. The AI recomputed the tables and the bootstrap intervals
  from the saved files, and they match what the script prints. The AI regenerated
  `summary.txt` with the script's own `analyse()`. The regenerated figure was
  pixel-identical to Davide's, and the original `figure.png` was kept.
- **Timing**: single runs of the star simulator at `λ = 0.2`. At `K = 3200`, `η = 1`
  a run took 0.06 s, against about 15 s for the graph simulator.

## EXP-001 result (graph simulator, `K` up to 3200)

Pilot with the graph simulator, `λ = 0.2`, 50 trials per point, `τ` = time at which
`I = 0`, seed 0, `K` from 100 to 3200 (1600 for `η = 1.5`). The raw times were not
saved. The printed tables and a copy of the figure are in `results/sirs_graph_pilot/`. Slope of `ln(mean τ)` against
`ln K` over all `K`:

| η | fitted slope |
|---|---|
| 0.5 | 0.54 |
| 0.75 | 0.63 |
| 1.0 | 0.80 |
| 1.5 | 1.08 |

The slope grows with `η` and falls short of `η`, by more as `η` grows. The AI's rough
noise estimate for these slopes is 0.03 to 0.1. Whether the shortfall is finite-size
bias or something else is **not established**. The final run (`EXP-002`) is meant to
test it.

## EXP-002 result (details in `AI/EXPERIMENTS.md`)

With the star simulator, `λ = 0.2`, 100 runs per point, `K` up to 12800 (6400 for
`η = 1.5`), no censored run. Fitted slope of `ln(mean τ)` against `ln K` for
`K >= 400`, with a 95% bootstrap interval:

| η | fitted slope |
|---|---|
| 0.5 | 0.47 [0.41, 0.52] |
| 0.75 | 0.76 [0.70, 0.82] |
| 1.0 | 0.96 [0.90, 1.02] |
| 1.5 | 1.45 [1.36, 1.54] |

Each interval contains `η`. Fitting all `K` gives lower slopes whose intervals exclude
`η`. The intervals cover sampling noise only, from one seed, and the `K >= 400`
threshold is the AI's arbitrary choice. These results are **not yet reviewed by
Bernat or Ian**, and the star simulator that produced them is AI-written.

## Mistakes made by the AI in the session

- A printed line in the pilot script said the `(1+λ)^(2η)` factor affects the slope.
  At fixed `λ` it does not. Fixed in the file.
- It predicted a slope of `ln(λ²K/(1+λ)²)` for the `η` sweep, which was too strong
  because the prefactor depends on `η`.
- It steered the work toward a cutoff rule and a two-term fit that the project sheet
  does not ask for (prompt 4).

## Related commit / pull request

None yet. All changes are uncommitted on `Dada`.
