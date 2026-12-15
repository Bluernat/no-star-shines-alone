"""
Item 3, SIRS (eta = 1) next to SIS: network started at its largest hub vs. isolated star
with K = d_max. 2x2 figure, rows tau = 2.5, 3.3; columns SIRS eta = 1, SIS.

Re-runs the runs of item3_network_vs_star.py (eta = 1 only) and
item3_sis_network_vs_star.py (item 3 lambdas) with their own seeds, so the curves are
exactly those behind results/item3/network_vs_star.csv and results/item3_sis/network_vs_star.csv;
the script checks this against the CSVs.

Usage: python item3_sirs_vs_sis_plot.py  -> results/item3_sis/sirs_eta1_vs_sis.png
"""

import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

import item3_network_vs_star as sirs
import item3_sis_network_vs_star as sis
from run_point import make_graphs

eta = 1.0
root = Path(__file__).resolve().parent.parent
out = root / "results" / "item3_sis"


def stored_survival(path, model_tau, lam, g, arm, eta=None):
    """surv_t1000 for one row of an item 3 CSV."""
    with open(path) as f:
        for row in csv.DictReader(f):
            if (row["arm"] == arm and float(row["tau"]) == model_tau and int(row["graph"]) == g
                    and abs(float(row["lambda"]) - lam) < 1e-4
                    and (eta is None or float(row["eta"]) == eta)):
                return float(row["surv_t1000"])
    raise KeyError((model_tau, lam, g, arm))


curves = {}
for tau in sis.taus:
    lam = sirs.LAMBDAS[tau]
    assert lam == sis.LAMBDAS[tau]
    for g, G in enumerate(make_graphs(sis.n, tau)):
        K = int(G.degrees().max())
        hub = int(np.argmax(G.degrees()))
        for arm, graph, start in [("network", G, hub), ("star", sirs.star(K), 0)]:
            a = 0 if arm == "network" else 1
            t_sirs = sirs.extinction_times(graph, start, lam, eta, sirs.seed_prefix(a, tau, eta, lam, g))
            t_sis = sis.extinction_times(graph, start, lam, sis.seed_prefix(a, tau, lam, g))
            # same runs as the stored item 3 results
            assert f"{np.mean(t_sirs >= sirs.t_max):.2f}" == f"{stored_survival(root / 'results/item3/network_vs_star.csv', tau, lam, g, arm, eta):.2f}"
            assert f"{np.mean(t_sis >= sis.t_max):.2f}" == f"{stored_survival(out / 'network_vs_star.csv', tau, lam, g, arm):.2f}"
            curves[("SIRS", tau, g, arm)] = t_sirs
            curves[("SIS", tau, g, arm)] = t_sis
            print(f"tau={tau} graph {g} (K={K}) {arm}: alive at t_max SIRS {np.mean(t_sirs >= sirs.t_max):.2f}, "
                  f"SIS {np.mean(t_sis >= sis.t_max):.2f}", flush=True)

colors = {"network": "#2a78d6", "star": "#eb6834"}
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e5e5e5", "font.size": 14})
fig, axes = plt.subplots(2, 2, figsize=(11.6, 9), sharex=True, sharey=True)
t = np.logspace(-1, 3, 400)
for row, tau in enumerate(sis.taus):
    for col, model in enumerate(["SIRS", "SIS"]):
        ax = axes[row, col]
        for arm, style in [("network", "-"), ("star", "--")]:
            for g in range(5):
                t_end = curves[(model, tau, g, arm)]
                ax.plot(t, [(t_end >= s).mean() for s in t], style, color=colors[arm],
                        lw=1.5, alpha=0.85,
                        label=("network started at its largest hub" if arm == "network"
                               else "isolated star, K = d_max") if g == 0 else None)
        ax.set_xscale("log")
        ax.set_ylim(-0.03, 1.05)
        ax.set_title(f"{'SIRS, η = 1' if model == 'SIRS' else 'SIS'}, τ = {tau}, λ = {sis.LAMBDAS[tau]:.3f}")
        if col == 0:
            ax.set_ylabel("fraction of runs alive")
        if row == 1:
            ax.set_xlabel("time t")
fig.suptitle("Network started at its largest hub vs. isolated star with K = d_max\n"
             "SIRS (η = 1) and SIS, n = 10⁴, one line per graph, 5 graphs")
handles, labels = axes[0, 0].get_legend_handles_labels()
fig.legend(handles, labels, loc="lower center", ncol=2, frameon=False, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(out / "sirs_eta1_vs_sis.png", dpi=200)
