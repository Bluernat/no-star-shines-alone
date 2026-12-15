# AI use

We used Claude Code (Sonnet 5, 5.5; Opus 5, 5.5). Every session that shaped the work has a
record in `PROMPTS/` (25 sessions). These records cover only the work done with the AI.
Reading the papers, the derivations on paper, the group meetings and the code we wrote
ourselves have no record, so the records make the AI's share look larger than it was.

## What the AI did

- **Code:** helped write the faster star simulators (from our own), the experiment
  scripts and notebooks of Part 3(b) and of Experiments 3–4, from our designs. The first
  simulators and the graph generators are ours.
- **Theory:** checked our heuristics step by step and helped write their final version;
  wrote out the short proof of Lemma 5.2. Lemma 4.2 is a standard bound that the report states without proof.
- **Sources:** checked theorem numbers and hypotheses against the papers, and found two
  more papers (SRC-008, SRC-009).
- **Report:** drafted sections from our notes and results, and edited at our request. We
  revised everything by hand.

## What we decided or corrected

- Removed the AI's first simulators and wrote our own (Oct 15).
- Time cap T = 100 questioned and checked (DEC-001).
- Round-failure test: the AI misread η; corrected by Davide.
- Report: removed a wrong O(log n) claim, a wrong citation for unpenalised SIS, and an
  overclaim ("we prove two results ourselves"); replaced the introduction example.

## How we checked

- Simulators against exact mean extinction times on small graphs (`code/check_simulator.py`).
- Key runs repeated by us; the Figure 6 rerun reproduces the original numbers exactly.
- Theorems checked against the papers. SRC-008 and SRC-009 still need a check by one of us.

## Group reflection

*To be written by the group.*
