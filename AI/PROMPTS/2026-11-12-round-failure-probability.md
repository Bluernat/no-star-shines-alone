# Session: probability that a round fails (SIRS on a star, "rounds" heuristic)

- **Date:** 2026-11-12
- **Participating student:** Davide
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Sonnet 5.5 (claude-sonnet-5-5)
- **Branch:** `Dada` (no commit, no branch change)
- **Files affected:** `code/probability_round_fails_sirs.py` (created);
  `code/simulate_sirs_star.py` renamed to `code/simulate_sirs_on_star_graph_fast.py`, with a
  `rounds` counter added; `code/simulate_sirs.py` renamed to
  `code/simulate_sirs_on_star_graph.py`; `code/check_sirs_vs_sis.py` renamed to `code/predictions_sirs_vs_sis.py` at Davide's request;
  imports changed in `code/check_sirs_polynomial_time.py`, `code/predictions_sirs_vs_sis.py`,
  `code/visualize_sirs.py`, `code/run_sirs_star_experiment.py` (renamed `code/check_sirs_polynomial_time_fast.py`);
  `AI/EXPERIMENTS.md` (EXP-005-SIRS added); this record. `code/simulate_sis.py` was not
  edited by the AI. It has an uncommitted whitespace change that predates the session.
- **Purpose:** estimate the probability that a round fails, to test the heuristic
  `P(round fails) ≍ (λ²K)^(-η)` of SRC-002.

**Status of this record: DRAFT written by the AI. Davide reviews the wording.**

## Prompts

1. Davide pasted the heuristic from SRC-002 and proposed to estimate the failure
   probability: count the rounds before `I = 0`, average over runs, take the inverse, and
   compare with `(λ²K)^(-η)`, assuming a geometric distribution.
2. Davide said `η` is a parameter like `λ` and `K`, and proposed fixing `λ²K` while moving
   the others.
3. Davide asked for a draft experiment.
4. Davide asked to see the code.
5. Davide asked for a safety maximum time with a count of runs over it, to reuse the existing
   code, and to rename the files. Davide asked why line 86 and why one seed.
6. Davide said the SIS files and the exponential check are not theirs and chose the names
   `simulate_sirs_on_star_graph` and `simulate_sirs_on_star_graph_fast`.
7. Davide asked whether `simulate_sis.py` was changed (no), then asked the AI not to edit it,
   because Ian may be working on it.
8. Davide asked for the number of bootstraps and the run time, then to create the file and
   "do what's planned" (this record and the experiment entry).

## What the AI contributed

- **Critique of the plan** before any code: `η` as a fitted exponent, a slope fit instead of
  a value comparison, the regime `λ²K ≫ 1`, the round definition, a check of the geometric
  assumption. Point 1 of that critique (`η` as a fixed constant) was wrong and Davide
  corrected it. The AI then checked `AI/PROJECT.md` and `AI/SOURCES.md`: `η` is the
  immunity-loss rate (called `α` in the paper).
- **`code/probability_round_fails_sirs.py`.** Calls `run_sirs_star_extinction` for each
  point, estimates `q̂` as failures over total rounds, a bootstrap interval, `std/mean` of
  `N`, the censored count, and the slope fit. The AI chose the grid, `TRIALS = 200` and
  `N_BOOT = 2000` (the value used in EXP-003-SIRS).
- **A change to `code/simulate_sirs_on_star_graph_fast.py`:** a counter of hub recoveries,
  returned as a third value. `run_sirs_star_experiment.py` reads `run[0]` and `run[1]` only,
  so it is unaffected. The file was still under review by Bernat and Ian.
- **The renames and import changes** listed above, with `mv` and `sed`. The AI did not use
  `git mv`.
- **One run** of the final script (36 s). The result is in EXP-005-SIRS.

## What the student accepted, rejected, or modified

- Accepted: the design, the censored-run estimator, the renames in the names Davide chose.
- Modified: the file names (Davide's choice replaced the AI's proposal).
- Not yet decided: the grid and the fit range, a second seed, whether the SIS and exponential
  files are renamed (not touched).

## How this was checked

- **Run.** The script ran once, with no censored run. The AI looked at the printed tables.
- **Estimator.** With no censored run, `q̂` equals `1 / mean(N)` by construction.
- **Not done:** a comparison of `N` with the graph simulator, a second seed, a test that
  `N` is geometric beyond `std/mean`, a review of the new code by Bernat or Ian.

## Mistakes made by the AI in the session

- It said `η` might be a fixed constant in [2] without checking, and Davide was right.
- It wrote "line 86" for a line in a scratchpad draft, which meant nothing in the repository.
- Its first draft used `1 / mean(N)`, which is biased when runs are censored. Changed to
  failures over total rounds.

- In chat and in EXP-005-SIRS the AI first said `std(N) / mean(N)` should be about 1 for a
  geometric variable. For `N` on {1, 2, ...} it is `sqrt(1 - q)`. Corrected in the entry.

## Addendum: file renames (2026-11-12)

The records `AI/EXPERIMENTS.md`, `AI/DECISIONS.md`, `AI/ATTEMPTS.md`, `AI/SOURCES.md`,
`AI/STATUS.md` and the earlier prompt records still say `simulate_sirs.py` and
`simulate_sirs_star.py`. Read them as `simulate_sirs_on_star_graph.py` and
`simulate_sirs_on_star_graph_fast.py`. They also say `check_sirs_vs_sis.py`, now
`predictions_sirs_vs_sis.py` (EXP-001-SIRS in `AI/EXPERIMENTS.md` and the prompt record
`2026-11-12-sirs-vs-sis-hypotheses.md`). `run_sirs_star_experiment.py` became `check_sirs_polynomial_time_fast.py` (the fast version of
`check_sirs_polynomial_time.py`). The AI did not edit those records.

## Addendum: the simulations were deleted (2026-11-12)

Davide pointed out that the project sheet asks for a calculation of the exponent in (3), not
a simulation, and asked the AI to scratch all the simulations on this part. The AI deleted
`code/probability_round_fails_sirs.py`, removed the `rounds` counter from
`code/simulate_sirs_on_star_graph_fast.py` (the file is back to the version before this
session, apart from the renamed path in its docstring), and removed `EXP-005-SIRS` from
`AI/EXPERIMENTS.md`. The number 005 is retired. The renames of the SIRS files stay. The
estimates quoted above (the constants `A`, the geometric tests, the out-of-sample test at
`λ` from 0.2 to 1) were exploratory, were never saved in the repository, and are not results
of the project. The scratchpad copies are outside the repository.

The AI had not said that the sheet does not ask for this simulation. The idea came from
Davide's first prompt, and the AI built it out without raising the point.

## Related commit / pull request

None yet. All changes are uncommitted on `Dada`.
