"""
Item 3 for SIS: does one hub explain the survival of SIS?

Same comparison as item3_network_vs_star.py (EXP-I05-CM), with SIS instead of
SIRS: network started at its largest hub (only that vertex infected) against an
isolated star with K = d_max leaves (only the centre infected), same lambda, on
the 5 standard graphs of make_graphs(10^4, tau). n, t_max, runs, check times,
CSV columns and figure layout as in item 3.

Usage:
    python item3_sis_network_vs_star.py pilot
        star only, lambdas in PILOT_LAMBDAS -> results/item3_sis/star_pilot.csv
    python item3_sis_network_vs_star.py main [lam_tau2.5 lam_tau3.3]
        network and star -> results/item3_sis/network_vs_star.csv and .png
        (default: the item 3 lambdas 0.2714 and 0.6475)

Seeds: run r of arm a (0 = network, 1 = star) on graph g uses seed
[a, round(100 tau), 999, round(1000 lambda), g, r]  (999 marks SIS; item 3 used round(10 eta)).
"""

import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from numba import njit

from graph_format import Graph
from run_point import make_graphs
from simulate_sis_cm import _simulate

n, t_max, runs = 10_000, 1000.0, 100
taus = [2.5, 3.3]
PILOT_LAMBDAS = {2.5: [0.025, 0.05, 0.1, 0.1758, 0.2714],
                 3.3: [0.05, 0.1, 0.2, 0.4192, 0.6475]}
LAMBDAS = {2.5: 0.2714, 3.3: 0.6475}                          # item 3 values
check_times = [10, 30, 100, 300, 1000]

simulate_nogil = njit(nogil=True)(_simulate.py_func)
out = Path(__file__).resolve().parent.parent / "results" / "item3_sis"


def star(K):
    """Star with centre 0 and leaves 1, ..., K."""
    return Graph(K + 1, [(0, i) for i in range(1, K + 1)])


def extinction_times(G, start, lam, seed_prefix):
    """Extinction times of `runs` runs started with only vertex `start` infected (t_max if alive)."""
    def one_run(r):
        sim_seed = int(np.random.default_rng(seed_prefix + [r]).integers(2**31))
        t, died, _, _ = simulate_nogil(G.start, G.neighbors_flat, lam,
                                       np.array([start], dtype=np.int64), t_max, t_max, sim_seed)
        return t
    with ThreadPoolExecutor(6) as pool:
        return np.array(list(pool.map(one_run, range(runs))))


def summary(t_end):
    """Survival at the check times, its standard error at t_max, and the median extinction time."""
    surv = [np.mean(t_end >= t) if t == t_max else np.mean(t_end > t) for t in check_times]
    p = surv[-1]
    median = np.median(t_end) if p < 0.5 else np.inf
    return surv, np.sqrt(p * (1 - p) / len(t_end)), median


def seed_prefix(arm, tau, lam, g):
    return [arm, round(100 * tau), 999, round(1000 * lam), g]


def write_csv(path, rows):
    header = ("arm,tau,lambda,lambda2K,graph,d_max,"
              + ",".join(f"surv_t{t}" for t in check_times) + ",survival_se,median_T\n")
    with open(path, "w") as f:
        f.write(header)
        for arm, tau, lam, g, K, surv, se, med in rows:
            f.write(f"{arm},{tau},{lam:.4f},{lam**2 * K:.2f},{g},{K},"
                    + ",".join(f"{s:.2f}" for s in surv)
                    + f",{se:.3f},{'>' + str(int(t_max)) if np.isinf(med) else f'{med:.1f}'}\n")


def pilot():
    rows = []
    for tau in taus:
        Ks = [int(G.degrees().max()) for G in make_graphs(n, tau)]
        for lam in PILOT_LAMBDAS[tau]:
            for g, K in enumerate(Ks):
                t_end = extinction_times(star(K), 0, lam, seed_prefix(1, tau, lam, g))
                surv, se, med = summary(t_end)
                rows.append(("star", tau, lam, g, K, surv, se, med))
                print(f"tau={tau} lam={lam:.3f} K={K} (lam^2K={lam**2 * K:.1f}): "
                      f"star median T = {med:.1f}, alive at t_max = {surv[-1]:.2f}", flush=True)
            write_csv(out / "star_pilot.csv", rows)


def main(lambdas):
    import matplotlib.pyplot as plt
    rows, curves = [], {}
    for tau in taus:
        lam = lambdas[tau]
        for g, G in enumerate(make_graphs(n, tau)):
            K = int(G.degrees().max())
            hub = int(np.argmax(G.degrees()))
            for arm, graph, start in [("network", G, hub), ("star", star(K), 0)]:
                a = 0 if arm == "network" else 1
                t_end = extinction_times(graph, start, lam, seed_prefix(a, tau, lam, g))
                surv, se, med = summary(t_end)
                rows.append((arm, tau, lam, g, K, surv, se, med))
                curves[(tau, g, arm)] = t_end
                print(f"tau={tau} lam={lam:.3f} graph {g} (K={K}) {arm}: "
                      f"alive at t_max = {surv[-1]:.2f}, median T = {med:.1f}", flush=True)
            write_csv(out / "network_vs_star.csv", rows)

    colors = {"network": "#2a78d6", "star": "#eb6834"}
    plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                         "axes.grid": True, "grid.color": "#e5e5e5", "font.size": 10})
    fig, axes = plt.subplots(1, len(taus), figsize=(9, 4.2), sharey=True)
    t = np.logspace(-1, 3, 400)
    for col, tau in enumerate(taus):
        ax = axes[col]
        for arm, style in [("network", "-"), ("star", "--")]:
            for g in range(5):
                t_end = curves[(tau, g, arm)]
                ax.plot(t, [(t_end >= s).mean() for s in t], style, color=colors[arm],
                        lw=1.5, alpha=0.85,
                        label=("network started at its largest hub" if arm == "network"
                               else "isolated star, K = d_max") if g == 0 else None)
        ax.set_xscale("log")
        ax.set_ylim(-0.03, 1.05)
        ax.set_title(f"SIS, τ = {tau}, λ = {lambdas[tau]:.3f}")
        ax.set_xlabel("time t")
        if col == 0:
            ax.set_ylabel("fraction of runs alive, P(T > t)")
    fig.suptitle("SIS: network started at its largest hub vs. isolated star with K = d_max "
                 "(n = 10⁴, one line per graph)")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=2, frameon=False,
               bbox_to_anchor=(0.5, -0.01))
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    name = "network_vs_star" if lambdas == LAMBDAS else \
        f"network_vs_star_lam{lambdas[2.5]:.4f}_{lambdas[3.3]:.4f}"
    fig.savefig(out / f"{name}.png", dpi=200)
    if name != "network_vs_star":
        (out / "network_vs_star.csv").rename(out / f"{name}.csv")


if __name__ == "__main__":
    out.mkdir(parents=True, exist_ok=True)
    if sys.argv[1] == "pilot":
        pilot()
    else:
        lams = LAMBDAS if len(sys.argv) == 2 else {2.5: float(sys.argv[2]), 3.3: float(sys.argv[3])}
        main(lams)
