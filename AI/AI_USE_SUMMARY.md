# AI use

Tool: Claude Code (desktop app and VS Code extension); models Sonnet 5, Sonnet 5.5,
Opus 5, Opus 5.5. Full records: `PROMPTS/` (25 sessions). This summary was drafted with
Claude Code from those records.

## What we did and what the AI did

| Part | We | AI |
|---|---|---|
| Plan | Chose extension (b) and the penalty; wrote the Part 3(b) work plan; asked the question of each experiment | Proposed concrete designs on request: grids, numbers of runs, seed rules, control arms |
| Theory | Dada derived eq. (3) of the star heuristic; Bernat went through the round heuristic step by step | Wrote out the proofs of Lemmas 4.2 and 5.2 (standard arguments) and the written form of the heuristics |
| Code | Specified what to compute; ran everything locally and on Kaggle; compared with our own runs | Wrote most of the code: simulators, experiment scripts and notebooks, checks |
| Sources | Decided which results the report uses | Checked theorem numbers and hypotheses against the papers; found SRC-008 and SRC-009 |
| Report | Wrote the abstract; edited the report by hand throughout | Drafted most of the prose from our plans and results, and edited it at our request |
| Review | Decided what to keep | Audited drafts against the data and papers: stale figures, inconsistent numbers, claims stronger than the data |

## What we rejected or corrected

- T = 100 as a default cap: Bernat asked why; the check became DEC-001.
- η misread in the round-failure experiment: corrected by Dada (ATT-001).
- SIRS-vs-SIS script: Dada had it rewritten to follow the group's SIS code.
- "Penalised SIS dies in time log n": Bernat checked the paper; it proves a polynomial bound (ATT-004).
- "We prove two small results ourselves": Bernat noted both are standard; corrected.
- A penalised theorem cited for unpenalised SIS: Bernat objected; replaced (ATT-005).
- The AI's first example in the introduction: replaced at Bernat's request.
- Localisation experiments: Ian chose the observables and figure layout, and accepted or rejected the AI's parameters.

## How we checked

- Simulators against exact mean extinction times on small graphs (`code/check_simulator.py`), and against λ = 0 (harmonic number).
- Key points rerun by us; Kaggle copies build the same graphs as the local scripts; the Figure 6 rerun reproduces the original numbers exactly.
- Theorem statements checked against the PDFs. SRC-008 and SRC-009: AI only so far.

## Sessions

| Date | Student | Topic |
|---|---|---|
| 10-08 | Dada | repository set-up |
| 10-15 | Dada | source check, first simulator |
| 11-11 | Dada | SIRS star scaling |
| 11-11 | Ian | SIS scaling plan |
| 11-12 | Dada | root immunity; round failure; SIRS vs SIS hypotheses |
| 11-13 | Dada | results notebook, large η |
| 11-16 | Ian | fast SIS simulator, large λ |
| 11-19–11-25 | Ian | Part 3(b) items 1, 3–10 (network vs star, d_max, hub removal, localisation, thresholds) |
| 11-20 | Bernat | Part 3(b) set-up, DEC-001 |
| 11-22 | Dada | results for the tutor |
| 11-26 | Dada | permanent cuts, penalised network |
| 12-03–12-15 | Bernat | interventions, penalty, Experiments 3–4, report, this repository |
| 12-03, 12-05 | Ian | SIS network vs star; SIS vs SIRS localisation |

## Group reflection

*To be written by the group.*
