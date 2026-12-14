# Session 2026-11-26: permanent cuts on degree-penalised configuration models (EXP-010-SIRS)

- Date: 2026-11-26
- Student: Dada (Davide Lauro)
- Tool: Claude Code in VS Code, Claude Opus 5.5 (`claude-opus-5-5`)
- Branch: Dada (working tree also had an unrelated modified `leads.md` and untracked PDFs)
- Purpose: run the experiment specified below, building on Ian's EXP-I07-CM and EXP-I07b-CM.

## Initial prompt (verbatim)

> Run a SIRS experiment in our SIRS-on-STARS repo comparing no intervention (D=0) with permanent
> intervention (D=∞) on degree-penalized heavy-tailed configuration models. Build on Ian's
> EXP-I07/I07b hub-removal and random-edge controls. Read AGENTS.md and the experiment notes on
> ian-part3b before starting.
>
> Research question
>
> As we vary the type and strength of the degree penalty, how much does permanently cutting hub
> contacts shorten an established outbreak? How does that compare with cutting the same number of
> random contacts?
>
> Transmission rates
>
> Use both symmetric penalties:
> - Max:     λ_uv = λ / max(d_u, d_v)^μ
> - Product: λ_uv = λ / (d_u d_v)^μ
>
> Start with μ ∈ {0, 0.1, 0.25, 0.35, 0.5, 0.75, 1}. The two formulas coincide at μ=0, so run the
> unweighted control once. Use degrees from the original erased graph and compute the rates once.
> Surviving edges keep those rates after a cut. Recovery and immunity-loss rates stay at 1 and η,
> respectively.
>
> Experimental design
>
> Start from a few infected vertices using the existing protocol. Run on the full weighted graph
> until the infection first reaches a prespecified infected count. Save the complete S/I/R state at
> that moment and fork it into three arms:
>
> 1. No intervention: keep the full graph.
> 2. Permanent hub cut: cut all edges incident to the top-k vertices by original degree. Keep the
>    vertices and their S/I/R states.
> 3. Permanent random cut: draw the same number of distinct edges uniformly from the original graph
>    and cut them.
>
> Count edges between two targeted hubs only once. Within each setting, use the same graph draws,
> trigger snapshots, λ, and follow-up horizon for all three arms. Permanent cuts stay in place
> through the end of follow-up. Measure extinction from the trigger, at the first time with zero
> infected vertices. Report the fraction of seed runs that reach the trigger separately from
> outcomes conditional on reaching it.
>
> Start with a pilot at n=1,000, τ=2.5, η=1, k=10, and λ=0.4192, using Ian's graph seeds. Check the
> unweighted case against existing code. Then expand across both penalties and the μ grid, and
> include τ=3.3 and a larger n if runtime permits. Strong penalties may prevent outbreaks from
> reaching the trigger at the original λ. Keep those results and use a documented λ pilot based on
> the no-intervention arm to find additional informative settings. Freeze each chosen λ before
> comparing the intervention arms, and report the fixed-λ and recalibrated comparisons separately.
>
> Deliverables
>
> - Extinction-time survival curves, survival at a common horizon, and extinction-time quantiles.
>   Mark quantiles beyond the simulated follow-up as unresolved.
> - Paired effect estimates for hub cut vs no cut, random cut vs no cut, and hub cut vs random cut,
>   with uncertainty across graph draws.
> - For each arm, report the number of edges removed and the sum of their original transmission
>   rates. Equal edge counts can remove different amounts of transmission capacity under degree
>   penalties.
> - Save reproducible code, seeds, parameters, raw outcomes, and a concise summary of where
>   permanent cuts make a measurable difference. Use these endpoint comparisons to identify
>   settings worth carrying forward to a later finite-duration experiment.
>
> work in sirs on stars, you can reuse codes or write new ones

## What the AI contributed

- Wrote `code/sirs_weighted_cm.py` (new): exact SIRS with one rate per edge (Fenwick tree over
  infected vertices, binary search within a vertex), edge rates, hub and edge cuts.
- Wrote `code/check_sirs_weighted_cm.py` (new): exact 4-vertex checks and `μ = 0` comparison with
  the group's `simulate_sirs_cm._simulate`.
- Wrote `code/permanent_cuts_penalized.py` (new): main runs, λ pilot, analysis, figures.
- Chose the open parameters (trigger `0.05 n`, pre-trigger cap 1000, horizon 1000, 20 graphs ×
  50 runs, per-run random edge sets, shared follow-up seed, the recalibration criterion). Listed
  as (AI) in EXP-010-SIRS.
- Added the EXP-010-SIRS index row and entry to `AI/EXPERIMENTS.md`.
- No existing file in `code/` was changed. Nothing was committed or pushed.

## How it was checked

See "Small exact case or sanity check" in EXP-010-SIRS.

## Outcome

To be filled in after the runs (see the "After running" part of EXP-010-SIRS). Accepted,
rejected or modified by the students: not yet reviewed.

## Addendum, 2026-11-26 (after commits `a5a6918` and `56c5a9b`)

### Follow-up prompts that changed the result

- "commit and push what was done so far on my branch" (Dada). The AI pushed the code, the `n = 1000`
  results and the records to `origin/Dada`.
- Dada asked whether a finer `λ` was worth it, then: "can you stop the 10^4 to do the finer lambda first
  and then resume?" This led to EXP-010b-SIRS; the `n = 10⁴` recalibrated stage was stopped and rerun
  afterwards from its frozen values with the same seeds.
- "now let's consider the case mu = 0.5 ... can you design an experiment (and conduct the simulations)
  in which we test whether an intervention can be removed before D = infty?" This led to EXP-011-SIRS.
- "write up the record and push".

### What the AI contributed in addition

- Added the commands `finepilot` and `fine` to `code/permanent_cuts_penalized.py`; wrote
  `code/finite_duration_cuts.py` (new).
- Designed EXP-010b-SIRS and EXP-011-SIRS (choices marked (AI) in their entries) and wrote their
  "Before running" parts before running them.
- Ran EXP-010-SIRS at `n = 10⁴` (`τ = 2.5`), EXP-010b-SIRS and EXP-011-SIRS, and wrote the "After running"
  parts of all three entries.
- Answered a question on the literature in chat: the reversal is not known to be proved anywhere;
  Bartha, Komjáthy and Valesin (arXiv:2310.07040, read in the repository copy) prove the `μ = 1/2`
  transition for the contact process without interventions. Not added to `AI/SOURCES.md`.

### How it was checked

EXP-011-SIRS reproduces 10 944 runs of EXP-010b-SIRS exactly at `D = 0` and `D = ∞` (assertion).
Other checks as in the experiment entries.

### Outcome

Results in the "After running" parts of EXP-010-SIRS, EXP-010b-SIRS and EXP-011-SIRS. Not yet reviewed
by the group. `AI/STATUS.md` was not updated.
