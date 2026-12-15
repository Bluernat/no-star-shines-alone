# Session: Part 3(b), item 5 — removing the top hubs

- **Date:** 2026-11-20
- **Participating student:** Ian
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Opus 5.5 (claude-opus-5-5)
- **Branch:** `ian-part3b`
- **Files affected:** `AI/EXPERIMENTS.md` (EXP-I07-CM, EXP-I07b-CM), `code/item5_remove_hubs.py`
  (new), `results/item5/` (`remove_hubs.csv`, `remove_edges.csv`, `remove_hubs.png`)
- **Purpose:** item 5 of the Part 3(b) plan: survival probability against the number of
  top hubs whose edges are deleted.

## Prompts

> let's now move to item 5, what's the next move?

The AI restated item 5 of the work plan (delete the edges of the top 0, 1, 10, 100, 1000
hubs on one graph; figure "survival vs. number of hubs removed") and proposed a setup,
then asked four questions (one graph or the 5 standard graphs; include η = 0.2; n = 10⁵
for the k = 1000 point or a caveat; script and experiment name).

> 1. if we do five does it mean 5x time so 30x5 minutes?

The AI corrected its earlier estimate (15–30 min was too high; about 6–12 min for 5
graphs with both η, based on the item 4 runtime).

> 1. let's do five graphs then 2. include it 3. don't do k=1000 and keep n=10^4 otherwise we take too long 4. yes to everything

After EXP-I07-CM the AI noted that the hub arm deletes far more edges than the
random-vertex arm and suggested an edge-matched control.

> What are you saying should be the follow up, run another experiment where when I remove 10 hubs I also remove the same number of edges randomly?

The AI confirmed, specifying that the control deletes the same number of uniformly random
edges (not random vertices), and explained how to read the two possible outcomes.

> yes do the follow up and put this in prompt

## What the AI contributed

- Proposed setup: delete edges, not vertices (n unchanged); a control arm deleting the
  edges of the same number of random vertices; the 5 starting infected vertices drawn
  from the vertices that keep their edges; τ ∈ {2.5, 3.3}, η = 1 (as in item 4); λ a
  little above λ\* (survival ≈ 0.9 with no removal); hubs ranked by original degree.
- Observation from `results/item4/survival_vs_dmax.csv`: on the 5 standard graphs at
  n = 10⁴ only 2–6 (τ = 2.5) and 0–1 (τ = 3.3) vertices have degree ≥ √L_n, so k = 10
  already removes that whole core; removing 1000 hubs at n = 10⁴ removes 10 % of the
  vertices.

- The choice of λ (first grid value above λ\* with survival ≥ 0.75 for both η: 0.419
  for τ = 2.5, 0.647 for τ = 3.3), the nested random order for the control, the seed
  rule, the EXP-I07-CM plan, the script `code/item5_remove_hubs.py` (written in full by
  the AI), the run, the figure, and the results and interpretation in EXP-I07-CM,
  including the caveat that the hub arm deletes many more edges than the random arm.
- The edge-matched control (EXP-I07b-CM): its design, the `edges` mode of the script
  (written by the AI), the run and the results entry.

## How this was checked

- Item 5 wording checked against the work plan PDF; core sizes read from the item 4 CSV.
- Edge deletion checked on a 4-vertex graph with known answer and on standard graph 0 at
  τ = 2.5 (removed vertices have degree 0; deleted edges = sum of their degrees minus
  the edges among them).
- Random arm stays at the k = 0 value for every k; T_max/2 check reported in EXP-I07-CM.
- EXP-I07b-CM: each graph of the edge arm has exactly (edges − E_k) edges (assertion).

## Accepted, rejected, or modified

- Ian chose 5 graphs, η ∈ {1, 0.2}, no k = 1000 and n = 10⁴, and accepted the script and
  experiment names. Not yet reviewed by Bernat or Davide.

## Related commit / pull request

- EXP-I07-CM: commit `97c7232`; EXP-I07b-CM: not yet committed

## Addendum (2026-11-20)

- EXP-I07b-CM was committed in `7443507` (the line above, written before that commit,
  says "not yet committed").
