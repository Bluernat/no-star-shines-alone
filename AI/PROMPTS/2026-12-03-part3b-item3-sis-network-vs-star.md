# Session: Part 3(b), item 3 for SIS — network started at its hub vs. a single star

- **Date:** 2026-12-03
- **Participating student:** Ian
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Opus 5.5 (claude-opus-5-5)
- **Branch:** `ian-part3b`
- **Files affected:** `code/simulate_sis_cm.py` (new), `code/check_simulate_sis_cm.py`
  (new), `code/item3_sis_network_vs_star.py` (new), `results/item3_sis/`
  (`star_pilot.csv`, `network_vs_star.csv`, `network_vs_star.png`)
- **Purpose:** repeat the item 3 comparison (EXP-I05-CM) with SIS instead of SIRS.
- **Earlier record:** `AI/PROMPTS/2026-11-20-part3b-item3-network-vs-star.md` (item 3, SIRS).

## Prompts

> Hi man I need to run the same simulation of item3, so star vs network, but on SIS, can we do that?

The AI wrote the simulator, checks and script, ran a star-only pilot and the main
comparison at the item 3 λ, and reported results; it proposed (not run) a second main
run at lower λ where the SIS stars die.

## What the AI contributed

- `code/simulate_sis_cm.py`: no SIS simulator for the configuration-model graphs existed
  (`simulate_sis.py` is the NetworkX one from §1, always seeding node 0). The AI copied
  the group's `simulate_sirs_cm._simulate` and removed the R state (healing I → S);
  otherwise the algorithm and interface are unchanged (no `eta` argument).
- `code/item3_sis_network_vs_star.py`: same structure as `item3_network_vs_star.py`
  (n = 10⁴, the 5 graphs of `make_graphs`, T_max = 1000, 100 runs per arm, same check
  times and CSV columns, plus a λ²K column). Seed `[a, round(100τ), 999, round(1000λ), g, r]`,
  with 999 in the η slot marking SIS. `main` defaults to the item 3 λ (0.2714 for
  τ = 2.5, 0.6475 for τ = 3.3) and accepts other λ on the command line.
- Pilot λ grid (AI's choice): τ = 2.5: 0.025, 0.05, 0.1, 0.1758, 0.2714;
  τ = 3.3: 0.05, 0.1, 0.2, 0.4192, 0.6475. The AI flagged before running that at the
  item 3 λ the SIS star itself should survive (λ²K ≈ 20–370), unlike SIRS at η = 0.2, 1.
- Results (fraction alive at T_max, network / star): τ = 2.5, λ = 0.271: 0.97–1.00 /
  0.91–1.00; τ = 3.3, λ = 0.647: 0.91–1.00 / 0.53–1.00. Interpretation proposed by the AI:
  for SIS at these λ the largest hub alone largely explains survival (like the SIRS
  η = 5 control); for τ = 3.3 the star curves are still falling at T_max, so "star
  survives" holds only up to T_max = 1000.
- Suggested follow-up (not run, decision left to the students): main at λ = 0.1
  (τ = 2.5) and 0.4192 (τ = 3.3), where 4 of 5 stars die in the pilot.

## How this was checked

- `code/check_simulate_sis_cm.py`: single vertex mean 1.008 ± 0.007 (exact 1); single
  edge, exact E[T] = 1 + λ/2: λ = 2 gave 2.004 ± 0.016, λ = 0.5 gave 1.270 ± 0.010
  (2.1 SE) and 1.2537 ± 0.0030 on a 200 000-run recheck; star K = 10, λ = 0.5: 3.806 ± 0.029
  vs. 3.866 ± 0.058 from the group's NetworkX `simulate_sis`.
- Star results of the main run match the pilot at the same λ (same seeds).
- The AI looked at the figure for plotting errors.
- Environment: as for item 3 (Ian's laptop, 6 threads); pilot 10 s, main 2 min.

## Accepted, rejected, or modified

- Not yet reviewed by Ian, Bernat or Davide. No `AI/EXPERIMENTS.md` entry written yet.

## Related commit / pull request

- not yet committed
