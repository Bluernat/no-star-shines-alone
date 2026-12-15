# Session: Part 3(b), item 8 — survival probability against λ

- **Date:** 2026-11-25
- **Participating student:** Ian
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Opus 5.5 (claude-opus-5-5)
- **Branch:** `ian-part3b`
- **Files affected:** `AI/EXPERIMENTS.md` (EXP-I10-CM), `code/item8_survival_vs_lambda.py`
  (new), `results/item8/` (three figures)
- **Purpose:** item 8 of the Part 3(b) plan: figures of survival probability against λ,
  one curve per τ, one figure per η.

## Prompts

> Let's move to item 8, what should we do

The AI noted that the λ scans of item 2 already contain all the data, so no new runs are
needed, proposed one figure per η with panels n = 10³, 10⁴, 10⁵ and the caveats to show
(T_max = 500 at n = 10⁵, partial λ range there, η = 0.2 not at a plateau), and asked
which sizes, how to log it, and the names.

> all three as panels, add as a new short experiment, names are ok, put this prompts in

## What the AI contributed

- The proposal above; the short "analysis only" entry EXP-I10-CM; the script
  `code/item8_survival_vs_lambda.py` (written in full by the AI); the figures and the
  description of what they show. The title of the η = 0.2 figure was split over two lines
  after the first version was cut off.

## How this was checked

- The script reads the scan CSVs directly; the crossings of the survival-1/2 line were
  compared by eye with the λ\* values of the parameter table.

## Accepted, rejected, or modified

- Ian chose all three sizes as panels, a new short experiment entry and the names. Not
  yet reviewed by Bernat or Davide.

## Related commit / pull request

- not yet committed
