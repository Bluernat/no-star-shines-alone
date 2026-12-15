# Session: fast SIS star code (2026-11-12) and the large-λ plan EXP-005-SIS (2026-11-16)

- **Dates:** 2026-11-12 and 2026-11-16 (one Claude Code conversation)
- **Participating student:** Ian
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Opus 5.5 (claude-opus-5-5)
- **Branch:** Ian
- **Files affected:** `code/simulate_sis_star.py`,
  `code/check_sis_exponential_time_fast.py` (commit `87436e7`, 2026-11-12);
  `code/check_sis_large_lambda.py`, `results/exp-005-sis/`, `AI/EXPERIMENTS.md` (EXP-005-SIS and its
  index row), this record (2026-11-16, not yet committed)
- **Purpose:** (1) a fast SIS simulator for larger K, adapted from Davide's
  SIRS star code; (2) plan and code an experiment testing whether the λ²K
  scaling holds for large λ.

## Part 1, 2026-11-12: fast SIS code (brief)

Prompts (verbatim):

1. "now take the optimized code for sirs on check_sirs_polynomial time,
   create a new code adapted to sis, to test that tau is exponential for sis
   on higher K"
2. "Put higher K it has to go to at least 1300" and "With 600 how long will
   it take?"

What the AI contributed:

- Pointed out that the optimized SIRS code is `code/simulate_sirs_star.py`
  and `code/run_sirs_star_experiment.py` (Davide), not
  `check_sirs_polynomial_time.py`, and adapted those to SIS:
  `code/simulate_sis_star.py` (exact Gillespie on (hub state, number of
  infected leaves), O(1) per event) and an experiment script with λ = 0.2,
  K = 100–600, 200 runs, bootstrap intervals, and fits of ln τ against λ²K
  and against ln K.
- Check: star simulator against `run_sis_gillespie_extinction` at four small
  settings, 2000 runs each, KS p-values 0.23–0.90 (supports equality in
  distribution; not a proof). A 20-run test of the script ran end to end.
- Said that K ≥ 1300 at λ = 0.2 is infeasible (τ ≈ e^26). A first runtime
  estimate for K = 600 (30 min) was wrong; timing at K = 450 and 500 gave
  about 6 hours, so the AI stopped Ian's run at Ian's request.

What Ian accepted or modified: Ian renamed the script to
`code/check_sis_exponential_time_fast.py` and reduced it to K ≤ 500 and
80 runs per K. The AI fixed the run command in the docstring and committed
both files (`87436e7`). That experiment has not been run and has no ID yet.

## Part 2, 2026-11-16: large-λ plan

Prompts (verbatim):

1. "If I want to run an experiment to see if the theory works for large
   lambda, how should I do it?"
2. "So you are suggesting to run different values of lambda on different K
   and see if the exponential time holds?"
3. "Ok prepare the before running and the check_exponential_time to run it"
4. "You can put this prompt and a brief explanation of the one before into
   prompts"

What the AI contributed:

- Proposed the design: for each fixed λ, vary K and fit the growth rate
  r(λ) of ln τ against K; then test whether r(λ)/λ² is constant across λ.
  Separated the two questions (exponential in K; rate proportional to λ²).
- Gave a heuristic, its own and unchecked against the project sheet, for
  the rate: f(λ) = λ ln(1 + λ)/(1 + λ), which is ≈ λ² for small λ and grows
  like ln λ for large λ. Noted that the λ assumption of SRC-001 is unchecked
  and decides whether this tests the theorem at all.
- Suggested, as an option not taken up, computing E[τ] exactly from the
  (2K + 2)-state chain.
- Ran a 40-run pilot (seed 1) to choose the K ranges, wrote
  `code/check_sis_large_lambda.py` (new file, so the earlier scripts stay
  reproducible), and ran a 20-run test (seed 5) of it.
- Chose λ ∈ {0.2, 0.5, 1, 2, 4}, the K ranges, 200 runs, `SEED = 5`, and
  the next free ID EXP-005-SIS after checking `origin/main`, `origin/Dada`,
  `origin/bernat` and `origin/Ian`.
- Wrote the "Before running" part of EXP-005-SIS. It states that the pilot
  and test already show r(λ)/λ² falling about tenfold from λ = 0.2 to 4, so
  the experiment is not a blind test.

What Ian accepted, rejected or modified: asked for the plan and the code
(prompt 3). The λ values, K ranges and the heuristic are AI choices not yet
reviewed by Ian or the group.

5. "So exactly what are we running here, in a simple explanation"
6. "Ok run it and compile the after running"

- For prompt 5, explained the experiment in plain terms (no new content).
- For prompt 6, ran `code/check_sis_large_lambda.py` unchanged (200 runs,
  seed 5, 3 min 15 s), saved the output to `results/exp-005-sis/`, and wrote
  the "After running" part of EXP-005-SIS: τ exponential in K at every λ;
  r(λ)/λ² falls ninefold from λ = 0.2 to 4; r(λ)/f(λ) stays at 0.76–0.79.
  The interpretation and its limits are AI drafts for the group to review.

## How the contributions were checked

- Simulator: KS comparison above; not yet compared at λ ≥ 1.
- Script: 20-run end-to-end test; figure inspected; tick labels fixed.
- The heuristic f(λ) has not been checked by a student. In the 20-run test
  it matched r(λ) better than λ² or (λ/(1 + λ))², but 20 runs per point are
  not evidence for the report.

## Follow-up

- Review the EXP-005-SIS "After running" interpretation.
- Check the λ assumption in Chatterjee–Durrett Lemma 1.1 (SRC-001).
- Compare the heuristic with §1 of the project sheet.
- Commit this record with the script and the EXP-005-SIS entry.
