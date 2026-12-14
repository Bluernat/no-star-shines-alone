# Session: SIS scaling experiment plan

- **Date:** 2026-11-11
- **Participating student:** Ian
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Opus 5.5 (claude-opus-5-5)
- **Branch:** Ian
- **Files affected:** `AI/EXPERIMENTS.md`, this record
- **Purpose:** decide whether the λ²K range in `code/check_exponential_time.py`
  is suitable for testing exp(cλ²K) scaling, and plan follow-up experiments.

## Prompts (verbatim or close paraphrase)

1. "Do you think the range right now it's appropriate?" (about
   `code/check_exponential_time.py`)
2. "So would it make sens to run different experiments and putting them on
   experiments.md: 1.same lambda, different k(but higher than now); different
   lambda but different k(with k sufficiently high); different lambda and same
   lambda^2*k"
3. "Draft the entries for the experiment yourself"
4. "How would you modify the code so i can run all three experiments"
   4a. Follow-up: "I want to keep the structure like it is right now, change
   the least possible"
5. "You can start compiling exp-002b with the experiment I'm running right
   now"
6. "Before running anything compile the before running in experiment for exp
   003"
7. "Modify the plot so that it works in all cases, can you?"

## What the AI contributed

- Ran the unchanged `check_exponential_time.py` (then still named
  `check_eponential_time.py`; Ian renamed it during the session) (λ = 0.2, K = 30–130, seed 0)
  and judged the range too narrow: λ²K ≤ 5.2, no censoring, medians ≤ 11,
  and a power law in K fits the medians about as well as exp(cλ²K). Recorded
  as EXP-001.
- Suggested using several λ values, upper quantiles (because the theorem is a
  positive-probability statement), and more repetitions.
- Ran a short timing pilot (20 runs each, seed 1) to choose an upper limit
  λ²K ≈ 12. Results are in the shared settings of `AI/EXPERIMENTS.md`.
- Drafted EXP-002 to EXP-004 in `AI/EXPERIMENTS.md`: parameter values, seeds,
  observables, censoring rule, and sanity checks. All values are AI proposals.
- The sanity-check formulas (E[τ] = 1 for K = 0, E[τ] = 1 + λ/2 for K = 1,
  early-death probability 1/(1 + λK)) were derived by the AI from first-step
  analysis. The K = 1 formula was re-derived in this session.
- For prompt 4 (as narrowed by 4a), proposed the smallest change to
  `code/check_exponential_time.py` that keeps its structure: pass
  `lambda_values` and `K_values` (lists of equal length) as arguments,
  remove the hard-coded `lambda_rate` and `K_values`, loop with
  `for lambda_rate, K in zip(lambda_values, K_values)`, compute λ²K per pair,
  and choose EXP-002, EXP-003 or EXP-004 by the call at the bottom of the
  file. Noted that the left plot (x-axis K) is uninformative for EXP-003 and
  that the single fit mixes λ values in EXP-004. Edits described only; Ian
  makes them.
- For prompt 5, read the settings of the run Ian had started from
  `code/check_exponential_time.py` (λ = 0.2, K = 50–300, 200 runs, seed 2002,
  max_time 10 000) and wrote the "Before running" part of EXP-002b-SIS in
  `AI/EXPERIMENTS.md`: question (does the EXP-002-SIS conclusion hold with
  more runs and a new seed?), settings, EXP-002-SIS as comparison, output
  folder `results/exp-002b-sis/`. Results not yet recorded.
- For prompt 6, revised the "Before running" part of EXP-003-SIS in
  `AI/EXPERIMENTS.md` before the run, with a dated note keeping the first
  draft's extra items (q90, sanity checks, timing test): q75 as main
  observable, the prediction that the slope of ln q against λ²K is about 0.5
  if c is the same as at λ = 0.2, the λ = 0.2, K = 200 point as a
  reproducibility check against EXP-002b-SIS, 200 runs, seed 2003, and the
  exact function call.
- For prompt 7, changed the plotting part of
  `code/check_exponential_time.py` so it works for every experiment: one
  colour per λ when some λ has several points (EXP-002-SIS, EXP-004-SIS),
  and a single connected curve when every λ appears once (EXP-003-SIS).
  ln q75 is shown next to ln(median) in the right panel. Checked on small
  test runs of each kind of input; simulation and fit are unchanged.
- No simulation code was written or changed; only plotting code (prompt 7).

## What the group accepted, rejected, or modified

- Ian asked for the drafts. The group has not yet reviewed the parameter
  values, hypotheses, or the censoring rule.

## How this was checked

- EXP-001 numbers are copied from the terminal output of the run.
- Censoring rule: censored runs sit above every uncensored run, so the
  empirical p-quantile does not involve them while the censored fraction is
  below 1 − p.
- Not checked: the exact assumption on λ in Chatterjee–Durrett (fixed λ or
  λ → 0), which the EXP-003 range depends on.
- The timing pilot finished later in the session: λ = 0.1, K = 1200 took
  555 s for 20 runs. Added to the runtime table in `AI/EXPERIMENTS.md`.

## Related commit / pull request

- To be added after commit.
