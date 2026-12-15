# Session: SIRS against SIS on a star, test of Davide's hypotheses

- **Date:** 2026-11-12
- **Participating student:** Davide
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Sonnet 5.5 (claude-sonnet-5-5)
- **Branch:** `Dada` (no commit, no branch change)
- **Files affected:** `code/check_sirs_vs_sis.py` (created); `results/sirs_vs_sis/` (created:
  raw `τ` files, `output.txt`, `figure.png`); `AI/EXPERIMENTS.md` (EXP-001-SIRS added);
  this record.
- **Purpose:** test three hypotheses about SIRS on a star (project sheet, task 2):
  SIRS dies sooner than SIS, `τ` increases with `η`, and `τ` increases with `λ`.

**Status of this record: DRAFT written by the AI. Davide reviews the wording.**

## Prompts

1. Davide pasted task 2 of the project sheet and gave a prediction: the immune period
   works against the epidemic, so SIRS dies sooner than SIS at the same `λ` and `K`,
   and `τ` increases with `η` (low `η` fails soon, high `η` the opposite).
2. Davide asked whether the experiments use Gillespie time, with exponential gaps
   between events.
3. Davide asked whether this is a problem for the plots.
4. Davide asked for an experiment design and simple code, starting from the SIS code, that
   tests, plots and saves results and figures for the hypotheses.
5. Davide asked for the experiment record and this prompt record ("yes").
6. Davide asked to make this experiment the first one and to renumber the two earlier SIRS
   experiments as 2 and 3, because the hypotheses came first.
7. Davide asked whether Ian had tested other `λ`. The AI checked: Ian's runs (`EXP-003-SIS`,
   `EXP-004-SIS`) are SIS only. Davide then asked for an experiment "to show that lambda
   doesn't change the first result". The AI ran that as `EXP-004-SIRS`.
8. Davide said the experiments need not be ultimate (the sheet asks for intuition and a few
   runs) and added a hypothesis, H3: higher `λ` means faster infections and a longer SIRS
   `τ`. The AI ran a quick check in its scratchpad (`h3.py`, `K = 100`, `λ` in
   {0.1, 0.2, 0.3, 0.5, 1.0}, `η` in {0.5, 1, 2}, 200 runs). Davide then asked to put H3 in
   `EXP-001-SIRS`, merge its code into `check_sirs_vs_sis.py` with the saving lines, and
   delete `EXP-004-SIRS`.
