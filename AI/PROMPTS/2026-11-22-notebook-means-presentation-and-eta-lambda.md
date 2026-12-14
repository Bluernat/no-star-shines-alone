# Session 2026-11-22: notebook revisions, presentation notebook, eta = lambda = 0.3 check

- Date: 2026-11-22 (work spread over the session)
- Student: Dada (Davide Lauro)
- Tool: Claude Code in VS Code, Claude Sonnet 5.5
- Branch: Dada
- Purpose: prepare the first results for the tutor.

## Prompts that changed the result

- Rerun H6 (root-only against SIRS) with K = 50 and K = 300 filled for every eta. Drop the
  slope line and the condition "eta not too large" from H6.
- Remove the second figure of H5 and the code that produced it. Quote the sheet's prompts
  verbatim in the notebook. Remove the intro section.
- Plot the mean instead of the median in H2, H3 and H6. Keep the median where we compare
  with SIS (H1, H5), because stopped runs bias the mean downward.
- Add reproducibility notes experiment by experiment, with the codes used and the seed rule.
- Build a notebook without code for the tutor.
- Run eta = lambda = 0.3, root-only against SIRS, mean against K, low noise.
- Add Ian's SIS part to the presentation notebook in the same style.
- Push the presentation notebook and the code it refers to to `main`.

## What the AI contributed

- Edited `notebooks/sirs_on_stars_results.ipynb` (text, tables as code cells).
- Edited four scripts: `check_root_immunity_vs_K.py`, `check_root_immunity_vs_eta.py`,
  `predictions_sirs_vs_sis_lambda_K.py`, `predictions_sirs_vs_sis_large_K.py`.
- Wrote `code/check_root_immunity_equal_eta_lambda.py` (new).
- Built `notebooks/sirs_on_stars_presentation.ipynb` (41 markdown cells, figures embedded).
- Copied Ian's notebook and `results/exp-005-sis/` from `origin/Ian`, unchanged.
- Regenerated the figures and data in `results/`.
- Pushed commit `d6b8392` to `origin/main`: the presentation notebook and 11 code files.

## Findings reported in the session

- H6 median ratios root/SIRS are noisy: 37 of 38 bootstrap intervals contain 1. Mean ratios
  lie between 0.73 and 1.31.
- eta = lambda = 0.3: root-only is about 5% from SIRS at every K, with no growth in K.
  The configuration is in `code/check_root_immunity_equal_eta_lambda.py`.

## Status of acceptance and checks

- The students have not yet reviewed the code written by the AI. Bernat and Ian have not
  seen the push to `main`.
- The scripts were run and the notebook JSON was checked. No independent check of the
  mathematical claims was made.

## Open

- An em dash remains in the SIS 4 table of the presentation notebook (Ian's placeholder).
- Decide whether to add the eta = lambda = 0.3 experiment to the notebooks and to
  `AI/EXPERIMENTS.md`, and whether to repeat H6 with more runs.
- `results/root_immunity/vs_eta/figure_panel2_distance_to_SIS_1_SIS.png` is a leftover
  and could be removed with `git rm`.
