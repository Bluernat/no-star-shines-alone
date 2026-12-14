# Session: Part 3(b) setup — simulation protocol and parameter scan

- **Date:** 2026-11-20 to 2026-11-21
- **Participating student:** Bernat
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Claude Opus 5.5 (claude-opus-5-5)
- **Branch:** bernat
- **Files affected:** `code/part3b.ipynb` (created), `AI/DECISIONS.md`
  (DEC-001), this record.
- **Purpose:** carry out section A (Setup, items 1–2) of the group's Part 3(b)
  work plan (`Report_state.pdf`), using the existing `generate_cm.py` and
  `simulate_sirs_cm.py`.

## Initial prompt (paraphrased)

Bernat explained that the group had finished the warm-up, chosen
extension (b), and written a step-by-step work plan (`Report_state.pdf`). Bernat
asked for a notebook covering only section A (Setup), to be run and checked,
and asked that no other files be created or edited without Bernat's approval.

## Follow-up prompts that changed the result (paraphrased)

1. Add the package installs at the top of the notebook so it runs in the
   group's virtual environment.
2. After running the notebook: are these results what the theory
   predicts?
3. What exactly is being measured: what is p, whose survival, and how should
   the transition table be read?
4. Why T = 100? Do the papers use a time cap, and what does the mathematics
   being tested actually say?
5. Add a "fraction alive vs t" check. Given the questions in part (b), do we
   need very large n or long times at all?
6. Record the resulting protocol decision and this session.

## What the AI contributed

- **Code (AI-written, on request):** `code/part3b.ipynb`, containing:
  - the standard run `run_point` (5 graphs × 20 runs, 5 random initial
    infected vertices, survival probability and prevalence among survivors);
  - the seed rule;
  - sanity checks;
  - the parameter grid and quick scan with its plot and transition table;
  - the pinned `%pip install` cell;
  - the fraction-alive-vs-t check.
- **Explanations:** what the survival probability p estimates, and how to
  read the transition table.
- **Reading of sources:** checked the statement of [4] Thm 1.2 (SRC-004,
  pp. 2–3), which assumes an all-infected start and gives exp(Θ(n)) survival,
  and the simulation method of [6] (SRC-006, App. C: quasi-stationary method,
  no time cap). Pointed out that T = 100 was an AI default, not taken from
  the papers.
- **Interpretation:** interpreted the scan and the fraction-alive plot, and
  recommended the protocol recorded in DEC-001.
- **Issues flagged:** the work plan refers to `simulate_sirs_fast.py` while
  the file is `simulate_sirs_cm.py`; `AI/PROJECT.md` defines extinction as
  "all susceptible", while the plan and code use I = 0; the import in
  `fig3_survival_vs_dmax.py` probably fails.

## What the student accepted, rejected, or modified

- **Accepted** the notebook. Bernat ran it end to end in the group's venv and
  got the same numbers as the AI's test run.
- **Questioned the protocol.** Bernat challenged the arbitrary T = 100 and
  asked for a check that justifies it. That check led to DEC-001.
- **Asked whether large n and long times are needed** for the part (b)
  questions. The answer narrowed the use of n = 10⁵ to selected points.
- **Approved DEC-001.**
- **Not yet decided:** extending λ above 1 for τ > 3; keeping prevalence in
  the scan; rechecking the plateau at η = 0.2.

## How this was checked

- Exact small case: at λ = 0 the mean extinction time is 2.287 ± 0.009,
  against the exact H₅ = 2.283.
- At λ = 5 every run survived. Repeated calls give identical results.
- Bernat's run in the group's venv reproduced the AI's test run exactly.
- Theorem statements were checked against the source PDFs, not against
  summaries.
- Package versions: Python 3.12, numpy 2.3.5, numba 0.62.1,
  matplotlib 3.11.2.
- Scan and check outputs are numerical evidence at finite n and T only; they
  do not test the asymptotic claims of [4].

## Related commit / pull request

- To be added after commit.
