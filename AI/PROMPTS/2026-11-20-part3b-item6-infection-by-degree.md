# Session: Part 3(b), item 6 — infection by degree

- **Date:** 2026-11-20
- **Participating student:** Ian
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Opus 5.5 (claude-opus-5-5)
- **Branch:** `ian-part3b`
- **Files affected:** `AI/EXPERIMENTS.md` (EXP-I08-CM), `code/item6_infection_by_degree.py`
  (new), `results/item6/` (`infection_by_degree.csv`, `infection_by_degree.png`)
- **Purpose:** item 6 of the Part 3(b) plan: fraction of time infected against degree.

## Prompts

> let's move to item 6

The AI restated item 6 of the work plan, noted that the group's simulator already returns
`time_infected` per vertex, proposed a setup (ρ_v = time_infected / T_max in log degree
bins, surviving runs only; n = 10⁴; τ ∈ {2.5, 3.3} × η ∈ {1, 0.2}; λ of item 5; the
bound η/(1 + η) as a check) and asked four questions (sizes, λ, combinations, names).

> 1. only one size I'd say 2. let's also put lambda* 3. yes 4. yes what do you think?

## What the AI contributed

- The setup above (Ian chose one size and added λ\*); the exact bound η/(1 + η) on the
  fraction of time infected; the check "mean ρ_v = time average of I(t)/n"; reusing the
  λ\* values of EXP-I06-CM.
- The EXP-I08-CM plan, the script `code/item6_infection_by_degree.py` (written in full by
  the AI), the run, the figure, and the results and interpretation in EXP-I08-CM
  (including the share of the total infected time by degree).

## How this was checked

- Assertion in every surviving run: mean of ρ_v equals the time average of I(t)/n
  within 1 %.
- All degree bins below η/(1 + η) except one single-vertex bin 1.9 standard errors above
  (discussed in EXP-I08-CM).

## Accepted, rejected, or modified

- Ian chose n = 10⁴ only, added λ\*, and accepted the combinations and names. Not yet
  reviewed by Bernat or Davide.

## Related commit / pull request

- not yet committed

## Addendum (2026-11-20)

- EXP-I08-CM and this record were committed in `9f91ef3` (the line above, written before
  that commit, says "not yet committed").
