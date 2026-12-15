# Session: presentation notebook, hypotheses H1 to H6, simpler analysis scripts

- **Date:** 2026-11-13
- **Participating student:** Davide
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Sonnet 5.5 (claude-sonnet-5-5)
- **Branch:** `Dada`
- **Files affected:** `notebooks/sirs_on_stars_results.ipynb` (created, then edited many times);
  `code/save_panels.py`, `code/predictions_sirs_vs_sis_large_eta.py`,
  `code/predictions_sirs_vs_sis_lambda_K.py`, `code/predictions_sirs_vs_sis_large_K.py` (created);
  `code/check_root_immunity_vs_eta.py`, `code/check_root_immunity_vs_K.py`,
  `code/check_root_immunity_simulator.py`, `code/check_sirs_polynomial_time_fast.py`,
  `code/check_sirs_polynomial_time.py`, `code/predictions_sirs_vs_sis.py` (edited: panel files, axis
  labels, removal of bootstrap, line fits and KS tests; `check_root_immunity_vs_eta.py` also
  simulates SIRS, 2000 runs, SIS from the 1000-run file); `results/sirs_vs_sis_large_eta/`,
  `results/sirs_vs_sis_lambda_K/`, `results/sirs_vs_sis_large_K/` (created); panel files and
  regenerated figures in `results/sirs_star/`, `results/root_immunity/`; `AI/EXPERIMENTS.md`
  (EXP-007-SIRS to EXP-009-SIRS and dated notes), `AI/DECISIONS.md` (DEC-007 and a note in
  DEC-003), `AI/ATTEMPTS.md` (ATT-005), `AI/STATUS.md`; this record. `code/simulate_sis.py` and the
  other SIS files were not edited by the AI.
- **Purpose:** a notebook that presents the results to Ian and Bernat, one block per hypothesis
  (setup, figure, qualitative result), and simple scripts that only plot values from the runs.

**Status of this record: DRAFT written by the AI. Davide reviews the wording.**

## Prompts

1. Davide asked for a Jupyter notebook to present the work, and the AI created it from the saved
   results. Davide edits the notebook in VS Code, and the AI gives cells to paste. Later in the
   session Davide asked the AI to edit the file itself.
2. Davide asked for each plot of a multi-panel figure to be saved separately (Davide's codes only).
3. Davide gave predictions (the SIRS against SIS prediction, then H2 and H3). The AI proposed the
   test design and Davide decided it. H1: one figure at `λ = 0.3`, `K = 100`, median `τ` against
   `η` from 5 to 5000 with SIS as a line, no bootstrap, no tests. H2: two figures (`λ` and `K`)
   with a log `τ` axis. H3: median `τ` against `K` on a semi-log plot.
4. Davide asked for the notebook section on `τ` against `K` (question of the sheet, hypothesis H4)
   from the existing data in `results/sirs_star/`, and for the section on the root-only model
   split into H5 (against `η`) and H6 (against `K`).
5. Davide asked for "(log scale)" in the axis labels, a rerun of H5 with SIRS for all `η` and 2000
   runs, 25% and 75% quantiles instead of bootstrap intervals, then removal of the bootstrap, the
   line fits and the KS test from the scripts (the SIRS code only). The `K >= 400` threshold was
   dropped from the notebook after the AI explained that it was arbitrary (DEC-003).
6. Davide asked for a full review of the notebook against the code, results and figures, and the AI
   listed 14 points. Davide asked the AI to fix them and the AI edited the notebook.
7. Davide asked for an explanation of the Gillespie algorithm in the notebook, with the mathematics
   of competing exponentials, memorylessness and the choice of the vertex, and that the rate of a
   vertex depends on its own state and on its neighbours.
8. Davide said that the derivation of the exponent in equation (3) (the sheet's question on the
   rounds heuristic) will be done by Davide the next day, and asked for this record, a commit and a
   push on the branch `Dada`.

## What the AI contributed

- The notebook text and code cells, the three experiment scripts for H1 to H3, `code/save_panels.py`,
  the edits of the other scripts, and the Gillespie explanation.
- Reviews: a check of every claim of the notebook against the saved data and the scripts. It found
  stale figure outputs (axis labels), two different SIS medians for the same setting (59.3 from 1000
  runs and 64.9 from 200 runs), a wrong source for the SIS band in H5, a wrong definition of the SIS
  process in the first paragraph of the notebook, "two hypotheses" for three, and claims that were
  stronger than the data (H1 at the largest `η`, the plateau in `λ` of H2, concavity at `η = 0.5` in H3).
- The AI did not write the derivation for equation (3). Davide does it.

## What the student accepted, rejected, or modified

- Accepted: the notebook structure, H1 to H6, the dated notes in the records, the removal of
  bootstrap, fits and KS tests.
- Modified by Davide: the choice of each test (one plot, medians and quantiles only, no tests), the
  wording of the predictions (Davide's own prose), the numbering of the sections.
- Not changed, Davide's call: the sentence "for every `η > 0`" in the first prediction block, and the
  word "exponential" in the prediction of the root-only model (the AI read it as "not exponential",
  and H6 uses that reading).
- Rejected by Davide during the session: the first H1 test at large `η` (see ATT-005), and all fits,
  bootstrap and KS tests.

## How this was checked

- Scripts: each edited script was compiled and, where cheap, rerun. Rerunning the analysis of
  `check_sirs_polynomial_time_fast.py` and `check_root_immunity_vs_K.py` gave the same tables as
  before. The simulator check gave the same medians as before. `predictions_sirs_vs_sis.py` and
  `check_sirs_polynomial_time.py` were tested with 3 runs per point in a scratch folder and not rerun
  in full. The first 200 root-only runs of `check_root_immunity_vs_eta.py` match the earlier data.
- Notebook: figures were opened to check labels. Cells were not run in a Jupyter kernel by the AI.
  Davide ran the notebook in VS Code. The AI refreshed four stored outputs by running the same
  `show_image` logic with matplotlib.
- Not done: a second seed for any experiment, review of the new code by Bernat or Ian, a test of the
  distribution of the root-only simulator (the KS test was removed).

## Mistakes made by the AI in the session

- The first H1 test at large `η` added a KS test, a Mann-Whitney test and a second panel that Davide had
  not asked for, and the AI changed files without being asked. Davide objected, the AI deleted the code,
  results and addendum of that version and promised to propose and wait.
- Wrong numbers given in chat and corrected: "noisy by about 5%" (about 9 to 13%) and "3 to 6%" (2 to 8%).
- A first version of the cell on the Gillespie vertex choice said "the first event whose cumulative
  rate exceeds `u`" for the graph simulator, which picks the type first and then the vertex uniformly.
  Corrected after reading the code.
- A stray file was written once outside the scratchpad, and removed.

## Related commit / pull request

The code, results and notebook are in one commit and these records in a second commit on `Dada`
(2026-11-13). No pull request yet.
