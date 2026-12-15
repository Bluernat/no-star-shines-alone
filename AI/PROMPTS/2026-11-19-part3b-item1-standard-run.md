# Session: Part 3(b), item 1 — standard run

- **Date:** 2026-11-19
- **Participating student:** Ian
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Opus 5.5 (claude-opus-5-5)
- **Branch:** `ian-part3b`
- **Files affected:** `code/run_point.py`, `code/check_run_point.py` (created)
- **Purpose:** fix the simulation protocol of item 1 of the Part 3(b) work plan and
  write a shared function that runs one parameter point.

## Prompts

> Let's do the items in order, let's start from 1

The AI then asked four questions; Ian's answers:

- Runs per point: **5 graphs × 20 runs** (100 runs per point).
- Prevalence: **average of I(t)/n over [T_max/2, T_max]**, surviving runs only.
- T_max: **rule + check** — choose T_max in the item 2 scan so that survival at
  T_max/2 and at T_max differ by less than one standard error.
- Help level: **"AI writes the runner, but keep it simple and readable".**

## What the AI contributed

- `code/run_point.py`, written in full by the AI on Ian's request:
  `make_graphs(n, tau)` (5 graphs, seed `[n, round(100*tau), g]`) and
  `run_point(graphs, lam, eta, t_max)` (20 runs per graph, 5 distinct uniformly random
  starting infected vertices per run, seed `[seed, g, r]`; returns survival, its
  standard error, survival at T_max/2, prevalence of surviving runs, extinction times).
  It calls the group's existing `generate_cm.py` and `simulate_sirs_cm.py` unchanged.
- `code/check_run_point.py`, written in full by the AI.
- A draft "simulation protocol" paragraph for the report (given in chat only, not
  inserted into any report file; the value of T_max is left open until item 2).

## What the group accepted, rejected, or modified

- The protocol choices above were made by Ian from options proposed by the AI.
- The code and the draft paragraph have not yet been reviewed by Bernat or Davide.

## How this was checked

- `check_run_point.py` passed (Python 3.14.0, numpy 2.5.3, numba 0.68.1):
  1. same seed gives identical extinction times;
  2. at λ = 0 the extinction time is the maximum of 5 Exp(1) times, exact mean
     1 + 1/2 + ... + 1/5 = 2.283; simulated 2.267 with standard error 0.027
     (2000 runs on n = 1000, τ = 2.5 graphs), survival 0;
  3. survival at T_max/2 ≥ survival at T_max;
  4. at λ = 1 all runs survive and 0 < prevalence < 1.
- Demo run (n = 10⁴, τ = 2.5, η = 1, T_max = 200): survival 0.00 / 0.60 ± 0.05 / 1.00
  at λ = 0.05 / 0.2 / 1, prevalence 0.078 and 0.331 at λ = 0.2 and 1; d_max of the five
  graphs 404, 582, 585, 990, 5029. These are pilot numbers, not results.
- Passing checks shows the runner does what the protocol says; it proves nothing
  about the mathematics.

## Item 2: λ scan EXP-I01-CM (same session)

> let's start by logging in the results on experiment (put this prompt in)

- **Files affected:** `code/scan_lambda.py` (written by the AI on Ian's request, a loop
  over τ and λ calling `run_point`), `results/lambda_scan/summary.csv` (run by the AI on
  Ian's request; the raw `.npz` files were deleted at Ian's request and the script
  now writes only this CSV), `AI/EXPERIMENTS.md` (EXP-I01-CM plan, then results).
- **What the AI contributed:** the experiment plan for EXP-I01-CM (setup proposed by the
  AI, ID chosen by Ian), the scan script, the run, and the "After running" entry:
  results table, interpolated λ\*, T_max check, and the interpretation stated there.
- **How this was checked:** survival non-decreasing in λ for every τ; T_max check from the
  saved extinction times (48 of 50 points within one standard error); per-graph survival
  read from the saved files. The interpolated λ\* values are rough (log-linear between
  grid points).
- **Accepted, rejected, or modified:** not yet reviewed by Bernat or Davide. Open decisions
  (T_max, refining λ for τ > 3) are left to the group.

## Item 2: inputs for the scan and EXP-I02-CM (same session)

> start step 1

> Let's run the different eta at n=10^3, that are fast, put the experiment in as EXP-I02-CM

> state the caveat in the experiment

- **Files affected:** `code/scan_lambda.py` (changed by the AI: n, η and the largest λ as
  inputs, same λ spacing and seeds, one CSV per (n, η)); `results/lambda_scan/`
  (`summary.csv` renamed to `summary_n10000_eta1.0.csv`; three new files
  `summary_n1000_eta{0.2,1.0,5.0}.csv`, run by the AI); `AI/EXPERIMENTS.md`
  (EXP-I02-CM plan, results and the T_max caveat).
- **What the AI contributed:** the code change; the choice of running all three η up to
  λ = 2.39; the EXP-I02-CM plan, run and "After running" entry, including the
  interpretation and the untested hypothesis for η = 0.2, τ = 2.3 (survival below 1 at
  large λ). The decision to keep T_max = 1000 with a caveat for η = 0.2 is Ian's.
