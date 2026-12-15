"""
Figure 5 of the report: median extinction time against n, degree-penalised SIS and SIRS (product penalty).

Data: results/figure_5/SIS.csv and results/figure_5/SIRS.csv (Kaggle, code/kaggle_extinction_times.ipynb),
columns mu, lam, n, run, t_end, died. All vertices infected at time 0, a fresh graph per run, runs alive at
T_CAP are censored (t_end = T_CAP). Shaded band: quartiles. Medians at the cap are drawn as open markers.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

LAMBDA = 0.9
T_CAP = 30_000
COLORS = {0.35: "#b2182b", 0.4: "#ef8a62", 0.5: "#707070", 0.6: "#67a9cf", 0.65: "#2166ac"}
results = Path(__file__).parent.parent / "results"
plt.rcParams.update({"font.size": 15})

for process, file in [("SIS", "figure_5/SIS.csv"), ("SIRS", "figure_5/SIRS.csv")]:
    data = np.genfromtxt(results / file, delimiter=",", names=True)
    data = data[data["lam"] == LAMBDA]

    fig, ax = plt.subplots(figsize=(7, 5))
    for mu, color in COLORS.items():
        rows = data[data["mu"] == mu]
        ns = np.unique(rows["n"])
        q1, median, q3 = np.array([np.percentile(rows["t_end"][rows["n"] == n], [25, 50, 75]) for n in ns]).T
        ax.fill_between(ns, q1, q3, color=color, alpha=0.15, lw=0)
        ax.plot(ns, median, "o-", color=color, lw=2, ms=6, label=f"μ = {mu}")
        at_cap = median >= T_CAP
        ax.plot(ns[at_cap], median[at_cap], "o", ms=9, mfc="white", mec=color, mew=2)
    ax.axhline(T_CAP, color="gray", ls=":", lw=1.5)
    ax.text(110, T_CAP * 1.15, "cap: still alive", color="gray", fontsize=13)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_ylim(4, T_CAP * 2)
    ax.set_xlabel("number of vertices n")
    ax.set_ylabel("median extinction time")
    ax.set_title(f"Penalised {process}, λ = {LAMBDA}, τ = 2.5")
    ax.grid(alpha=0.3, which="both")
    ax.legend(frameon=False, fontsize=13, loc="upper left", bbox_to_anchor=(0.0, 0.93))
    fig.tight_layout()
    fig.savefig(results / f"fig_penalised_times_{process}.png", dpi=200)
    print("saved", results / f"fig_penalised_times_{process}.png")