9. Davide pointed out that the AI's script did not follow the SIS code, as asked. The AI had
   written its own aggregated-count simulator. Davide asked which simulator the script uses,
   then whether it was the optimized one (no: the first version used the AI's own, the
   rewrite uses the group's graph simulators). Davide also asked to fix the definition of
   `τ` in `AI/PROJECT.md` (done: `I = 0`, citing DEC-001).

## What the AI contributed

- **A preliminary run** in the AI's scratchpad (`compare.py`, not in the repository):
  `λ` in {0.2, 0.5}, `η` in {0.25, 0.5, 1, 2} and SIS, `K` 25 to 400, 100 runs per
  point. The tables were given in chat only and were not saved.
- **Answers to prompts 2 and 3** (chat only): the simulators advance the clock by
  `-ln(U)/R`, and the clock method does not distort plots of `τ` against `K`. The
  caveats given were censoring at `max_time` and the open definition of `τ` (DEC-001).
  The mean waiting time was **not** tested empirically.
- **Experiment design and `check_sirs_vs_sis.py`, two versions.** First version: one
  Gillespie function written by the AI for a star with `η = None` for SIS, a process pool
  over the points, `.npz` files. It only borrowed the plot style from
  `check_exponential_time.py`, and the first draft of this record overstated that
  ("follows"). Davide said they had asked for code similar to the SIS code. Final version: the
  script is rewritten in the structure of `check_exponential_time.py`, calls the group's
  `run_sis_gillespie_extinction` and `run_sirs_gillespie_extinction` on `nx.star_graph(K)`,
  and has no simulator of its own and no process pool. It adds bootstrap intervals, a printed
  test of H1 to H3 and a four-panel figure, which the SIS script does not have. Its
  numbers replaced those of the first version. The group writes the core simulation code
  under the 2026-10-15 addendum, and the file is **not reviewed by Bernat or Ian**.
- **`EXP-004-SIRS` and `code/check_sirs_vs_sis_lambda.py` (deleted at Davide's request):** the
  same sweep as `EXP-001-SIRS` at `λ` in {0.1, 0.2, 0.3, 0.5} with `K = 9/λ²`, so
  `λ²K = 9`. Its result, given in chat: H1 and H2 held at all four `λ`, and the SIRS/SIS
  ratio depended on `λ`, mostly because the SIS median fell as `λ` rose. The script, the
  results folder and the entry are deleted, and the number 004 is retired. This paragraph
  stays as the record that the experiment was run.
- **Experiment C in `check_sirs_vs_sis.py`:** H3, `K = 100`, `λ` in {0.1, 0.2, 0.3, 0.5, 1.0},
  `η` in {0.5, 1, 2}, SIRS only. The EXP-001-SIRS entry includes H3, Experiment C and its
  result, from the final version of the script. H3 was stated after Experiments A and B had
  been seen, so it is not a pre-registered hypothesis.
- **The EXP-001-SIRS entry and this record.** The "before running" part of EXP-001-SIRS was written
  after the run, because the code and the run came in the same session. It describes
  the plan used, and does not claim to precede the result.

## What the student accepted, rejected, or modified

- Accepted: the design (Experiments A and B), and the request for records.
- Rejected: `EXP-004-SIRS` (fixed `λ²K` design), deleted.
- Modified: H3 added to EXP-001-SIRS, with its code merged into the same script.
- Not yet decided: whether to rerun with a second seed.

## How this was checked

- **Simulator.** The final script calls the group's two simulators directly, so no
  separate simulator check applies. The first version (the AI's own simulator) agreed with
  `simulate_sirs_star.py` in mean `τ` (7.41 against 7.40, 2000 runs each, `λ = 0.3`,
  `η = 1`, `K = 100`). Its Experiment A medians also fell inside the 95% intervals of the
  final run at every `η` and for SIS. This supports that the simulators agree. It is not a
  proof.
- **SIS plausibility.** The SIS semi-log slope (0.043 per leaf) is close to
  `c λ² = 0.045` with `c` from EXP-004-SIS.
- **Run.** The final script ran once, about 10 minutes on one process. The AI looked at the
  figure. The first version of the figure had no legend in panel A, fixed.
- **Seed noise.** The first version, the scratchpad check of H3, and the final run differ by
  up to 20% in single medians. Which adjacent steps of `η` separate (H2) also changed
  between versions (two flat steps, then four). In the deleted `EXP-004-SIRS`, a
  replicate at `λ = 0.3` differed from the first version at `η = 1`, with non-overlapping
  intervals. The conclusions stated as trends held in every version.
- **Not done:** a second seed, a second `λ²K`, a check of the bootstrap
  intervals by another method.

## Mistakes made by the AI in the session

- The first figure had no legend in panel A. Fixed.
- The AI wrote its own simulator and a process-pool script although Davide had asked for code
  similar to the SIS code, and the record first said the script "follows" `check_exponential_time.py`.
  Rewritten on the group's simulators.
- The residual comparison of the log-log and semi-log fits uses four points per curve and
  is weak. The result text in EXP-001-SIRS says so.

## Addendum: renumbering of experiment IDs (2026-11-12)

At Davide's request the SIRS experiment IDs changed. Old to new: `EXP-003` (this session)
to `EXP-001`, `EXP-001` (graph-simulator pilot) to `EXP-002`, `EXP-002` (star scaling run)
to `EXP-003`. The `-SIS` IDs are unchanged.

`AI/PROMPTS/2026-11-11-sirs-star-scaling-experiment.md` is committed and pushed, so it was
not edited. It still uses the old IDs. Read its `EXP-001` as the new `EXP-002` and its
`EXP-002` as the new `EXP-003`. The AI updated the IDs in `AI/EXPERIMENTS.md`,
`AI/STATUS.md`, `AI/DECISIONS.md`, `AI/ATTEMPTS.md`, `AI/SOURCES.md` and
`results/sirs_graph_pilot/summary.txt`. The commit messages `Run EXP-002` and
`Record EXP-001` also keep the old numbers. This experiment was run on 2026-11-12,
after the other two, so the new numbering is logical order, not run order.

## Addendum: EXP-004-SIRS deleted (2026-11-12)

At Davide's request the AI deleted `code/check_sirs_vs_sis_lambda.py`,
`results/sirs_vs_sis_lambda/` and the `EXP-004-SIRS` entry and index row. The number is
retired, with a note below the index in `AI/EXPERIMENTS.md`. H3 moved into
`EXP-001-SIRS`.

## Related commit / pull request

None yet. All changes are uncommitted on `Dada`.

## Addendum: process suffix (2026-11-12)

Ian's header in `AI/EXPERIMENTS.md` ends every ID with the process. At Davide's request the
four SIRS IDs now end in `-SIRS`: `EXP-001-SIRS` to `EXP-004-SIRS`. The numbers are those of
the renumbering above. The AI applied the suffix in the same six files. The text of the
addendum above keeps the unsuffixed IDs, because it describes the earlier change.
