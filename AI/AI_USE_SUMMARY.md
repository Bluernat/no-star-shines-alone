# Final AI-use summary

A short map of the substantial AI use in this project. The evidence is in the session
records in `AI/PROMPTS/` (25 sessions, all three of us) and in the Git history of the
original repository, `github.com/davidelauro/SIRS-on-STARS`. This file was drafted with
Claude Code from those records; the group should check the wording before submission
and write the reflection at the end itself.

## Tools used

| Tool and interface | Visible model, if known | Main uses |
|---|---|---|
| Claude Code, desktop app | Sonnet 5, Opus 5 | repository set-up, literature sweep, first simulation core (Dada, October) |
| Claude Code, VS Code extension | Sonnet 5.5 | star-graph experiments and the results notebook (Dada, November) |
| Claude Code, VS Code extension | Opus 5.5 | configuration-model experiments of Part 3(b) (Ian); calibration, Experiments 1–4, report drafting and editing, this repository (Bernat) |

## Substantial contributions

- **Planning and project design:** the group chose the extension, wrote the Part 3(b)
  work plan and asked the questions of each experiment. The AI proposed many concrete
  designs on request: parameter grids, numbers of runs, seed rules, control arms (for
  example the random-removal control and the 1.5 λ₅₀ rule). Each record says which
  choices were the AI's. See `2026-11-11-sis-scaling-experiment-plan.md`,
  `2026-11-20-part3b-item3-network-vs-star.md`, `2026-12-03-interventions.md`.
- **Mathematical arguments or completed proofs:** no new theorem. The AI drafted the
  written proofs of the two standard lemmas (bounded degrees, Lemma 4.2; SIRS below
  SIS, Lemma 5.2) and the written form of the heuristics in Sections 3–5. Dada derived
  equation (3) of the star heuristic without the AI
  (`2026-11-13-notebook-and-h1-large-eta.md`). Bernat went through the round heuristic
  step by step with the AI, and it was rewritten so that every step is justified
  (`2026-12-03-interventions.md`, December 13–14).
- **Code, simulations, or data processing:** most of the code was written by the AI on
  our request: the simulators, the experiment scripts and notebooks, and the
  checks. We specified what to compute, ran the code ourselves (locally and on
  Kaggle), and compared results with our own runs. Each record lists the files the AI
  wrote.
- **Literature or dataset search:** the AI checked theorem statements against the
  papers (theorem numbers, hypotheses, what a result does not say) and found two
  sources that we added: He–Dhara–Mukherjee 2026 (SRC-008) and Mountford–Mourrat–
  Valesin–Yao 2016 (SRC-009). See `AI/SOURCES.md`.
- **Figures, tables, or interpretation:** the AI produced the figures from the
  scripts and drafted first interpretations. The interpretations in the report were
  discussed and in several cases changed by us (see below).
- **Report drafting or editing:** substantial. The AI drafted most of the prose of
  `report/report.tex` from our plans and results, and edited it over many sessions at
  our request. The abstract is our own text. We edited the report by hand throughout,
  and the AI was told to keep those edits.
- **Criticism, checking, or debugging:** the AI audited drafts and notebooks against
  the data and the papers, and found stale figures, inconsistent numbers and claims
  stronger than the data (`2026-11-13-notebook-and-h1-large-eta.md`).

## What the group rejected or changed

- The AI chose T = 100 as a default time cap. Bernat asked why, and the check that
  followed became DEC-001 (`2026-11-20-part3b-setup.md`).
- In the round-failure experiment the AI first treated η as a fitted exponent. Dada
  corrected it (`2026-11-12-round-failure-probability.md`).
- Dada asked for the SIRS-vs-SIS script to follow the structure of the group's SIS
  code, and the AI's first version was rewritten (`2026-11-12-sirs-vs-sis-hypotheses.md`).
- The report first said that penalised SIS dies out in time of order log n. Bernat
  asked whether the paper says this. It does not: the paper proves a polynomial
  bound, and the report now says only that.
- The introduction said "we prove two small results ourselves". Bernat pointed out
  that both are standard arguments, and the sentence was corrected.
- Section 4 cited a penalised result for unpenalised SIS. Bernat objected, and it was
  replaced by a direct reference (SRC-009).
- Bernat found the AI's first example in the introduction unsuitable, and it was
  replaced at Bernat's request.
- Ian chose the observables and the figure layout of the localisation experiments, and
  accepted or rejected the AI's parameter proposals (records of November 20–25).

## How the group checked the work

- Simulators: exact small cases (λ = 0 against the harmonic number; mean extinction
  times from the linear equations of the Markov chain on a star and on a path,
  `code/check_simulator.py`), repeat runs with the same seeds, and a check that the Kaggle copies of the scripts
  build the same graphs as the local scripts.
- Results: we reran key points ourselves and compared with the AI's runs
  (`2026-11-20-part3b-setup.md`).
- Sources: theorem statements were checked against the PDFs, not against summaries.
  SRC-008 and SRC-009 were checked by the AI only and still need a check by one of us.
- Heuristics and proofs: Bernat went through the star heuristic step by step
  (December 13–14); the bounded-degree and coupling proofs are standard and short.

## Remaining limitations

- Experiments 1 and 2 are being rerun with the final design; until then the report
  shows their first version.
- The raw data of Experiments 3 and 4 is not in this repository (see `README.md`).
- SRC-008 and SRC-009 have not yet been confirmed by a group member.

## Group reflection

*To be written by the group: where AI helped, where it was unreliable, and what we
learned or decided ourselves.*
