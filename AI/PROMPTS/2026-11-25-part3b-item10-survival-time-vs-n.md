# Session: Part 3(b), item 10 — survival time against n

- **Date:** 2026-11-25
- **Participating student:** Ian
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Opus 5.5 (claude-opus-5-5)
- **Branch:** `ian-part3b`
- **Files affected:** `AI/EXPERIMENTS.md` (EXP-I12-CM), `code/item10_survival_time_vs_n.py`
  (new), `results/item10/`
- **Purpose:** item 10 of the Part 3(b) plan: median survival time against n at small
  fixed λ, for τ < 3 and τ > 3.

## Prompts

> let's move to item 10

The AI restated item 10, pointed out that with 5 random starting vertices at small λ the
median would measure early deaths, listed three starting states ((a) all infected,
(b) 10 % random infected, (c) 5 random vertices with an upper quantile), proposed sizes,
λ = 0.4·λ\* and 0.6·λ\*, T_max = 10⁴, and asked six questions.

> 1. starting state b, but check 2. only the two 3. do only 0.2 and 1 4. two per tau 5. Is it necessary to do 10^5, it's gonna take forever 6. names are ok

The AI read SRC-004 (Theorems 1.1 and 1.2 start from all vertices infected; [HDM] is not
in the repository and is only described there), recommended switching to (a), said that
n = 10⁵ is not needed, and proposed stopping at larger n once the median is censored.

> Ok let's go a) and stop at 3*10^4, put this three prompts in and run

## What the AI contributed

- The design (starting-state options and the check in SRC-004; λ values from λ\* at
  n = 10⁵ of EXP-I11-CM; T_max = 10⁴; the censoring stop rule), the EXP-I12-CM plan, and
  the script `code/item10_survival_time_vs_n.py` (written in full by the AI).
- To read SRC-004 the AI installed `pypdf` into its scratchpad (not into the project
  environment).

## How this was checked

- SRC-004 statements read in the PDF text (Theorems 1.1, 1.2, and p. 3 on [HDM]).
- Before the run: λ = 0, all infected, n = 100: mean extinction time against the exact
  H_100 (assertion in the script).

## Accepted, rejected, or modified

- Ian first chose (b), asked for a check, then chose (a) after it; chose τ ∈ {2.5, 3.3},
  η ∈ {0.2, 1}, two λ per τ, sizes up to 3·10⁴, and accepted the names. Not yet reviewed
  by Bernat or Davide.

## Related commit / pull request

- not yet committed
