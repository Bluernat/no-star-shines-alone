# Session: only the root has immunity (EXP-006-SIRS)

- **Date:** 2026-11-12
- **Participating student:** Davide
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Sonnet 5.5 (claude-sonnet-5-5)
- **Branch:** `Dada` (no commit, no branch change)
- **Files affected:** `code/simulate_root_immunity_on_star_graph_fast.py`,
  `code/check_root_immunity_vs_eta.py`, `code/check_root_immunity_vs_K.py`,
  `code/check_root_immunity_simulator.py` (created); `results/root_immunity/vs_eta/` and
  `results/root_immunity/vs_K/` (created: every `τ`, `summary.txt`, `figure.png`);
  `AI/EXPERIMENTS.md` (EXP-006-SIRS added); this record.
- **Purpose:** test the effect of giving immunity only to the root of the star, against
  `η` and against `K`, as the project sheet (section 2) asks.

**Status of this record: DRAFT written by the AI. Davide reviews the wording.**

This session follows `2026-11-12-round-failure-probability.md`, in which Davide asked the AI to
delete the simulations of the round-failure probability and to move to this experiment.

## Prompts

1. Davide said the next experiment is the model where only the root has immunity. Davide
   expected that small `η` gives results close to SIRS and that large `η` gives results
   close to SIS, and asked whether this can be plotted.
2. Davide said the SIRS curve already climbs toward SIS for large `η`, which explains why the
   two models look alike.
3. Davide said that here only the hubs seem to have a role and that, unless `η` is extremely
   large, the time will not be (the AI read this as "not", see below) exponential, and asked
   to simulate it. The AI ran `τ` against `K`.
4. Davide said `K` might be too high for high `η`. The AI stopped the run and chose `K` per `η`.
5. Davide asked how the run was going, how many runs were done, whether the optimized codes
   were used, the highest `K`, the time per run and the estimated run time.
6. Davide asked whether the shortfall of the root-only curve at very low `η` was only the seed.
   The AI ran a 5000-run comparison.
7. Davide asked for one entry for the two parts.

## What the AI contributed

- **The root-immunity star simulator** (`simulate_root_immunity_on_star_graph_fast.py`),
  with aggregated counts. Written by the AI. It is not reviewed by Bernat or Ian.
- **The scripts**, merged from scratchpad drafts into the repository structure (settings,
  `simulate()`, `analyse()`). Part 2 was run from a scratchpad copy in two batches. The
  first batch was stopped because `K` was too large for large `η`, and the finished points
  were kept. The data files were copied into `results/root_immunity/vs_K/`.
- **Interpretation of Davide's prompt 3.** The AI read "exponential" as "not exponential" and
  said so. Davide did not object. If Davide meant the opposite, the data still stand and only the
  hypothesis wording in EXP-006-SIRS changes.
- **The simulator checks** and the entry. The figures in the entry for the 5000-run check
  are from the repository script. The numbers first quoted in chat came from a scratchpad
  version with other seed strings and differ slightly (for example the KS `p` at `η = 0.1`
  was 0.015 in chat and is 0.50 in the repository script).

## What the student accepted, rejected, or modified

- Accepted: the design (Part 1 and Part 2), one entry for both parts.
- Modified: the choice of `K` per `η` (Davide's point that `K` was too high for high `η`).
- Not yet decided: a second seed, the review of the simulator, whether `η = 5` needs more.

## How this was checked

- **Simulator.** For `η = 1000` the root-immunity `τ` matches the group's SIS simulator (KS
  `p = 0.46`). The simulator was not compared with a graph-based version of the model, which
  does not exist.
- **Reproducibility.** The merged `check_root_immunity_vs_K.py` reproduced the scratchpad
  tables from the saved data (identical numbers). Its `simulate()` gave identical `τ` on three
  test points. It was not rerun in full.
- **Not done:** a second seed, an independent implementation, a review of the new code by
  Bernat or Ian.

## Mistakes made by the AI in the session

- The first Part 2 grid had `K` up to 3200 for `η = 5`, where `τ` would be far past the
  cutoff. Davide caught it, and the run was stopped and restarted.
- The first estimate of the run time (30 to 40 minutes) was a guess and was wrong in its
  detail.
- The first analysis script crashed (empty fit set for `η = 100`) and had a badly scaled
  semi-log fit. Fixed.

## Related commit / pull request

None yet. All changes are uncommitted on `Dada`.
