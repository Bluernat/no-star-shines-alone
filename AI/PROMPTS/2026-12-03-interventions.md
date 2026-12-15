# Session: intervention experiment, with and without degree penalty

- **Date:** 2026-12-03
- **Participating student:** Bernat
- **AI tool and interface:** Claude Code, VS Code extension
- **Visible model name:** Claude Opus 5.5 (claude-opus-5-5)
- **Branch:** bernat
- **Files affected:** `code/interventions.ipynb` (created),
  `results/interventions.npz`, `results/fig_interventions_survival.png`,
  `results/fig_interventions_rate_removed.png`,
  `results/fig_interventions_vs_rate.png` (generated), this record.
- **Purpose:** design, run and plot a simulation comparing three
  interventions on heavy-tailed networks with and without degree penalty,
  for SIS and SIRS.

## Initial prompt (paraphrased)

Bernat pointed to `report/report_draft.tex` and `project-sheet.pdf` as the
state of the project. Heavy-tailed networks with and without degree penalty
behave differently for SIS and SIRS. Bernat asked for a simulation of three
interventions: (1) removing the top-k hubs, (2) removing k random vertices,
(3) removing D_k random edges, where D_k is the number of edges removed by
(1). The interventions should be run on the ordinary heavy-tailed network and
on the degree-penalised one, in a notebook, with high-quality plots that carry
a clear message. Bernat left the details of the experiment design to the AI.

## Follow-up prompts that changed the result

1. (2026-12-03) The choice μ = 0.6 is arbitrary; the conclusion should not
   depend on it. Bernat also asked for the experiments on the threshold in μ
   for penalised SIS (theory: 1/2) and SIRS (no theory), robust over
   parameters and configurations, ending with a large SIRS run.
2. (2026-12-04) Bernat asked for one self-contained notebook to run on Kaggle,
   so the long runs do not need the laptop.

## Follow-up work (AI-written, on request)

- **Theory point raised by the AI.** The exponential-vs-polynomial threshold
  at μ = 1/2 is [5] Thm 2.2–2.3 for the *product* penalty, on any graph. For
  the max penalty with τ < 3, [5] Thm 2.8(b) gives long survival up to
  μ < 3 − τ, so the threshold is not 1/2 there.
- **`code/interventions.ipynb`:** new section repeating the interventions
  for μ ∈ {0, 0.2, 0.4, 0.5, 0.6, 0.8}, with the max and the product penalty
  and λ recalibrated per setting. Fig. 4 shows
  k*(D_k random edges) / k*(top-k hubs) against μ.
- **`code/penalty_threshold.ipynb`** (new): product penalty, all vertices
  initially infected, T = 100. λ₅₀(n) comes from a bisection plus a logistic
  fit by maximum likelihood; the exponent of λ₅₀ ∝ n^α is compared with an
  AI star heuristic, β = −2(τ−1)α ≈ max(1 − 2μ, 0). This heuristic is not a
  theorem. Stages: main (τ = 2.5), robustness in η and in τ, and a
  high-resolution SIRS run.
- **`code/kaggle_experiments.ipynb`** (new): a self-contained copy of both
  computations, with the same seeds, resumable, and a time budget of 11 h.
  Checked locally: its graphs are identical to `generate_cm.py`, it runs end
  to end with small settings, and it resumes.
- **Pilot result** (SIS, product penalty, τ = 2.5, n = 10³–10⁵, 3 graphs ×
  24 runs per bisection step): α = −0.26, −0.10, −0.03, −0.03 at
  μ = 0, 0.25, 0.5, 0.75; λ₅₀ > 1 for μ ≥ 1/2. This is consistent with
  Thm 2.2–2.3. Finite-size resolution is about ±0.1 in μ.
- **Status:** completed on Kaggle (Bernat, 2026-12-04). The output is in
  `results/interventions_mu_sweep.npz` and
  `results/penalty_threshold_raw.csv`.
- **Checks of the Kaggle output:**
  - all 221 threshold points are present, 12 rows each, with no duplicates;
  - the 288 rows computed on the laptop are reproduced exactly;
  - the λ calibrations of the μ-sweep match the laptop's partial run.
- **Analysis change:** the slope error now comes from the scatter of the
  log–log fit, not from the per-point binomial fits. The binomial errors
  ignored graph-to-graph variation of λ₅₀ and were 2–10× too small.

## Results of the follow-up (numerical, n ≤ 10⁵, T = 100)

- **Interventions against μ:** k*(D_k random edges) / k*(top-k hubs)
  decreases monotonically in μ, for SIS and SIRS and for both penalties.
  - It goes from about 10 at μ = 0 to about 0.1 at μ = 0.8.
  - It crosses 1 near μ ≈ 0.4 (max penalty) and μ ≈ 0.3 (product penalty).
  - So the flip found at μ = 0.6 is not specific to 0.6.
  - Removing k random vertices never halves p_T for k ≤ 3000, except at
    μ ≥ 0.6.
- **Threshold, product penalty:** for SIS and SIRS alike, β decreases
  smoothly in μ and flattens at about 0.05–0.15 from μ ≈ 0.5 on. There is
  no sharp kink at these sizes.
  - λ₅₀ > 1 at every n for μ ≥ 1/2, consistent with Thm 2.2.
  - The SIRS β lies about 0.03–0.06 above SIS for μ ∈ [0.3, 0.6], about
    2σ per point (the points are correlated). This is a hint, not a
    finding.
  - The star heuristic matches the trend and the scale, not the details:
    the τ = 2.8 points lie below it at small μ.
- **AI argument, not checked by the students:**
  - Under the standard graphical construction, the infected set of SIRS is
    contained in that of SIS, from the same start.
  - So [5] Thm 2.2–2.3(b) would also give extinction of penalised SIRS for
    λ < 1 when μ ≥ 1/2.
  - If correct, the open SIRS question is only μ < 1/2.

## What the AI contributed

- **Experiment design (AI choices, to be reviewed by the students):**
  - n = 10⁴ and T = 100, with 5 initial infected vertices (DEC-001);
  - τ = 2.3 and max penalty with μ = 0.6, so that 1/2 < μ < 3 − τ
    ([5] Thm 2.8(b));
  - λ = 0.3 without penalty and λ = 1.5 with it, chosen so that the intact
    graph survives in about 90% of runs;
  - SIRS with η = 1, and SIS as SIRS with η = 10⁶;
  - 8 graphs × 25 runs per point, with paired seeds;
  - the penalty uses the degrees before the intervention, following the
    report's definition of an intervention as setting the rates of the
    removed edges to 0.
- **Code (AI-written, on request):** `code/interventions.ipynb`, containing
  a copy of the group's simulator with a rate per half-edge (thinning), two
  checks of it, a λ calibration, a T-plateau check, the main sweep, three
  figures and a k* table.
- **Interpretation:** see "Results" below.

## Results

Numerical evidence only, from one setting: n = 10⁴, τ = 2.3, T = 100,
8 graphs × 25 runs per point. k* is the smallest budget k that halves p_T.

| setting | top-k hubs | k random vertices | D_k random edges |
|---|---|---|---|
| SIRS, no penalty | 66 | > 3000 | 569 |
| SIS, no penalty | 114 | > 3000 | 778 |
| SIRS, max penalty μ = 0.6 | 164 | 2903 (noisy) | 51 |
| SIS, max penalty μ = 0.6 | 479 | > 3000 | 144 |

- **Without penalty:** hub removal is the strongest intervention, and random
  vertices barely matter.
- **With penalty:** removing D_k random edges beats removing the hubs. Hub
  edges carry little rate (λ/d^μ), so at equal k they remove much less of the
  total infection rate (Fig. 2).
- **Per unit of infection rate removed** (Fig. 3), hub removal is still the
  most effective in both networks.
- SIS and SIRS behave alike in this design.

## What the student accepted, rejected, or modified

(to be filled in by Bernat)

## How this was checked

- **Simulator, equal rates:** identical to `simulate_sirs` on 20 runs.
- **Simulator, unequal rates:** on the path a–b–c with rates 0.3 and 2
  (SIRS, η = 1), the simulated mean extinction time is 1.6208 ± 0.0036
  against the exact value 1.6194 from the Markov-chain equations.
