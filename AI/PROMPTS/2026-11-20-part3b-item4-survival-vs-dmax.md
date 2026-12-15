# Session: Part 3(b), item 4 — survival probability against d_max

- **Date:** 2026-11-20
- **Participating student:** Ian
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Opus 5.5 (claude-opus-5-5)
- **Branch:** `ian-part3b`
- **Files affected:** `AI/EXPERIMENTS.md` (EXP-I06-CM), `code/item4_survival_vs_dmax.py`
  (new), `results/item4/`
- **Purpose:** item 4 of the Part 3(b) plan: does survival depend on d_max across graphs
  with the same n and τ?

## Prompts

> let's move to item 4, what should we do?

The AI proposed a setup (30 graphs per τ, τ ∈ {2.5, 3.3}, η = 1, λ = λ\*, 5 random
starting vertices, 100 runs per graph, also recording the core size because d_max is
correlated with other graph properties) and asked three questions.

> add eta=0.2, 100 runs is ok, write everything and run it,also put this two prompts in

## What the AI contributed

- The setup above (Ian added η = 0.2 and accepted 100 runs per graph); the choice of
  λ = λ\* from the parameter table for each (τ, η); recording d_2, core size and edges
  next to d_max; the Spearman correlation and the variance-ratio noise check.
- The EXP-I06-CM plan, the script `code/item4_survival_vs_dmax.py` (written in full by
  the AI), the run, and the results entry in EXP-I06-CM.

## How this was checked

- Graphs 0–4 of the 30 equal the standard graphs of `make_graphs`.
- The threaded runner gives exactly the same extinction times and prevalence as
  `run_point` on two graphs with the same seed.

## Accepted, rejected, or modified

- Not yet reviewed by Bernat or Davide.

## Related commit / pull request

- not yet committed