- **How this was checked:** the first 10 values of the new λ grid equal the EXP-I01-CM
  grid; survival non-decreasing in λ for every (η, τ); T_max check from the CSV columns
  (fails at 8 points for η = 0.2, 1 for η = 5, none for η = 1).
- **Accepted, rejected, or modified:** not yet reviewed by Bernat or Davide.

## Follow-up EXP-I02b-CM (same session)

> Do it and write it as a follow up of the other experiment, like EXP-I02-CMb or something like that?

- **Files affected:** `code/exp_i02b_per_graph.py` (written by the AI), `AI/EXPERIMENTS.md`
  (EXP-I02b-CM plan and results).
- **What the AI contributed:** the hypothesis that the survival near 0.8 at η = 0.2,
  τ = 2.3, n = 10³ comes from one of the 5 graphs; the ID `EXP-I02b-CM` (following the
  letter convention on Davide's branch, Ian proposed "EXP-I02-CMb or something like
  that"); the script, the run, and the interpretation in the entry. The explanation
  "graph 0 behaves like a single star" is marked there as untested.
- **How this was checked:** the rerun reproduces the EXP-I02-CM survival values exactly
  (0.78, 0.80, 0.86), so the same runs were analysed.
- **Accepted, rejected, or modified:** not yet reviewed by Bernat or Davide.

## EXP-I03-CM (same session)

> ok now let's run the a new experiment with n=10^4 and the two values of eta not tested, log in everything on experiments and results of course

- **Files affected:** `AI/EXPERIMENTS.md` (EXP-I03-CM plan; results to follow),
  `results/lambda_scan/summary_n10000_eta{0.2,5.0}.csv` (scans run by the AI with the
  existing `code/scan_lambda.py`, inputs `10000 0.2 2.5` and `10000 5 2.5`).
- **What the AI contributed:** the EXP-I03-CM plan (expectations written before the run,
  λ up to 2.39 for both η), the run, and the results entry once the scans finish.
- **How this was checked:** survival non-decreasing in λ (one 1.00 → 0.99 step, within
  noise); T_max check from the CSV columns (4 failing points at η = 0.2, none at η = 5).
  The expectation written in the plan (η = 0.2 shifts λ\* by about ×3) turned out wrong
  at n = 10⁴ and is recorded as such.
- **Accepted, rejected, or modified:** not yet reviewed by Bernat or Davide.

## Parameter table, item 2 (same session)

> let's build the parameter table for this two dimensions

> save it as you said

- **Files affected:** `AI/EXPERIMENTS.md` (new section "Parameter table for Part 3(b)").
- **What the AI contributed:** the layout of the table (last λ with survival 0 · λ\* ·
  first λ with survival ≥ 0.95, one table per n), the computation from the CSV files
  (λ\* by log-linear interpolation, done in a throwaway script not kept in the
  repository), the †/‡/§ notes and the suggested λ range for later items. The place
  where it is saved was proposed by the AI and accepted by Ian.
- **How this was checked:** all numbers computed by script from
  `results/lambda_scan/summary_n{n}_eta{η}.csv`, not copied by hand; the λ\* values
  match the rough values in the EXP-I01-CM, EXP-I02-CM and EXP-I03-CM entries.
- **Accepted, rejected, or modified:** not yet reviewed by Bernat or Davide.

## Faster scan for n = 10⁵ (continued on 2026-11-20)

> To test n=10^5 is it possible to do an optimized code so that the simulation doesn't take too much?

> Ok create a new code with all three changes and call it scan_lambda_fast

- **Files affected:** `code/scan_lambda_fast.py` (new, written by the AI).
  `run_point.py`, `scan_lambda.py` and `simulate_sirs_cm.py` are unchanged.
- **What the AI contributed:** the three speed-ups (proposed by the AI, all three
  requested by Ian) and their implementation: (1) the 100 runs of a point in 6 parallel
  threads, with a `nogil=True` copy of the group's simulator compiled inside the new
  script; (2) only λ near the transition: start at the first λ with survival ≥ 0.95 at
  n = 10⁴ and go down until survival is 0 twice in a row (up as well if survival at the
  start is below 0.95); (3) T_max = 500 by default. Change (3) departs from the
  standard run protocol (T_max = 1000) and has not been discussed with the group.
- **How this was checked:** on three n = 10³, η = 1 points (τ = 2.5, λ = 0.271;
  τ = 3.3, λ = 0.647; τ = 2.3, λ = 1) the fast version gives exactly the same extinction
  times as `run_point` (same survival and prevalence, matching
  `summary_n1000_eta1.0.csv`), 2–5.5× faster. One n = 10⁵ point (η = 1, τ = 2.5,
  λ = 0.647, T_max = 500) took 147 s.
- **Accepted, rejected, or modified:** not yet reviewed by Bernat or Davide.

## Related commit / pull request

- not yet committed
