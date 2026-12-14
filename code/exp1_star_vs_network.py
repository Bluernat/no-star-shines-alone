"""
Experiment 1: does the largest hub explain survival? Network started at its largest hub against the
isolated star formed by that hub (K = d_max leaves), for SIRS (eta = 1) and SIS, tau = 2.5 and 3.3.

Same design as Ian's item 3 (EXP-I05-CM), with one rule for lambda: each process runs at
lambda = 1.5 * lambda_50 of that process and tau (results/lambda50/lambda50.csv).
n = 10^4, the 5 standard graphs, 100 runs per graph for the network and for the star, T = 1000.
Network: only the largest hub infected at time 0. Star: only the centre infected.
SIS is simulated as SIRS with eta = 10^6.

Usage: python exp1_star_vs_network.py -> results/exp1/star_vs_network.csv, results/network_vs_star.png
Seeds: run r of arm a (0 network, 1 star) on graph g uses default_rng([1, a, round(100 tau), round(10 eta), g, r]).
"""

import csv
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from numba import njit

from generate_cm import configuration_model
from graph_format import Graph
from simulate_sirs_cm import _simulate

n, t_max, n_graphs, runs = 10_000, 1000.0, 5, 100
TAUS = [2.5, 3.3]
PROCESSES = {"SIRS eta=1": 1.0, "SIS": 1e6}
FACTOR = 1.5

simulate = njit(nogil=True)(_simulate.py_func)
root = Path(__file__).resolve().parent.parent
out = root / "results" / "exp1"


def lambda50(name, tau):
    with open(root / "results" / "lambda50" / "lambda50.csv") as f:
        for row in csv.DictReader(f):
            if row["process"] == name and float(row["tau"]) == tau:
                return float(row["lambda50"])
    raise KeyError((name, tau))


def star(K):
    return Graph(K + 1, [(0, i) for i in range(1, K + 1)])


def extinction_times(G, start, lam, eta, prefix):
    """Extinction time of each run started with only vertex `start` infected (t_max if alive)."""
    def one_run(r):
        seed = int(np.random.default_rng(prefix + [r]).integers(2**31))
        t_end, _, _, _ = simulate(G.start, G.neighbors_flat, lam, eta,
                                  np.array([start], dtype=np.int64), t_max, t_max, seed)
        return t_end
    with ThreadPoolExecutor(4) as pool:
        return np.array(list(pool.map(one_run, range(runs))))


def main():
    out.mkdir(parents=True, exist_ok=True)
    curves, rows = {}, []
    for tau in TAUS:
        graphs = [configuration_model(n, tau, seed=[n, round(100 * tau), g]) for g in range(n_graphs)]
        for name, eta in PROCESSES.items():
            lam = FACTOR * lambda50(name, tau)
            for g, G in enumerate(graphs):
                K = int(G.degrees().max())
                hub = int(np.argmax(G.degrees()))
                for a, (arm, graph, start) in enumerate([("network", G, hub), ("star", star(K), 0)]):
                    t_end = extinction_times(graph, start, lam, eta, [1, a, round(100 * tau), round(10 * eta), g])
                    curves[(name, tau, g, arm)] = t_end
                    alive = np.mean(t_end >= t_max)
                    median = np.median(t_end) if alive < 0.5 else np.inf
                    rows.append((name, tau, lam, g, K, arm, alive, median))
                    print(f"{name} tau={tau} lam={lam:.4f} graph {g} (K={K}) {arm}: alive at T {alive:.2f}, "
                          f"median {median:.1f}", flush=True)
            with open(out / "star_vs_network.csv", "w") as f:
                f.write("process,tau,lambda,graph,d_max,arm,alive_at_T,median_T\n")
                for r in rows:
                    f.write(f"{r[0]},{r[1]},{r[2]:.4f},{r[3]},{r[4]},{r[5]},{r[6]:.2f},{r[7]:.1f}\n")
            np.savez(out / "extinction_times.npz", **{f"{k[0]}|{k[1]}|{k[2]}|{k[3]}": v for k, v in curves.items()})

    import matplotlib.pyplot as plt
    colors = {"network": "#2a78d6", "star": "#eb6834"}
    plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                         "axes.grid": True, "grid.color": "#e5e5e5", "font.size": 10})
    fig, axes = plt.subplots(2, 2, figsize=(9, 7), sharex=True, sharey=True)
    t = np.logspace(-1, 3, 400)
    for row, tau in enumerate(TAUS):
        for col, name in enumerate(PROCESSES):
            ax = axes[row, col]
            lam = FACTOR * lambda50(name, tau)
            for arm, style in [("network", "-"), ("star", "--")]:
                for g in range(n_graphs):
                    t_end = curves[(name, tau, g, arm)]
                    ax.plot(t, [(t_end >= s).mean() for s in t], style, color=colors[arm], lw=1.5, alpha=0.85,
                            label=("network started at its largest hub" if arm == "network"
                                   else "isolated star, K = d_max") if g == 0 else None)
            ax.set_xscale("log")
            ax.set_ylim(-0.03, 1.05)
            label = "SIRS, η = 1" if name.startswith("SIRS") else "SIS"
            ax.set_title(f"{label}, τ = {tau}, λ = 1.5 λ50 = {lam:.3f}")
            if col == 0:
                ax.set_ylabel("fraction of runs alive, P(T > t)")
            if row == 1:
                ax.set_xlabel("time t")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=2, frameon=False, bbox_to_anchor=(0.5, -0.01))
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(root / "results" / "network_vs_star.png", dpi=200)


if __name__ == "__main__":
    main()
