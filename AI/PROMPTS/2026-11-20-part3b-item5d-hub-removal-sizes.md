# Session: Part 3(b), item 5 follow-up — hub removal at four sizes (EXP-I07d-CM)

- **Date:** 2026-11-20
- **Participating student:** Ian
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Opus 5.5 (claude-opus-5-5)
- **Branch:** `ian-part3b`
- **Files affected:** `AI/EXPERIMENTS.md` (EXP-I07d-CM), `code/item5d_remove_hubs_sizes.py`
  (new), `results/item5/` (`remove_hubs_sizes.csv`, `k50.csv`, `remove_hubs_sizes.png`)
- **Purpose:** check with more sizes whether the number of hubs whose removal kills the
  infection grows in proportion to n (follow-up of EXP-I07c-CM, n = 10⁴ and 10⁵).
- **Earlier record:** `AI/PROMPTS/2026-11-20-part3b-item5-remove-hubs.md` (EXP-I07-CM,
  EXP-I07b-CM).

## Prompts

> If we run another size of n can we maybe spot a trend?

The AI proposed measuring k₅₀ (the k at which survival falls to half its k = 0 value) and
k₅₀/n, adding n = 10³ and 3·10⁴ (and n = 10⁶ later only if needed), on the same grid of
fractions k/n ∈ {0, 0.1 %, 0.3 %, 1 %, 3 %} at every size, filling the missing points at
n = 10⁴ (k = 30) and 10⁵ (k = 3000).

> yes do it

## What the AI contributed

- The design above, the definition of k₅₀ (log-linear interpolation), the limitation
  stated before running (no survival at n = 10³, η = 0.2 at the fixed λ).
- The EXP-I07d-CM plan, the script `code/item5d_remove_hubs_sizes.py` (written in full by
  the AI, reusing the run and seed functions of `code/item5c_remove_hubs_large.py`), the
  run, the figure, and the results and interpretation in EXP-I07d-CM.
- After the run, the AI changed the k₅₀ table and figure to mark k₅₀ as "n/a" when the
  k = 0 survival is below 0.3 (n = 10³, η = 0.2), which had first been plotted as bounds.
- The interpretation that the increase of k₅₀/n with n at η = 0.2 may come from λ\*
  decreasing with n at η = 0.2 (EXP-I04-CM), since λ is fixed.

## How this was checked

- Each edge-arm graph has exactly (edges − E_k) edges (assertion).
- k = 0 survival at n = 10³ compared with the n = 10³ parameter table; n = 10³, η = 0.2
  gave survival 0 as predicted in the plan.
- Slopes and ratios in the entry recomputed from `k50.csv`; T_max/2 check reported in
  EXP-I07d-CM.

## Accepted, rejected, or modified

- Ian accepted the proposed design. Not yet reviewed by Bernat or Davide.

## Related commit / pull request

- Experiment: commit `38f48be`; this record: not yet committed.
