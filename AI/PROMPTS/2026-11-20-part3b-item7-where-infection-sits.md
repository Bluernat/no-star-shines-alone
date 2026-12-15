# Session: Part 3(b), item 7 — where the infection sits

- **Date:** 2026-11-20
- **Participating student:** Ian
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Opus 5.5 (claude-opus-5-5)
- **Branch:** `ian-part3b`
- **Files affected:** `AI/EXPERIMENTS.md` (EXP-I09-CM), `code/item7_where_infection_sits.py`
  (new), `results/item7/` (`share_in_sets.csv`, `share_in_sets_time.csv`, `share_in_sets.png`)
- **Purpose:** item 7 of the Part 3(b) plan: share of the infected vertices that are top-k
  hubs, or top-k hubs and their neighbours, over time.

## Prompts

> let's move to item 7

The AI restated item 7 of the work plan, noted that the group's simulator records only
I(t), proposed a copy of `_simulate` in the item 7 script with an extra counter for chosen
sets (the group's file unchanged, exact-match check first), k ∈ {1, 10, 100}, and the
optional PR/n at several n, and asked four questions.

> 1. yes 2. yes 3. don't do it for now 4. yes, put this last two prompts in

## What the AI contributed

- The setup (Ian accepted the simulator copy, k ∈ {1, 10, 100} and the names, and left out
  PR/n); same seeds as EXP-I08-CM so the runs coincide; the checks.
- The EXP-I09-CM plan, the script `code/item7_where_infection_sits.py` (written in full by
  the AI, including the copy `_simulate_marked` of the group's simulator with the lines
  marked `# ADDED`), the run, the figure, and the results and interpretation in EXP-I09-CM.

## How this was checked

- The copy gives exactly the same t_end, I(t) and time_infected as the group's
  `_simulate` with the same seeds (6 runs).
- Same numbers of surviving runs as EXP-I08-CM; I_S(t) ≤ I(t); N_k ⊇ H_k counts; time
  average of I_S(t) equal to Σ_{v∈S} time_infected_v / T_max within the stated tolerance.

## Accepted, rejected, or modified

- Ian accepted the setup and left the optional PR/n for later. Not yet reviewed by Bernat
  or Davide.

## Related commit / pull request

- not yet committed
