"""
EXP-I05-CM (item 3 of the Part 3(b) plan): does one hub explain the survival?

Network started at its largest hub (only that vertex infected) against an
isolated star with K = d_max leaves (only the centre infected), same lambda and
eta, on the 5 standard graphs of make_graphs(10^4, tau).

Usage:
    python item3_network_vs_star.py pilot    star only, candidate lambdas -> results/item3/star_pilot.csv
    python item3_network_vs_star.py main     network and star at LAMBDAS -> results/item3/network_vs_star.csv
                                                                           and network_vs_star.png

Seeds: run r of arm a (0 = network, 1 = star) on graph g uses seed
[a, round(100 tau), round(10 eta), round(1000 lambda), g, r].
"""

import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from numba import njit

from graph_format import Graph
from run_point import make_graphs
from simulate_sirs_cm import _simulate

n, t_max, runs = 10_000, 1000.0, 100
taus = [2.5, 3.3]
etas = [0.2, 1.0, 5.0]
CANDIDATES = {2.5: [0.1758, 0.2714], 3.3: [0.4192, 0.6475]}   # for the pilot
LAMBDAS = {2.5: 0.2714, 3.3: 0.6475}                          # for main, fixed after the pilot
check_times = [10, 30, 100, 300, 1000]

simulate_nogil = njit(nogil=True)(_simulate.py_func)          # group's simulator, run in threads
out = Path(__file__).resolve().parent.parent / "results" / "item3"


def star(K):
    """Star with centre 0 and leaves 1, ..., K."""
    return Graph(K + 1, [(0, i) for i in range(1, K + 1)])


def extinction_times(G, start, lam, eta, seed_prefix):
    """Extinction times of `runs` runs started with only vertex `start` infected (t_max if alive)."""
    def one_run(r):
        sim_seed = int(np.random.default_rng(seed_prefix + [r]).integers(2**31))
        t, died, _, _ = simulate_nogil(G.start, G.neighbors_flat, lam, eta,
                                       np.array([start], dtype=np.int64), t_max, 1.0, sim_seed)
        return t
    with ThreadPoolExecutor(6) as pool:
        return np.array(list(pool.map(one_run, range(runs))))


def summary(t_end):
    """Survival at the check times, its standard error at t_max, and the median extinction time."""
    surv = [np.mean(t_end >= t) if t == t_max else np.mean(t_end > t) for t in check_times]
    p = surv[-1]
    median = np.median(t_end) if p < 0.5 else np.inf          # inf = more than half alive at t_max
    return surv, np.sqrt(p * (1 - p) / len(t_end)), median


def seed_prefix(arm, tau, eta, lam, g):
    return [arm, round(100 * tau), round(10 * eta), round(1000 * lam), g]


def write_csv(path, rows):
    header = ("arm,tau,eta,lambda,graph,d_max,"
              + ",".join(f"surv_t{t}" for t in check_times) + ",survival_se,median_T\n")
    with open(path, "w") as f:
        f.write(header)
        for arm, tau, eta, lam, g, K, surv, se, med in rows:
            f.write(f"{arm},{tau},{eta},{lam:.4f},{g},{K},"
                    + ",".join(f"{s:.2f}" for s in surv)
                    + f",{se:.3f},{'>' + str(int(t_max)) if np.isinf(med) else f'{med:.1f}'}\n")


def pilot():
    rows = []
    for tau in taus:
        Ks = [int(G.degrees().max()) for G in make_graphs(n, tau)]
        for eta in etas:
            for lam in CANDIDATES[tau]:
                for g, K in enumerate(Ks):
                    t_end = extinction_times(star(K), 0, lam, eta, seed_prefix(1, tau, eta, lam, g))
                    surv, se, med = summary(t_end)
                    rows.append(("star", tau, eta, lam, g, K, surv, se, med))
                    print(f"tau={tau} eta={eta} lam={lam:.3f} K={K}: star median T = {med:.1f}, "
                          f"alive at t_max = {surv[-1]:.2f}", flush=True)
                write_csv(out / "star_pilot.csv", rows)


def main():
    import matplotlib.pyplot as plt
    rows, curves = [], {}
    for tau in taus:
        graphs = make_graphs(n, tau)
        lam = LAMBDAS[tau]
        for eta in etas:
            for g, G in enumerate(graphs):
                K = int(G.degrees().max())
                hub = int(np.argmax(G.degrees()))
                for arm, graph, start in [("network", G, hub), ("star", star(K), 0)]:
                    a = 0 if arm == "network" else 1
                    t_end = extinction_times(graph, start, lam, eta, seed_prefix(a, tau, eta, lam, g))
                    surv, se, med = summary(t_end)
                    rows.append((arm, tau, eta, lam, g, K, surv, se, med))
                    curves[(tau, eta, g, arm)] = (K, t_end)
                    print(f"tau={tau} eta={eta} lam={lam:.3f} graph {g} (K={K}) {arm}: "
                          f"alive at t_max = {surv[-1]:.2f}, median T = {med:.1f}", flush=True)
                write_csv(out / "network_vs_star.csv", rows)

    # Figure: one panel per (tau, eta); blue solid = network, orange dashed = star,
    # one thin line per graph (the d_max of each graph is in the CSV).
    colors = {"network": "#2a78d6", "star": "#eb6834"}
    plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                         "axes.grid": True, "grid.color": "#e5e5e5", "font.size": 10})
    fig, axes = plt.subplots(len(taus), len(etas), figsize=(12, 7.5), sharex=True, sharey=True)
    t = np.logspace(-1, 3, 400)
    for row, tau in enumerate(taus):
        for col, eta in enumerate(etas):
            ax = axes[row, col]
            for arm, style in [("network", "-"), ("star", "--")]:
                for g in range(5):
                    K, t_end = curves[(tau, eta, g, arm)]
                    # >= so that runs alive at t_max (t_end = t_max) count as alive at t_max
                    ax.plot(t, [(t_end >= s).mean() for s in t], style, color=colors[arm],
                            lw=1.5, alpha=0.85,
                            label=(f"network started at its largest hub" if arm == "network"
                                   else "isolated star, K = d_max") if g == 0 else None)
            ax.set_xscale("log")
            ax.set_ylim(-0.03, 1.05)
            ax.set_title(f"τ = {tau}, λ = {LAMBDAS[tau]:.3f}, η = {eta}")
            if col == 0:
                ax.set_ylabel("fraction of runs alive, P(T > t)")
            if row == len(taus) - 1:
                ax.set_xlabel("time t")
    fig.suptitle("Network started at its largest hub vs. isolated star with K = d_max "
                 "(n = 10⁴, one line per graph, 5 graphs)")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=2, frameon=False,
               bbox_to_anchor=(0.5, -0.01))
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(out / "network_vs_star.png", dpi=200)


if __name__ == "__main__":
    out.mkdir(parents=True, exist_ok=True)
    {"pilot": pilot, "main": main}[sys.argv[1]]()
