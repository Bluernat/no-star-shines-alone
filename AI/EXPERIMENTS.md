# Experiments

The experiments of Section 6 of the report. Earlier exploratory runs (EXP-001 to EXP-011 on
stars, EXP-I01 to EXP-I12 on the configuration model) are on the branches of the original
repository, github.com/davidelauro/SIRS-on-STARS.

**Shared:** erased configuration model (`code/generate_cm.py`), simulator
`code/simulate_sirs_cm.py` or its per-edge-rate copy in the notebooks, both checked by
`code/check_simulator.py` (all three exact checks within 1 SE, 20 000 runs each).
Python 3.12, numpy 2.3.5, numba 0.62.1, matplotlib 3.11.2; long runs on Kaggle CPU.
Seeds are fixed in every script.

| ID | Question | Settings | Result | Code → output |
|---|---|---|---|---|
| R0 | λ₅₀ of each process | τ ∈ {2.5, 3.3}, SIS, SIRS η = 1 and 0.2; n = 10⁴, 5 graphs × 40 runs, T = 1000, logistic fit, bootstrap 90% interval | τ = 2.5: 0.171 / 0.181 / 0.243; τ = 3.3: 0.406 / 0.491 / 0.611 (SIS / η = 1 / η = 0.2) | `lambda50_calibration.py` → `results/lambda50/` |
| R1 (Fig. 2) | Does the largest hub explain survival? | network started at its largest hub vs isolated star with K = d_max; first version, one λ per τ (0.271, 0.647) | SIRS: the network survives much longer than the star; SIS: the star survives about as long as the network | `item3_network_vs_star.py`, `item3_sis_network_vs_star.py`, `item3_sirs_vs_sis_plot.py` → `network_vs_star.png` (Ian) |
| R2 (Fig. 3) | Where does the infection sit? | first version, λ near each threshold, 20 runs per graph | hubs infected most of the time, but most infected time lies elsewhere | `localisation_sis_vs_sirs.py` → `Localisation1/2.png`, Table 4 (Ian) |
| R3 (Fig. 4) | Remove hubs or random vertices? | SIRS η = 1, τ = 2.5, λ = 0.394 (intact survival ≈ 0.9 at n = 10⁴), n ∈ {2500, 10⁴, 4·10⁴}, q from 0.04% to 10%, 20 graphs × 25 runs, T = 100 | hubs: 0.43–0.49 at q = 1%, 0.02–0.03 at 2%, 0 from 4%; random: above 0.8 at 10%; sizes agree | `kaggle_removal_sirs.ipynb` → `results/figure_4/` |
| R4a (Fig. 5) | Extinction time against n with penalty | SIS and SIRS, μ ∈ {0.35, …, 0.65}, λ = 0.9 (also 0.3–4), n 100–51 200, all infected, 200 runs, cap 3·10⁴ | SIS changes between μ = 0.4 and 0.5, as Thm 5.1 predicts; SIRS similar but needs larger n | `kaggle_extinction_times.ipynb`, `fig_penalised_extinction_times.py` → `results/figure_5/` |
| R4b (Fig. 6) | Share of infected time with penalty | μ from 0 to 2, λ = 1.5 λ₅₀(μ), n = 10⁴, 4 graphs × 10 runs, time counted on [20, 100] | curves reach the diagonal near μ = 1; at μ = 0.5 the top 10% still hold about 14% | `infection_share.ipynb` → `results/figure_6/` |

**Not supported by these data:** exponential vs fast polynomial growth in R4a (sizes too
small); which removed edges matter in R3 (no edge-matched control). λ₅₀ is an effective
threshold at n = 10⁴ and T = 1000, not a critical value.