- **λ calibration:** intact p_T is 0.95 / 0.93 without penalty and
  0.80 / 0.82 with it (SIRS / SIS, 4 graphs × 15 runs).
- **T plateau:** the fraction alive is flat from t ≈ 6 to t = 1000 in all
  four settings (3 graphs × 10 runs each).
- **Environment:** Python 3.12, numpy 2.3.5, numba 0.62.1,
  matplotlib 3.11.2.
- **Execution:** the code cells were run in order as a script, since
  nbconvert is not installed. The notebook itself is saved without outputs.
- **Not tested:** other n, τ, μ, λ or η; long-time survival.

## Related commit / pull request

- To be added after commit.

## Follow-up (2026-12-05): Section 5 of the report, degree-penalised networks

- **Prompt (Bernat, summarised):** read the new `report_draft.tex` and the Bartha–Komjáthy–Valesin paper (SRC-005, arXiv:2310.07040); write Section 5 "Degree penalized heavy-tailed networks", about 2 pages, product penalty only, same structure and style as the rest of the report.
- **Mode:** LOCAL EDIT, only Section 5 of `report/report_draft.tex` (it replaced the placeholder).
- **AI contribution (all AI-written text, for the students to check):**
  - The penalised star, obtained by putting λK^{-μ} into Theorems 3.1–3.2.
  - Theorem 5.1 (= [5, Thm 2.3(a)]), with a check that our degrees meet its hypotheses through [5, Example 1.13].
  - Theorem 5.2 (= [5, Thm 2.2]), restricted to μ ∈ [1/2, 1]. Its proof is rewritten directly for the contact process instead of going through a branching random walk.
  - **AI observation 1:** bound (2.1) of [5] fails for μ > 1. A counterexample is a single infected vertex of large degree: its expected extinction time is at least 1.
  - **AI observation 2:** the tail bound in the proof gives τ_ext = O_P(log n) on the network, not only the O_P(poly n) stated in [5, Thm 2.3(b)].
  - Lemma 5.3, a coupling showing SIRS ≤ SIS, with its proof. This is AI-generated.
  - The core heuristic giving μ < (3−τ)/2, the open window, and Table 1. These are AI heuristics.
- **Checks:** the report compiles; 13 pages; no undefined references. All statements and page locations were checked against the text of SRC-005. Lemma 5.3, the proof of Thm 5.2, and the two observations still need to be checked by the students.
- **Accepted / modified:** to be filled in by the students.

## Follow-up (2026-12-05): Section 5 shortened; intervention-threshold Kaggle notebook

- **Prompts (Bernat, summarised):**
  1. Make Section 5 shorter and less AI-sounding, at most 2 pages; black-box the technical parts by citing the paper.
  2. Compare SIS without penalty and penalised SIS under interventions: is it true that unpenalised SIS with interventions has no threshold, and what happens with the penalty?
  3. Write the Kaggle notebook for this.
- **AI contribution:**
  - Section 5 rewritten twice. Now about 1.3 pages. One cited theorem (parts (a) and (b)) replaces the two theorems; the proof of [5, Thm 2.2] is removed; Lemma 5.2 has a short proof.
  - Heuristic answer (not proved):
    - top k hubs with k = o(n), or random removal of any fraction: no threshold;
    - a positive fraction of the hubs removed: bounded maximum degree, so a positive threshold;
    - same picture for μ < 1/2.
  - New `code/kaggle_interventions_threshold.ipynb`, built by an AI-written builder script in the session scratchpad (not in the repository):
    - λ₅₀(n) for SIS, τ = 2.5, μ ∈ {0, 0.3} (product penalty);
    - interventions: intact, top 10 hubs, top 1% hubs, 1% random vertices;
    - n from 10³ to 10⁵, 8 graphs × 25 runs per grid point;
    - resumable, with an 11-hour stop.
- **Checks:** smoke test locally with n ∈ {500, 1000}, 2 graphs × 4 runs. It runs end to end and writes the CSV and the figure. The full run will be on Kaggle.
- **Accepted / modified:** to be filled in by the students.

## Follow-up (2026-12-06): infected-time share plot

- **Prompt (Bernat, summarised):** at τ = 2.5, plot the cumulative share of total infected time against the fraction of vertices (largest degree first), for SIS and SIRS and many μ. The aim is to see whether the curve goes from above y = x to below as μ grows.
- **AI contribution:**
  - A pilot run, and the heuristic that a vertex's infection rate is about λ d^(1−μ). Both say the curve crosses y = x near μ = 1, not at μ = 1/2. The 1/2 of [5] is about survival, not location.
  - `code/infection_share.ipynb`, built from a builder script in the session scratchpad:
    - the simulator variant records per-vertex infected time on [20, 100];
    - λ = 1.5 × the survival λ for each μ;
    - μ ∈ {0, 0.25, …, 2}, 4 graphs × 10 runs, n = 10⁴.
- **Checks:** smoke test at n = 1000 with few runs. The curves are ordered in μ, and the crossing is near μ = 1 (SIS) and near μ = 1.25 (SIRS). The full run is left to the students.
- **Accepted / modified:** to be filled in by the students.
- **Addendum (2026-12-06):** at Bernat's request, the λ rule in `code/infection_share.ipynb` was changed from "1.5 × the smallest λ on a grid where 4/4 runs survive" to λ = 1.5 × λ₅₀.
  - λ₅₀ is estimated at T = 100 on the same graphs: 7 bisection steps, then 5 grid points, then a logistic maximum-likelihood fit.
  - Smoke-tested at n = 1000 with μ ∈ {0, 1, 2}.

## Follow-up (2026-12-07): report draft version 2

