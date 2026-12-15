# Session: Part 3(b), item 3 — network started at its hub vs. a single star

- **Date:** 2026-11-20
- **Participating student:** Ian
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Opus 5.5 (claude-opus-5-5)
- **Branch:** `ian-part3b`
- **Files affected:** `AI/EXPERIMENTS.md` (EXP-I05-CM), `code/item3_network_vs_star.py`
  (new), `results/item3/` (`star_pilot.csv`, `network_vs_star.csv`, `network_vs_star.png`)
- **Purpose:** item 3 of the Part 3(b) plan: does one hub explain the survival?
- **Earlier record:** `AI/PROMPTS/2026-11-19-part3b-item1-standard-run.md` (items 1–2).

## Prompts

> So item 1 is done, item 2 will be done with the last scan, let's move to item 3

The AI proposed a setup (n = 10⁴, τ = 2.5, η = 1, a star-only pilot to choose λ) and
asked three questions.

> 1.  I would test different values, what combinatons do you think are the best?

> 2. output here is better figure and csv and 3. new code with the name you suggested. Quick question, the paper says to test it on lambda wheret he star dies quickly, why is lambda* a good option?

> yes do it

> and put the conversation for item 3 in prompt

> The plots are not really clear, is there a way to view them better?

The AI redrew the figure with colour for network vs. star (one thin line per graph)
instead of one colour per graph.

## What the AI contributed

- The combinations τ ∈ {2.5, 3.3} × η ∈ {0.2, 1, 5}, with one λ per τ taken from the
  parameter table (0.271 and 0.647) so that only η varies within a τ, and η = 5 as a
  control where the star itself is expected to survive (Part 2 formula). Ian asked for
  "different values"; the specific choice is the AI's.
- The answer to Ian's question on λ: λ\* is chosen for the network side (smallest λ where
  the network still survives clearly); whether the star dies quickly there must be
  checked, hence a star-only pilot before the main runs.
- The EXP-I05-CM plan and the script `code/item3_network_vs_star.py` (CSV and figure
  output as Ian chose; name proposed by the AI and accepted), the pilot and main runs,
  the figure, and the results and interpretation in EXP-I05-CM. After the pilot the AI
  started the main runs without asking again, since the pilot met the rule written in
  the plan.

## How this was checked

- Single vertex (K = 0): mean extinction time 1.015 ± 0.016 (exact 1).
- Star results of the main run equal those of the pilot (same seeds).
- λ chosen by the rule written in the plan before the pilot (stars at η = 0.2 and 1 must
  die well before T_max); the pilot met it at the upper candidates.
- The AI found a plotting error in the first figure (curves dropping to 0 at T_max) by
  looking at it, fixed it, reran, and checked that the CSV was identical.

## Accepted, rejected, or modified

- Output format (CSV and figure) and script name chosen by Ian.
- Not yet reviewed by Bernat or Davide.

## Related commit / pull request

- not yet committed
