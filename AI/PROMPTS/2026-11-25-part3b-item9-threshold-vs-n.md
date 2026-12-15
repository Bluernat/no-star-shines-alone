# Session: Part 3(b), item 9 — effective threshold against n

- **Date:** 2026-11-25
- **Participating student:** Ian
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Opus 5.5 (claude-opus-5-5)
- **Branch:** `ian-part3b`
- **Files affected:** `AI/EXPERIMENTS.md` (EXP-I11-CM), `code/item9_threshold_vs_n.py` (new),
  `results/item9/`
- **Purpose:** item 9 of the Part 3(b) plan: λ\* (survival 1/2) against n for each τ and η.

## Prompts

> let's move to item 9

The AI explained why the λ\* of the parameter table is not precise enough for this item
(coarse grid, jumps for τ > 3, T_max = 500 at n = 10⁵, three sizes), proposed a quick
plot of the existing values (step 1) and new runs on a fine λ grid around λ\* at
n ∈ {10³, 3·10³, 10⁴, 3·10⁴, 10⁵} with T_max = 1000 and bootstrap intervals (step 2), noted
that n ≤ 10⁵ cannot decide the limit n → ∞, and asked four questions.

> 1. no step1, is not necessary 2. I'd say all eta 3. don't do 3*10^5 4. names are ok, add the prompts

## What the AI contributed

- The design (fine grid of 7 λ from λ_c/1.5 to 1.5·λ_c with automatic extension, centres
  from the parameter table or the geometric mean of neighbouring sizes, logistic
  maximum-likelihood fit in log λ with parametric bootstrap, interpolation cross-check,
  T_max check per point), the EXP-I11-CM plan, and the script
  `code/item9_threshold_vs_n.py` (written in full by the AI, reusing the threaded runner of
  `code/item5c_remove_hubs_large.py`).

## How this was checked

- Centres computed for all 75 (n, τ, η) before the run.
- (Results and checks to be added after the run, on request.)

## Accepted, rejected, or modified

- Ian skipped step 1, chose all three η, no n = 3·10⁵, and accepted the names. Not yet
  reviewed by Bernat or Davide.

## Related commit / pull request

- not yet committed