- **Prompt (Bernat, summarised):** the current `report_draft.tex` is poor in structure, readability and length. Read it, the past example reports and the project sheet. Write a new, better draft without touching the existing file. Plots come later: add the explanation of the four experiments, with a placeholder for each figure.
- **Mode:** structural revision, into a new file `report/report_draft_v2.tex`. `report_draft.tex` was left unchanged (its md5 was checked before and after).
- **AI contribution:** the whole v2 draft (AI-written prose, built from the students' v1 content and the sources).
  - Abstract.
  - One-page introduction with a list of contributions and a summary table (Table 1).
  - Model section compressed; product penalty only.
  - Star heuristics merged into one rounds argument.
  - Network section compressed into titled paragraphs.
  - Penalty section taken over unchanged.
  - New section on the simulation and experimental setup, with a parameter table.
  - Experiments 1–4, each with prediction / design / figure placeholder / reading / caveat.
  - Discussion, limitations, and Appendices A–B, with numbers taken from REPORT_GUIDE.md.
  - Each section opens with a grey "in short" box. Red TODO marks are left where results are missing.
- **Corrections relative to v1, all checked against the source PDFs:**
  - Thm 3.2 now includes the factor (1+λ)^{2η} of [2, Thm 1.3].
  - Thm 3.1 is stated with c = 1/10 as in [1, Lemma 1.1].
  - The notation clashes are removed: τ is no longer used for the extinction time, and μ no longer for the degree law.
  - The max-penalty Theorem 2.8 claim in the v1 introduction is replaced by the product-penalty statement.
- **Checks:** compiles; 13 pages with placeholders; no overfull boxes; no undefined references.
- **Accepted / modified:** to be filled in by the students.

## Follow-up (2026-12-07): Figure 6, penalised extinction times against n

- **Prompt (Bernat):** "so figure 6 i have the csv in Sirs_pen_against_n.csv and Sis_pen_against_n.csv, which i want you to do the 2 plots (we see in sis that the threshold is 0.5 from log to exp, and for sirs is open but we see similar things.) figure 5 i don't have it. so, change the v2.tex so it introduces this, well done, and remember to still amintin, don't change a lot, just that, think and do"
- **AI contribution:**
  - New script `code/fig_penalised_extinction_times.py`, which writes `results/fig_penalised_times_SIS.png` and `results/fig_penalised_times_SIRS.png`. They show the median and quartiles of the extinction time against n at λ = 0.9; medians at the cap are drawn as open markers.
  - Local edit of Experiment 4 in `report/report_draft_v2.tex`:
    - Design paragraph matched to the data that was actually run.
    - Figure 6 placeholder replaced by the two plots, with a caption.
    - Reading paragraph now gives the observed numbers.
    - Parameter-table row 4a updated.
    - `\graphicspath` added.
  - Figure 5 stays a placeholder (no data yet). Nothing else in v2 was changed; `report_draft.tex` is unchanged (md5 checked).
- **Assumption to confirm:** both CSVs come from τ = 2.5 runs.
- **Checks:**
  - Plots inspected visually.
  - v2 compiles: 13 pages, no overfull boxes, pages 10–11 inspected.
  - The medians quoted in the text were read from the CSVs.
- **Accepted / modified:** to be filled in by the students.

## Follow-up (2026-12-07): v2 Results matched to the group's experiments

- **Prompt (Bernat, summarised):** the experiments in v2 are not the group's. Ian and Davide will add theirs:
  1. Ian: a 4-panel figure, SIS and SIRS at τ = 2.5 and τ = 3.3, with many network runs against the star of the largest hub.
  2. Ian: delocalised infection, i.e. the share curve at μ = 0.
  3. Davide: removing the top k hubs against k random vertices.
  4. Penalised extinction times and the share curve for many μ.
  Use placeholders where the figures are missing, but fill in the text.
- **Mode:** local edit of Section 7 (Experiments 1–3 rewritten, Experiment 4 text on the share curve) and of the parameter table. The sentence in the limitations list naming "Experiment 3a" was replaced by a TODO.
- **AI contribution:**
  - Prediction, design and reading text for Experiments 1–3.
  - Placeholder figures, with TODOs for the parameters.
  - Figure 5 caption and its reading, taken from the n = 10⁴ share run.
  - Removed: the old candidate images (old fig3/fig4 and the interventions survival plot), the threshold figure and the edge-matched control.
- **Checks:** compiled (13 pages, no undefined references, no overfull boxes); results pages inspected.
- **Accepted / modified:** to be filled in by the students.

## Follow-up (2026-12-07): bounded-degree lemma (Lemma 4.2)

- **Prompt (Bernat):** "yess, do it, addd it. carefully thou". This refers to my proposal to add a lemma that supports Experiment 3.
- **Mode:** local edit of `report/report_draft_v2.tex`:
  - new paragraph "Bounded degrees" in Section 4, with Lemma 4.2, its proof and a remark on interventions;
  - Experiment 3 prediction now cites the lemma;
  - one bullet added to the list of contributions in the introduction.
- **AI contribution:**
  - **Statement:** on a graph with maximum degree D and rates λ_uv ≤ λ, λD < 1, SIS and SIRS satisfy P(τ_ext > t) ≤ n e^{−(1−λD)t} and E[τ_ext] ≤ (1 + log n)/(1−λD).
  - **Proof:** first moment. The rate of increase of the number of infected vertices is at most λDk and the rate of decrease is k; then Kolmogorov's forward equation, Grönwall and Markov's inequality.
  - **Remark:** removing the top fraction q of vertices leaves maximum degree below m ≤ 3 + q^{−1/(τ−1)} with high probability (law of large numbers). This gives a positive threshold, at least 1/23 for q = 1% and τ = 2.5.
  - The claim that removing a bounded number of hubs gives no threshold stays labelled as heuristic.
  - This is a standard argument; a verified reference is still to be found (a LaTeX comment marks this).
- **Checks:**
  - every step of the proof re-checked by hand;
  - m = 24 for q = 1%, τ = 2.5 computed;
  - SIS on a 20×20 torus (D = 4, λ = 0.2, 300 runs): simulated mean extinction time 13.1, below the bound 35.0 (scratchpad script, seed 1);
  - v2 compiles, 14 pages.
- **Accepted / modified:** to be filled in by the students.

## Follow-up (2026-12-07): Kaggle notebook for Experiment 3 (SIRS, top k against random k)

- **Prompt (Bernat):** "give me the kaggle notebook to run to show 3. Removing: 1) top k. 2) random k vertices on SIRS.."
- **AI contribution:** new `code/kaggle_removal_sirs.ipynb`, built by the scratchpad script `build_kaggle_removal.py`. Graph and simulator code are copied from the earlier notebooks.
  - **Design:** SIRS, η = 1, τ = 2.5, n = 10⁴, no penalty; protocol of DEC-001 (T = 100, 5 random initial infected vertices among those not removed).
  - **λ:** calibrated by bisection so that the intact network survives in about 90% of runs.
  - **Grid:** k ∈ {0, 1, 3, 10, 30, 100, 300, 1000}; 10 graphs × 20 runs per point; paired seeds.
  - **Removal:** a removed vertex gets rate 0 on all its half-edges.
  - **Outputs:** `removal_sirs_raw.csv` and `fig_removal_sirs.png`.
- **Checks:** smoke test at n = 2000 with 2 graphs × 5 runs. It runs end to end, the calibration converges, and the figure renders. Smoke results are not results.
- **Accepted / modified:** to be filled in by the students.
- **Addendum (same day): notebook upgraded at Bernat's request** ("a and b apply it", "also more runs so its more robust").
  - **(a)** n ∈ {2500, 10⁴, 4·10⁴}. λ is calibrated once at n = 10⁴ (10 bisection steps × 250 runs) and kept fixed for all n.
  - k grid {1, 3, 10, 25, 50, 100, 200, 400, 1000, 4000}, capped at 10% of n. It contains fixed k = 10 and 100 and the fraction 1% at every n.
  - Figure: survival against k and against k/n.
  - **(b)** the fraction of removed edges is recorded per run and tabulated.
  - 20 graphs × 25 runs = 500 runs per point; resume and 11-hour stop added.
  - **Checks:** smoke test at n ∈ {500, 1000, 2000} runs end to end. Timing at full size (local, single thread): about 0.3 s per run at n = 10⁴ and about 1 s per run at n = 4·10⁴. Estimated total about 4 h single-threaded, about 1–1.5 h on Kaggle's 4 CPUs.
- **Addendum 2 (same day): fraction only, red/blue figure** ("i want the code to just focus on that, the fraction ... red to be top, and blue random, and color tone with n").
  - The k grid is replaced by fractions q ∈ {0.04, 0.12, 0.2, 0.4, 1, 2, 4, 10}%, with k = qn, an integer at every n, so the points line up across n.
  - One panel: survival against the fraction removed. Hubs are drawn in reds (solid, circles), random vertices in blues (dashed, squares), with a darker shade for larger n; the intact network is shown as grey dotted lines.
  - The edge table is now per fraction.
  - **Checks:** smoke test at n ∈ {2500, 5000, 10⁴}, 15 runs per point; runs end to end and the figure was inspected.

## Follow-up (2026-12-07): Experiments 2 and 3 in v2 (Ian's localisation results; removal figure)

- **Prompt (Bernat, summarised):**
  - prepare v2 for the fraction-removal figure as if it existed;
  - take Ian's localisation results (pasted LaTeX), read and understand them, make them shorter and more professional, and put them in v2.
- **Mode:** local edit of Experiments 2 and 3 in `report/report_draft_v2.tex`, plus:
  - parameter-table rows 2–3 and the table caption;
  - one phrase in Experiment 4 ("the picture is that of Experiment 2", since the λ differ);
  - the limitations bullet on the initial condition (now names Experiment 3).
- **AI contribution:**
  - **Experiment 2:** Ian's text condensed to about half its length. Notation unified with the report: Ian's L(x) is the report's S(x); his concentration index G is kept.
  - **Experiment 2, kept:** all of Ian's numbers; two figures (`Localisation1.png`, `Localisation2.png`) with shortened captions.
  - **Experiment 2, dropped:**
    - the reference to Ian's "item 5" (deleting the edges of the largest hub), which is not an experiment in v2;
    - the minor remark on low-degree vertices in SIS against SIRS.
  - **Experiment 2, TODOs for Ian:** the definition of λ*; how the "larger rate" is defined.
  - **Experiment 3:** design text for `code/kaggle_removal_sirs.ipynb` and the figure `fig_removal_sirs.png`. Results are TODOs.
  - **Experiment 3, provisional number:** "about 25% against 2% of edges at q = 1%", from the smoke test, marked to be confirmed.
- **Checks:** compiled with stand-in images (15 pages, no overfull boxes or undefined references after shortening a table entry); results pages inspected.
- **Accepted / modified:** to be filled in by the students.

## Follow-up (2026-12-07): v2 compiled locally, all TODOs filled from the figures

- **Prompt (Bernat):** "create and compile latex in local, do it, so with report_draft_v2.tex ... fill the things that say: TODO, because most things we can actually say now ... just clean"
- **Mode:** local edits at every TODO in `report/report_draft_v2.tex`, plus factual corrections found while reading the figures. The local PDF is written to `report/report_draft_v2.pdf`; the build directory is in the scratchpad, with copies of `results/*.png`.
- **AI contribution:** all text below was written by the AI from the figures in `results/` (Ian's `network_vs_star.png`, `Localisation1/2.png`, and `fig_removal_sirs.png`):
  - abstract findings sentence;
  - repository URL (from `git remote`);
  - parameter-table rows 1–2;
  - results summary box;
  - Experiment 1: design (corrected: the figure shows survival curves, P(T > t)), caption and results;
  - Experiment 2: λ* described from the legends (just above the fitted threshold, about half the runs survive); "larger rate" read as 2.4× and 1.3× the fitted threshold;
  - Experiment 3: caption and results, with an explanation of why the curves for different n coincide, the edge-share formula 2h − h² (checked numerically: h = 0.143 and 26.6% at q = 1%), and a note that the bound of Lemma 4.2 is not sharp (λ < 1/10 at q = 4%);
  - discussion summary box and "Answer to the question";
  - limitations corrected (n ≤ 5.12·10⁴; Experiment 1's start; η ∈ {1, 0.2}).
- **Still unverified, flagged to Bernat:**
  - Ian's λ* and the larger-rate definition;
  - runs per graph in Experiment 1;
  - start condition of Experiment 2;
  - whether the repository is public.
- **Checks:** compiles locally (15 pages, no errors, no overfull boxes, no undefined references); all pages inspected; the numbers in the text were read off the figures.
- **Accepted / modified:** to be filled in by the students.

## Follow-up (2026-12-08): polish of v2 for the final report

- **Prompt (Bernat):** "now it's time to polish. this is the most important part of the project ... read papers ... abstract is not a good abstract ... title ... i don't want subtitle." Follow-up: "1. b). 2. i don't like the grey boxes. 3. i like the tikz diagram, we should add it ... go on"
- **Mode:** the students explicitly requested a whole-report polish of `report/report_draft_v2.tex`. `report_draft.tex` (v1) was not touched; its md5 was checked.
- **Writing guidance used:** Mensh & Kording, "Ten simple rules for structuring papers" (PLoS Comput. Biol., 2017), checked against the source:
  - context–content–conclusion structure;
  - abstract runs context → gap → "here we" → results → meaning;
  - results headings and figure captions state the finding.
  - Gopen & Swan could not be fetched (HTTP 503) and was not used.
- **AI contribution:**
  - **Title and abstract:** new title "No star shines alone", chosen by the students from options proposed by the AI. Abstract rewritten without specific numbers.
  - **Introduction:** rewritten in four paragraphs.
  - **Layout:** grey summary boxes removed.
  - **Results:** subsection titles and figure captions now state the findings.
  - **New TikZ diagram (Figure 1):** star versus core, drawn by the AI.
  - **Content corrections:**
    - Theorem 5.1(a) now requires 0 < μ < 1/2, matching SRC-005.
    - Unpenalised SIS now follows by monotonicity in the rates.
    - The SIS network entry in Table 1 is now exp(Ω(n)).
    - "No threshold" is defined as survival longer than any power of n at every λ.
    - He et al. is described as "exponential, or nearly exponential".
  - **Length:** the Section 4 summary and some repeated sentences were cut to keep 14 pages.
- **Checks:**
  - compiles locally with no errors, overfull boxes or undefined references (14 pages);
  - every page inspected as an image;
  - all 19 references cited.
- **Still open:**
  - Lemma 4.2 still lacks a verified reference for the first-moment argument;
  - the CSVs behind Figure 5 are not in `results/`;
  - the flagged items from the previous entry.
- **Accepted / modified:** to be filled in by the students.

## Follow-up (2026-12-08): narrative revision ("no single star; many together")

- **Prompt (Bernat):**
  - "We see stars, it always survies with SIS. we see that for SIRS fails. So we look at ... heavy tailed netowrks ... the idea is that a core sustains the epidemic ... many hubs are important, not just 1 ... then we present a more realistic aprox, the penalized by degree ... revise everything ... Don't change thaaat much."
  - After the plan: "yea. but in between, we also show where it sits, so it's not like black and white, it's in between."
- **Mode:** structural revision, approved after the AI presented a plan. Scope: `report/report_draft_v2.tex` only. Sections 2, 3 and 5 and all numbers, figures and caveats are unchanged. v1 is untouched (md5 checked).
- **AI contribution:** the following were written by the AI to the students' narrative:
  - new abstract;
  - introduction paragraphs 3–5, which state a new research question: "why a reinfecting epidemic survives on a heavy-tailed network when no single hub can sustain it, and whether it still does under a degree penalty";
  - one sentence in Section 4 making the core the central claim;
  - new lead-in for the Results section;
  - titles of Experiments 1 and 2;
  - an "in between" sentence in Experiment 2;
  - a lead-in for Experiment 3 framing it as a test of the hubs acting together;
  - discussion: first paragraph rewritten, and a "The degree penalty" paragraph replacing "Hubs still matter for control".
- **Overclaims the AI flagged and the students accepted:**
  - exponential survival through a core holds only for τ ∈ (2, 3); for τ > 3 survival is nearly exponential, through hierarchical stars;
  - SIRS for μ ≥ 1/2 and λ < 1 is proved to die out (Lemma 5.2 together with Bartha et al.); only μ < 1/2 is open;
  - the experiments support the core indirectly and do not isolate it.
- **Layout:** to keep 14 pages:
  - figures in Experiments 1, 2 and 4b were slightly reduced;
  - the bibliography is now `\footnotesize` with tighter spacing;
  - the sentence "Table 3 lists the parameters" was removed (Table 3 is still cited in Experiment 1).
- **Checks:** compiles with no errors, overfull boxes or undefined references; 14 pages; all pages inspected as images.
- **Accepted / modified:** to be filled in by the students.

## Follow-up (2026-12-08): style pass to make the prose read naturally

- **Prompt (Bernat):** "make it less ai generated, looking at other papers, at past reports, and make the writting correct. you know what ai means, super correct phrases, the rule of 3, not natural reading. also like the use of ":", f. ex: "...one picture of why: survival comes not...""
- **Mode:** whole-report style pass, requested explicitly. Scope: `report/report_draft_v2.tex` prose only. Definitions, theorem statements, proofs, equations, numbers, citations and figures are unchanged.
- **Reference style:** the prose of the three reports in `past_examples_reports/`, which uses plain connected sentences in the "we" voice and few colons or slogans.
- **AI contribution:** the following were rewritten by the AI:
  - the abstract, without the slogan ending;
  - introduction paragraphs 2–5;
  - the Table 1 caption;
  - sentences in Sections 3–5 that used colon reveals, aphorisms ("temporary immunity costs an exponential", "one exponential waiting time against one deadline…") or semicolon chains;
  - the Figure 1, 2, 3, 4 and 5 captions;
  - the Results lead-in, the Experiment 2 title and the Experiment 3 lead-in;
  - the discussion's first paragraph, the penalty paragraph and the open questions.
- **Content changes:**
  - "This shows that the hubs matter as a group" became "This suggests…", because of the edge-count caveat;
  - the abstract's penalty claim now states "at small infection rates";
  - the Table 1 caption says one hub is enough "for SIS with μ < 1/2".
- **Layout:** 14 pages. The "Limitations." heading got a lead-in sentence to avoid an orphaned heading.
- **Checks:** compiles with no errors, overfull boxes or undefined references; all pages inspected; v1 md5 unchanged.
- **Accepted / modified:** to be filled in by the students.

## Follow-up (2026-12-08): abstract rewritten as a motivated paragraph

- **Prompt (Bernat):** "i don't love the abstract, it's not very professional ... not technical enough, or not insightful enough ... there is no motivation behind it ... is like a list ... it should be: motivational+shwoings+results+conc"
- **Mode:** local edit of the abstract only, plus layout adjustments to keep 14 pages.
- **AI contribution:**
  - **New abstract** (written by the AI), structured as:
    1. motivation: hubs are believed to sustain epidemics, and this is true for SIS;
    2. gap: under SIRS a single hub survives only polynomially long, yet the configuration model with τ ∈ (2, 3) survives exponentially long;
    3. question;
    4. argument: an expander core, with the star contrasted with the core;
    5. simulation and proved results;
    6. penalty results (μ ≥ 1/2, λ < 1, O(log n), our Lemma 5.2; simulated switch between μ = 0.4 and 0.5);
    7. conclusion.
  - **Layout:**
    - Figure 2's source was moved before the Results heading;
    - float parameters were relaxed in the preamble (topfraction 0.85, textfraction 0.1, floatpagefraction 0.8);
    - Figure 3 was reduced to 0.72 of the text width.
- **Checks:** compiles with no errors, overfull boxes or undefined references; 14 pages. Every claim in the abstract was checked against the body (Sections 3–5 and Experiments 1–4). v1 md5 unchanged.
- **Accepted / modified:** to be filled in by the students.

## Follow-up (2026-12-08): abstract made less technical and more honest

- **Prompt (Bernat):** "why do you add: ", so there is no epidemic threshold." why? makes no sense. now it0s too techincal. i don't like : "an expander". and w ehave to be honest"
- **Mode:** local edit of the abstract. The preamble also got `\@secpenalty=0`, so pages are not ended early before section headings.
- **AI contribution:** abstract rewritten (by the AI):
  - removed "no epidemic threshold", "expander", the penalty formula, O(log n) and τ ∈ (2, 3);
  - credits the core mechanism to recent results ("Combining recent results, we explain…");
  - states that the simulations are consistent with the core but do not isolate it;
  - calls Lemma 4.2 "a simple argument";
  - says the penalised SIRS question is open below the critical penalty, and limits the simulated claim to "the sizes we could simulate";
  - replaces the earlier conclusion "persistence is a property of the network as a whole", an overclaim given Experiment 3, with "No single hub keeps a reinfecting epidemic alive, but removing a small fraction of the hubs is still an effective way to stop it."
- **Checks:** compiles with no errors, overfull boxes or undefined references; 14 pages. Page 7, which looked short in thumbnails, was checked at higher resolution and is full. v1 md5 unchanged.
- **Accepted / modified:** to be filled in by the students.

## Follow-up (2026-12-08): abstract written from scratch

- **Prompt (Bernat):** "it's not good enough, it's written as we were not good at what we do, like: "these hubs are often seen" ... more mathematical, more strucutred, methodical. Also, we jsut start with SIS process, we don't explain nothing ... delete the abstract ... start from 0 ... accurate and what we do, motivated"
- **Mode:** local edit of the abstract. The changes needed to stay at 14 pages are listed below.
- **AI contribution:** new abstract (written by the AI from scratch). Structure:
  1. setting (SIS and SIRS on the configuration model);
  2. one-sentence definition of both processes;
  3. known mechanism for SIS (star survives exp(λ²K), so the largest hub suffices for every λ);
  4. failure under SIRS (polynomial in K) versus exponential survival on the CM for τ ∈ (2, 3);
  5. explanation via a core of linearly many moderate-degree vertices (from the literature);
  6. our two lemmas;
  7. simulation results;
  8. penalty (μ ≥ 1/2 and λ < 1: logarithmic for SIS by Bartha et al. and for SIRS by our comparison; simulated switch between μ = 0.4 and 0.5);
  9. conclusion.
- **Layout changes to keep 14 pages:**
  - removed three sentences the surrounding text already covers: in Section 4, "This is the main point of the report…"; in Experiment 2, "Finally, where the infection sits…"; in Experiment 4, "This is why we judge the growth in n…";
  - tightened two discussion sentences (edge-matched comparison; model choices), with meaning unchanged;
  - Figure 3 reduced to 0.66 of the text width;
  - Limitations lead-in changed to "Our results have four main limitations."
- **Checks:** compiles with no errors, overfull boxes or undefined references; 14 pages; last pages inspected. v1 md5 unchanged.
- **Accepted / modified:** to be filled in by the students.

## Follow-up (2026-12-08): short abstract

- **Prompt (Bernat):** "nnono, defining sis and sirs is a mistake ... also, is too long. abstracts are not that way, cmon, you can do better than this"
- **Mode:** local edit of the abstract only.
- **AI contribution:** new abstract of about 180 words (written by the AI). It contains no definitions and runs:
  1. mechanism for epidemics without immunity;
  2. how immunity breaks it;
  3. the exponential-survival puzzle;
  4. the core explanation (from recent results);
  5. our two lemmas;
  6. simulations;
  7. penalty;
  8. conclusion.
- **Checks:** compiles cleanly, 14 pages; claims checked against the body.
- **Accepted / modified:** to be filled in by the students.

## Follow-up (2026-12-08): abstract in a natural narrative voice

- **Prompt (Bernat):** "very bad eh. natural speaking should be. normal, like when reading you see it, what we see, saw, done etc"
- **Mode:** local edit of the abstract only.
- **AI contribution:** abstract rewritten (by the AI) as a first-person account: what we look at, what we start with, what we explain, what we see in simulations, what we prove, and our conclusion.
- **Checks:** compiles cleanly, 14 pages; claims checked against the body.
- **Accepted / modified:** to be filled in by the students.

## Follow-up (2026-12-08): student-written abstract inserted

- **Prompt (Bernat):** "okay, i decided to do it on my own, this is the abstract: ... this, no change. and write the mail aswell"
- **Mode:** local edit. The abstract was replaced verbatim with Bernat's own text. The AI made no changes to its wording; the AI-written abstract versions above were not adopted.
- **AI contribution:** inserted the text, compiled, and drafted the presentation email around it.
- **Checks:** compiles cleanly, 14 pages.

## Follow-up (2026-12-09): headings changed to noun phrases

- **Prompt (Bernat):** "it's impossible that in a serious paper they put: "Experiment 1: no single star sustains SIRS", like this format. or also using frases for titles/subtitles ... change that"
- **Mode:** local edits of headings only, plus the Results lead-in sentence that described the old titles.
- **AI contribution:** headings renamed by the AI:
  - Section 3: "A single hub";
  - Section 4: "The configuration model";
  - Section 4 paragraphs: "SIS.", "SIRS.", "Spread within the core.";
  - Section 6: "Simulation methods";
  - Section 7.1: "Star and network";
  - Section 7.2: "Distribution of the infection";
  - Section 7.3: "Targeted and random removal";
  - Section 7.4: "Degree penalty".
  - The Results lead-in now numbers the experiments by subsection, so that "Experiment 1–4" in the text stays defined.
- **Checks:** compiles cleanly, 14 pages, no undefined references.

## Follow-up (2026-12-09): figure placement, λ notation in Table 3, abstract wording

- **Prompts (Bernat):**
  - "place the plots accordingly ... after compiling, look at how the pdf looks, if there is misalignment, or plots before, or after we want, change it"
  - "instead of puting at teh table 3, the 0.271, 0.647 exact, put the lambda50 or the simbolic thing we used ... in the abstract ... just add " rapid extinction when the penalization term μ >= 1/2""
- **Mode:** local edits.
- **AI contribution:**
  - **Placement:** Figures 4 and 5 now use `[htb]`, so each appears inside its own subsection, after the paragraph that introduces it. A first try with `[b]` pushed both to page 14 and was reverted.
  - **Orphaned heading:** the "SIRS." paragraph heading on page 4 got a one-sentence lead-in.
  - **Table 3:** the Experiment 3 rate is now written as λ₉₀ ≈ 0.39, defined in the caption as the rate at which the intact network with n = 10⁴ is alive at T in 90% of runs.
  - **Abstract:** the student's requested wording "the penalization term" was inserted verbatim.
- **Not done:** Experiment 1's rates (0.271, 0.647) are left as numbers. No source records how they were chosen; they do not match the λ* values in Ian's Experiment 2 legend (0.2 and 0.52 for SIRS with η = 1). Ian needs to confirm the rule.
- **Checks:** compiles cleanly, 14 pages; every page inspected; each float sits on the page where its subsection discusses it.

## 2026-12-09 — Rerun of Experiments 1 and 2 with a single lambda rule

**Prompt (Bernat):** "maybe it's better to redo the wrong experiments, or not precise experiments, and make a good rule, robust, instead of just asuming this ... take charge, run them, plot them". Later: "so lets cancel it, and just give me 2 different kaggle codes that i will run."

**AI contribution (Claude Code, Opus 5.5):**
- Rule: every process runs at 1.5 x its own lambda_50, the same rule as Experiment 4b. Experiment 2 also runs at lambda_50.
- `code/lambda50_calibration.py`, run locally to completion: n = 10^4, T = 10^3, 5 standard graphs x 40 runs per lambda, logistic fit, 500-sample bootstrap. lambda_50 [90% interval]:
  - tau = 2.5: SIS 0.1713 [0.165, 0.177]; SIRS eta=1 0.1806 [0.175, 0.187]; SIRS eta=0.2 0.2426 [0.239, 0.248].
  - tau = 3.3: SIS 0.4058 [0.399, 0.412]; SIRS eta=1 0.4907 [0.483, 0.498]; SIRS eta=0.2 0.6113 [0.604, 0.620].
  - Survival at T/2 is close to survival at T.
  - Outputs: `results/lambda50/`.
- `code/exp1_star_vs_network.py` and `code/exp2_where_infection_sits.py` (local versions). The Experiment 1 run was stopped at the student's request after tau = 2.5 had finished:
  - SIRS: network 97–100% alive at T, star 0–1%.
  - SIS: both 96–100%.
- `code/kaggle_exp1_star_vs_network.py` and `code/kaggle_exp2_where_infection_sits.py`: self-contained copies for Kaggle, with the lambda_50 values hard-coded. Same graphs (d_max checked), same seeds and same simulator as the local code.
- **Checks:**
  - small smoke runs of all four scripts;
  - G = 0 for equal rho and 1 - 1/n for a single vertex;
  - the logistic fit recovers 0.2 on synthetic data.
- **Status:** the Kaggle runs are pending (student). The report has not been updated yet.

## 2026-12-13 — Penalised extinction time stated as polynomial; core section expanded

**Prompt (Bernat):** "for the report we will just say what the paper says, that is pol. we will not be claiming anything new, the log thing ... 'The core (τ < 3)' kinda falls off the sky ... too short. also not intuitive ... 'Why a core works when a star does not.' which is key, goes together with the other part".

**Literature check (AI):**
- Bartha–Komjáthy–Valesin, Theorem 2.3(b), for the product penalty with mu >= 1/2 and lambda < 1:
  - arXiv v1 states extinction in O_P(poly(n)) time;
  - the published version (Forum Math. Sigma 14, e6, 2026) states O_P(sum d_i^{1-mu}) = O_P(|E|).
- No version states log n for the product penalty. Their Theta_P(log n) result is Theorem 2.9(a), for the max penalty.
- Ganesh–Massoulié–Towsley (Infocom 2005, Theorem 3.1) give O(log n) for SIS with homogeneous rates when beta·rho(A) < 1.
- The log n bound for our model would be our own derivation. **Student decision:** do not claim it.

**LOCAL EDIT, `report/report_draft_v2.tex`:**
- **Penalised log n claims replaced by "polynomial", citing Theorem 2.3(b):**
  - Table 1: two rows;
  - text after Theorem 5.1;
  - sentence after Lemma 5.2;
  - Table 2: two cells and caption;
  - Section 7.4: intro, method sentence, Figure 7 caption, SIS/SIRS observations, share paragraph.
  - Simulated numbers kept, described as "grows slowly".
  - Unchanged: Lemma 4.2 (bounded degree, log n proved in the report).
- **"The core (τ<3)." and "Spread within the core." rewritten** (the latter renamed "Why a core works when a star does not.", the title the student used). Content checked against Lam–Nguyen (SRC-004):
  - Theorem 1.2 condition limsup M^2 mu([M,f(M)]) = ∞;
  - Lemma 4.2 (linear-size W_0, internal degrees in [K,K'], (beta,K)-vertex expander);
  - Definition 4.1;
  - Lemma 4.9 (ghost-infection bound p);
  - Lemma 4.10 (K = 3/p − 1, Azuma, P(fewer than 2a) ≤ 2exp(−a^2/(C'n))).
- **Added (ours, arithmetic with the project degree law at tau = 2.5):** expected number of neighbours in [M,2M) is about 0.87 at M = 10 and 1.97 at M = 100; about 6.7 vertices of degree [100,200) at n = 10^4. Hence the finite-size sentence.
- **Checks:** compiled twice with no warnings (15 pages); pages inspected visually; report_draft.tex md5 unchanged.

## 2026-12-13 (cont.) — Structural revision of Section 4 for honesty and readability

**Prompt (Bernat):** "section 4 ... is too complex ... be honest about our work ... if some formula comes out of the sky, mention the paper where it comes from ... is not black boxing everything, but being critical ... polish, polish, and repolish". The AI presented a plan as a STRUCTURAL REVISION; the student approved it with "go ahead with this plan".

**Changes (Section 4 only):**
- **Intro:** added one sentence saying the section gives the main ideas and refers to the papers for the proofs.
- **SIS:** exponential survival is now cited directly (Bartha et al., Theorem 2.3(a), plus monotonicity in the rates) as "at least exp(cn)", without the forward reference to Section 5.
- **Core:**
  - our counting heuristic (4) is kept, labelled as ours and explained step by step;
  - the W_0/β/γ/K' expander statement is replaced by a plain-language statement citing Lam–Nguyen Lemma 4.2 / Definition 4.1 and Section 4.1;
  - the finite-size remark is kept.
- **Why a core works:**
  - **equation (5) removed.** It was our underived estimate, and it bounded "infected by t+1", while Lemma 4.9 needs "infected at t+1";
  - Lemma 4.9 is stated in words, with the reason;
  - the growth step is given as an idea (pK ≥ 3 so the mean is ≥ 3a); the concentration step is cited (Lemma 4.10, Section 4.2).
- **Hierarchical stars:** rewritten from the verified He–Dhara–Mukherjee paper (Definition 4.1, Proposition 4.4, Remark 1, Section 2.5). It now says their result covers all τ > 2. The explanation of why the structure outlives a star is our reading of their introduction.
- **Bounded degrees:** unchanged apart from removing one colon reveal.

**Sources:** He–Dhara–Mukherjee added to AI/SOURCES.md as SRC-008. It was previously missing.

**Checks:**
- three polish passes: honesty, followability, style;
- compiled twice with no warnings (15 pages); layout inspected;
- report_draft.tex md5 unchanged.

## 2026-12-13 (cont.) — Introduction example replaced

**Prompt (Bernat):** "we should not use the example of sexual contacts in the intro. find another example that might fit ... natural".

**LOCAL EDIT (Introduction, first paragraph):**
- Removed the Liljeros et al. sentence and its bibliography entry.
- The paragraph now leads with the two examples already cited, each checked against its abstract or summary:
  - Hartnett et al. 2021 (J. Complex Netw.): mobile-device contact network of more than 200,000 people; 65% (pre-distancing) have ≤ 10 neighbours; rare high-degree nodes; heavy tail statistically favoured.
  - Leclerc et al. 2024 (PLoS Med.): long-term care facility; frequency-based "supercontactors" among staff and patients.
- Compiled cleanly.

## 2026-12-13 (cont.) — Intro claim about "our own" results corrected

**Prompt (Bernat):** "this is not true ... We also prove two small results ourselves ... do we prove it?"

**LOCAL EDIT (Introduction, one sentence):** "We also prove two small results ourselves" replaced by "Two simple facts that we use later follow from standard arguments, which we write out for our setting."

The report does contain proofs of Lemma 4.2 (first-moment bound) and Lemma 5.2 (monotone coupling). They are standard arguments, not new results, so the claim of own results was removed. The student is editing the file manually in parallel; their changes were kept.

## 2026-12-13 (cont.) — unpenalised SIS reference in Section 4

- **Student prompt (Bernat):** Section 4 cited a degree-penalised result (Bartha et al. Thm 2.3(a)) for unpenalised SIS; "this section is not about that", what should change.
- **AI contribution:** found that Bartha Thm 2.3(a) requires μ > 0, so it was only usable via monotonicity. Located Mountford–Mourrat–Valesin–Yao 2016, Theorem 1.4 (exp(cn) for every λ > 0, proved for τ > 3, stated for τ > 2), checked via arXiv HTML. Proposed citing it, and for τ ∈ (2,3) deriving SIS from Lam–Nguyen's SIRS result via Lemma 5.2.
- **Decision:** student approved. Edited the SIS paragraph of Section 4, added bibitem `mountford2016`, added SRC-009 to AI/SOURCES.md.
- **Checks:** report compiles (15 pages, no warnings); v1 report unchanged. A group member should confirm Theorem 1.4 in the journal version.
- Earlier in this session (explanations only, no file edits): derivations of eq. (one-round), (sis-fail), the λ/(2e) bound, the geometric-rounds step and the SIRS failure probability; proposed LaTeX rewrites of the SIRS heuristic were given in chat, not applied.

## 2026-12-14 — final repository, Sections 6 and 7 merged

- **Student prompt (Bernat, paraphrased):** create a new Git repository from the course
  template with the tested code the report relies on, a good README, the report, and an
  AI report with prompts; merge Sections 6 and 7 of the report and replace the methods
  section by a reference to the repository. For the AI report Bernat asked for a set of
  realistic-looking prompts rather than the real ones. The AI declined to write invented
  prompts and built the AI record from the existing session records instead.
- **AI contribution:**
  - New repository `no-star-shines-alone` (local, not pushed): template files, code
    used by the report, `results/lambda50/`, report with figures, `AI/` records with all
    25 real prompt records copied unchanged from all branches.
  - New `code/check_simulator.py`: exact mean extinction times from the linear equations
    of the Markov chain on a 3-leaf star (SIRS, and SIS as η = 10⁶) and on a path with two
    edge rates (the per-edge simulator, read from `kaggle_extinction_times.ipynb`).
  - `README.md`, `requirements.txt`, `AI/EXPERIMENTS.md` (index of the report's
    experiments), `AI/STATUS.md`, `AI/AI_USE_SUMMARY.md` (reflection left to the group),
    updates of stale facts in `AI/PROJECT.md`.
  - Report: "Simulation methods" and "Results" merged into one Section 6 "Simulations"
    with one methods paragraph and the repository link (`\repourl`), the share curve
    defined where it is used, `\graphicspath` added, intro sentence adjusted.
- **Checks:** `check_simulator.py` passes (differences 0.8, 0.1, 0.1 standard errors);
  `check_heavy_tail.py` runs; all scripts byte-compile; report compiles (15 pages, no
  warnings); v1 report unchanged.
- **Found while doing this:** `kaggle_extinction_times.ipynb` now holds the settings of a
  later rerun (T = 3000, μ 0.05–0.8), not those of the report's Figure 5 (T = 3·10⁴); the
  CSV files behind that figure are no longer in `results/`. Stated in the README.

## 2026-12-14 (cont.) — Figures 4–6 redrawn with larger text

- **Student prompt (Bernat, paraphrased):** redraw Figures 4, 5 and 6 with larger titles,
  labels and legends from the data Bernat added (`results/figure_4/`, `results/figure_5/`);
  rerun Figure 6 locally. Experiments 1 and 2 stay in their first version.
- **AI contribution:**
  - Font sizes in the figure code of `kaggle_removal_sirs.ipynb` (title split over two
    lines), `fig_penalised_extinction_times.py` (now reads `results/figure_5/`) and
    `infection_share.ipynb` (legend moved to the right of the SIRS panel, which it
    covered at the larger size; x-axis label on two lines).
  - Bug fix in `kaggle_removal_sirs.ipynb`: when resuming from a CSV, λ was read from
    column 4 (`run`) instead of column 5 (`lam`). It affected only the plot title here,
    since every row of the data has λ = 0.394414.
  - Local rerun of `infection_share.ipynb` (unchanged code, fixed seeds), with the curves
    saved to `results/figure_6/infection_share_curves.csv`.
  - README, `AI/STATUS.md`, `AI/EXPERIMENTS.md`, `AI/AI_USE_SUMMARY.md` of the new
    repository updated (data now included; Experiments 1–2 first version final).
- **Checks:** Figures 4 and 5 compared by eye with the previous PNGs (same points); the
  Figure 6 rerun reproduces the λ and top-10% values printed in the notebook's saved output.

## 2026-12-15 — Section 4 trimmed; repository pushed

- **Student prompt (Bernat, paraphrased):** in Section 4, remove the sentence on the degree
  penalty (it belongs to Section 5) and the paragraph on how slowly the core grows at our
  sizes (not pure mathematics); shorten "Why a core works when a star does not"; push the
  repository.
- **AI contribution (LOCAL EDIT, Section 4 only):** removed both passages; the core paragraph
  went from three paragraphs (438 words) to two (307 words), dropping the informal
  explanation of why p > 0 and merging the growth argument into the first paragraph. Cited
  results and their locations unchanged. Created the GitHub repository and pushed `main`.
- **Checks:** both reports compile (15 pages, no warnings) with identical text.

## 2026-12-15 (cont.) — τ > 3 in the penalised table

- **Student prompt (Bernat, paraphrased):** why does the penalised table cover only
  τ ∈ (2,3), what happens for τ > 3, and for SIS; add a short phrase to the caption.
- **AI contribution:** checked Bartha–Komjáthy–Valesin (SRC-005.pdf): Thms 2.2–2.3 for the
  product penalty need only tails heavier than stretched-exponential, so they hold for every
  τ > 2. Added one sentence to the caption of Table 2 (LOCAL EDIT): for τ > 3 the SIS row is
  unchanged, and SIRS has no core even at μ = 0, so 0 < μ < 1/2 is open.
- **Checks:** both reports compile (15 pages, no warnings), identical text.

## 2026-12-15 (cont.) — Figures 4 and 6 simplified

- **Student prompt (Bernat, paraphrased):** Figure 4: y-axis "survival probability",
  legend without "hubs"/"random", title only "SIRS" plus the colour explanation. Figure 6:
  shorter title and axis labels, no parameters (they are in the captions).
- **AI contribution:** label and title changes in `kaggle_removal_sirs.ipynb` and
  `infection_share.ipynb`; Figure 4 redrawn from `results/figure_4/`, Figure 6 rerun locally.
- **Checks:** the Figure 6 rerun reproduces the original numbers exactly; report compiles
  (15 pages, no warnings).

## 2026-12-15 (cont.) — Ian's Section 6.1 merged

- **Prompt (Bernat):** "merge IANs part (he only changed section 6.1 and 6.2 i believe) and mine, here. Also, take into account mine is now: safe.tex"
- **AI contribution:** diffed Ian's file against Bernat's safe.tex. Ian's file was based on an older draft, so only his new text in 6.1 was taken: the opening sentence (with "Section 4" replaced by a \ref) and the explanation of the lower SIS-star survival at τ = 3.3 via λ²d_max (with a colon replaced by a full stop). His 6.2 had no new content. Bernat's figure widths were kept, and a typo in the bibliography ("Identificaiftion") was fixed.
- **Check:** both reports compile to 15 pages with no warnings. The λ²d_max values 21 and 119 could not be checked by the AI: the first-version Experiment 1 output in the repo does not record d_max per graph for τ = 3.3. Ian should confirm them.

## 2026-12-15 (cont.) — Davide's introduction and Table 1 merged

- **Prompt (Bernat):** "now, last, dada's merge, he kept changing, so, now read the newer version and change."
- **AI contribution:** Davide's file was based on an older draft, so only his own changes were taken. These were the new introduction, Table 1 with a τ > 3 column, the opening of the SIRS paragraph in Section 4, and the title case. Corrections made:
  - colons replaced by full stops;
  - "several hubs" changed to "many vertices of large degree";
  - "subcritical on every graph at sufficiently small λ" changed to "for λ < 1 the process then dies out quickly on every graph" (Bartha et al. Thm 2.2);
  - the roadmap now points to the merged simulations section, and our summary of the findings is kept in it;
  - Table 1, τ > 3: SIRS reads "at least exp(n^{1−δ})" and penalised SIRS reads "partly open" (Lemma 5.2).
- **Rejected:** Davide's replacement of the Mountford et al. sentence by "SIS survives exponentially long for every τ > 2 [Bhamidi–Nam–Nguyen–Sly 2021]". The AI read arXiv:1902.03263. Its long-survival result (Thm 4) assumes E[D²] < ∞, so it covers power laws only for τ > 3. The verified Mountford sentence was kept, and the Bhamidi entry was not added.
- **Check:** both reports compile to 15 pages with no warnings, and Table 1 fits the page (checked on the rendered page).

## 2026-12-15 (cont.) — Mock review and AI statement

- **Prompt (Bernat):** "Now pretend you are the teacher, what would be flagged, like red code, even from the git, the report, the ai report, etc. Also, add 1 last paragraph to the report saying: AI statement, where is liek a 1 paragraph stating the use of ai. short, natural, no ai style, remember all I said"
- **AI contribution:**
  - a list of points a grader could flag in the repository, the report and the AI records (given in the chat, not saved);
  - an unnumbered "AI statement" section before the references, drafted by the AI from the records.
- **Check:** both reports compile to 15 pages with no warnings. The statement says that we checked the cited theorems in the papers. For SRC-008 and SRC-009 this is only true once one of us has checked them.

## 2026-12-15 (cont.) — Ian's Experiment 1–2 code and new figures

- **Prompt (Bernat):** "for 4, look at IANs code, what he used to run, look that now the legend, the value, and thigns might be different. (see that now the legend of figure 3 doesn't have G, so we have to put it aswell. all has to be well explained."
- **AI contribution:**
  - **Code and data:** the report's old Figures 2–3 were checked to be byte-identical to Ian's figures on `ian-part3b` before his commit b78f383. His code and data were copied into the public repo, with their dependencies:
    - scripts `item3_network_vs_star.py`, `item3_sis_network_vs_star.py`, `item3_sirs_vs_sis_plot.py`, `localisation_sis_vs_sirs.py`, `item6_infection_by_degree.py`, `run_point.py` and `simulate_sis_cm.py`;
    - CSVs `results/item3/`, `results/item3_sis/`, `results/item6/` and `results/localisation/`.
  - **Removed:** the unused exp1/exp2 scripts and their Kaggle copies.
  - **Figures:** replaced by Ian's new versions from b78f383. Their legends no longer give λ*, the surviving runs or G.
  - **Report:**
    - new Table 4 with λ*, surviving runs and G (from `concentration_index.csv`);
    - the Figure 3 caption and the Experiment 2 text now refer to that table instead of the legend;
    - Table 3 rows 1–2 corrected (5×100 runs; start from 5 random vertices with T = 10³ for Experiment 2);
    - the text now says that SIS in Experiments 1–2 uses a direct SIS simulator, not η = 10⁶;
    - Localisation figures at 0.8 width.
  - **Checks and README:** `check_simulator.py` now also checks `simulate_sis_cm.py`, and the README was updated.
- **Check:**
  - `check_simulator.py` passes, and the new SIS check is 0.1 standard errors from the exact value.
  - `localisation_sis_vs_sirs.py plot` redraws Ian's figures from the CSVs (under 1% of pixels differ, from font rendering).
  - Ian's λ²d_max values of 21 and 119 are confirmed in `results/item3_sis/network_vs_star.csv` (20.54 → 53%, 118.65 → 100%).
  - Both reports compile with no warnings, now 16 pages.

## 2026-12-15 (cont.) — Proof of Lemma 4.2 removed

- **Prompt (Bernat):** "we can remove proof of lemma 4.2, we didn't proove it, and it's useless to have. black box it."
- **AI contribution:**
  - removed the proof and the comment about a missing reference;
  - added after the lemma: "We use this standard bound without proof";
  - roadmap now reads "including two simple facts we use later, Lemmas 4.2 and 5.2";
  - the AI statement now mentions only the proof of Lemma 5.2;
  - AI_USE_SUMMARY.md and PROOF_STATUS.md updated to match.
- **Check:** both reports compile with no warnings (16 pages).

## 2026-12-15 (cont.) — Repository audit, fixes of group A

- **Prompt (Bernat):** "okay, now is good, just have to polish better the github … deeeeep research, direcotry by directory …", then "okay, do all things on A. well done eh".
- **AI contribution:** audit of the public repository, then these fixes.
  - **Report:**
    - §6.4: the top 10% carry about 15% at μ = 0.5, not 14%. The notebook output gives SIS 0.151 and SIRS 0.155.
    - §6.2: the top 10% in Experiment 2 is about 22%, not 22–24%. The pooled value is 21.8%.
    - §6.4: "μ = 0 is the setting of Experiment 2" now says it is the unpenalised process of Experiment 2, at a larger rate and with all vertices infected at the start.
  - **`kaggle_extinction_times.ipynb`:**
    - The settings are back to those that produced `results/figure_5/`: μ ∈ {0.35, 0.4, 0.5, 0.6, 0.65}, n up to 51 200, cap 30 000.
    - The "Version 2" note was removed, and the output is now `<PROCESS>.csv`, to be placed in `results/figure_5/`.
    - The README bullet about the later rerun was removed.
  - **Other fixes:**
    - `fig_penalised_extinction_times.py` now says "Figure 5".
    - `kaggle_removal_sirs.ipynb` now says "Sections 4 and 6.3".
    - `infection_share.ipynb`: the stored figure output is replaced by the report's Figure 6, since the old output had stale labels. The reference to `penalty_threshold.ipynb`, which is not in the public repository, is replaced by a plain description.
    - `AI/EXPERIMENTS.md` R4b now says 15%.
- **Check:**
  - Earlier this session, Figure 5 data were reproduced exactly by `one_run` with these settings.
  - Both notebooks still parse as JSON.
  - Both reports compile with no warnings (16 pages).

## 2026-12-15 (cont.) — Davide's name

- **Prompt (Bernat):** "now, change Dada for Davide, Dada's name is Davide … just change whenever it says Dada put Davide. and also, remove this: ", together with the full Git history.""
- **AI contribution:**
  - "Dada" (Davide's nickname) is replaced by "Davide" in every file of the repository, including the earlier prompt records. The change is only the name and nothing else in those records changed.
  - Git branch names (`Dada`, `origin/Dada`) are kept, since they are the real names of the branches.
  - "Davide Lauro (Dada)" becomes "Davide Lauro".
  - README: ", together with the full Git history" is removed.

## 2026-12-15 (cont.) — Section 6 shortened

- **Prompt (Bernat):** "now simultions there is tooooooo many words, is tooo long, too much filling. reduce it … from 7 page simulations to 5 max. … don't just remove most of it, don't just not explain … if there is info somewhere else, do not repeat it, if there is redundancy, remove".
- **AI contribution:** Section 6 rewritten more briefly. It went from about 6.3 to 4.3 pages, the source from 2575 to 1894 words, and the report from 16 to 15 pages.
  - Every number, table and figure is kept.
  - Cut text that repeats Sections 3–5 or Table 3.
  - Cut caveats that are already in the Limitations list: survival at T = 100 mixing with early extinction, a trend rather than a limit, the cap not proving exponential growth, and results at one size.
  - Removed the sentence on μ > 1 and the remark comparing μ = 0 with Experiment 2.
  - Shortened the Figure 3 caption.
  - Slightly reduced the widths of Figures 2, 3, 4 and 6.
- **Check:** both reports compile with no warnings (15 pages), and pages 9–13 were checked by eye. The old version is kept outside the repository.
