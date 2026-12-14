# Decision log

Record choices that affect the direction, interpretation, or reproducibility of
the project. Do not record every small edit. Keep old decisions, and mark them
as superseded if the group later changes its mind.

Use IDs `DEC-001`, `DEC-002`, and so on.

## Entry template

### DEC-___ — Short title

- **Date:** YYYY-MM-DD
- **Status:** active / superseded
- **Decision:**
- **Alternatives considered:**
- **Reason:**
- **Consequences or limitations:**
- **Approved by:**
- **Related attempt, source, experiment, data, or proof IDs:**
- **Related prompt log, commit, or pull request:**

---

## Decisions

Add new entries above older entries.

### DEC-001 — Part 3(b) simulation protocol: time cap and network sizes

- **Date:** 2026-11-21
- **Status:** active
- **Decision:** For the Part 3(b) survival experiments (work plan in
  `Report_state.pdf`, items 1–2), a run "survives" if I > 0 at
  T_max = 100, starting from 5 uniformly random infected vertices.
  n = 10⁴ is the working size; n = 10⁵ is used only for selected points
  (items 9–10 and confirmation of key figures); n = 10³ is reported only as a
  finite-size comparison.
- **Alternatives considered:** larger caps (T = 1000 or more); the
  quasi-stationary method of [6] (SRC-006, App. C: relaxation 10⁵, averaging
  10⁶–10⁸); running the full grid at n = 10⁵.
- **Reason:** The fraction of runs alive against t (T = 1000, η = 1,
  τ ∈ {2.5, 3.5}, λ near p ≈ 1/2, 40 runs per curve, `code/part3b.ipynb`)
  shows, at n = 10⁴, early extinctions before t ≈ 20 and then no further
  deaths up to t = 1000, so p at T = 100 equals p at T = 1000. At n = 10³
  the fraction alive keeps decaying and every run is dead by t ≈ 200, so p
  there depends on T. The questions of 3(b) (influence of d_max,
  localisation, comparison of τ, λ, η) are comparative and only need a
  definition that separates fast extinction from an established epidemic.
  One run at n = 10⁵, λ = 1 takes about 11 s, so 100 runs per point on the
  full grid is not feasible.
- **Consequences or limitations:** At n = 10⁴, p essentially measures the
  probability that the 5 initial infections establish an epidemic, not the
  exp(Θ(n)) survival time of [4] Thm 1.2. That theorem starts from all
  vertices infected, and exponential times cannot be reached numerically.
  Items 9–10 can only show trends in n, with censored runs marked. These
  checks used η = 1 only; the plateau should be rechecked at η = 0.2.
- **Approved by:** Bernat
- **Related attempt, source, experiment, data, or proof IDs:** SRC-004,
  SRC-006
- **Related prompt log, commit, or pull request:**
  `AI/PROMPTS/2026-11-20-part3b-setup.md`
