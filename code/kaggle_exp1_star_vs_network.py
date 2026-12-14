"""
Kaggle version of exp1_star_vs_network.py (self-contained: paste into one notebook cell and run).

Experiment 1: network started at its largest hub against the isolated star of that hub (K = d_max
leaves), for SIRS (eta = 1) and SIS, tau = 2.5 and 3.3. Each process runs at 1.5 * its own lambda_50.
n = 10^4, the 5 standard graphs, 100 runs per graph for the network and for the star, T = 1000.
SIS is simulated as SIRS with eta = 10^6.

Outputs in the working directory: star_vs_network.csv, extinction_times.npz, network_vs_star.png
Seeds: run r of arm a (0 network, 1 star) on graph g uses default_rng([1, a, round(100 tau), round(10 eta), g, r]).
"""

import os
from concurrent.futures import ThreadPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
from numba import njit

n, t_max, n_graphs, runs = 10_000, 1000.0, 5, 100
TAUS = [2.5, 3.3]
PROCESSES = {"SIRS eta=1": 1.0, "SIS": 1e6}
FACTOR = 1.5
# lambda_50 from code/lambda50_calibration.py (results/lambda50/lambda50.csv), 200 runs per lambda
LAMBDA50 = {("SIS", 2.5): 0.17128, ("SIRS eta=1", 2.5): 0.18057,
            ("SIS", 3.3): 0.40578, ("SIRS eta=1", 3.3): 0.49070}
S, I, R = 0, 1, 2


def make_graph(n, edges):
    """Neighbour lists in one flat array: the neighbours of i are neighbors_flat[start[i]:start[i+1]]."""
    edges = np.asarray(edges, dtype=np.int64).reshape(-1, 2)
    source = np.concatenate([edges[:, 0], edges[:, 1]])
    target = np.concatenate([edges[:, 1], edges[:, 0]])
    neighbors_flat = target[np.argsort(source, kind="stable")]
    start = np.zeros(n + 1, dtype=np.int64)
    start[1:] = np.cumsum(np.bincount(source, minlength=n))
    return start, neighbors_flat


def configuration_model(n, tau, seed):
    """Erased configuration model with degrees 2 + floor(U^(-1/(tau-1))) (same as generate_cm.py)."""
    rng = np.random.default_rng(seed)
    u = 1.0 - rng.random(n)
    degrees = 2 + np.floor(u ** (-1.0 / (tau - 1.0))).astype(np.int64)
    if degrees.sum() % 2 == 1:
        degrees[rng.integers(n)] += 1
    half_edges = np.repeat(np.arange(n), degrees)
    rng.shuffle(half_edges)
    edges = half_edges.reshape(-1, 2)
    edges = edges[edges[:, 0] != edges[:, 1]]
    edges = np.sort(edges, axis=1)
    codes = np.unique(edges[:, 0] * n + edges[:, 1])
    return make_graph(n, np.column_stack([codes // n, codes % n]))


@njit(nogil=True)
def simulate(start, neighbors_flat, lam, eta, initial_infected, t_max, seed):
    """Exact SIRS (Gillespie with thinning, same as simulate_sirs_cm.py). Returns the extinction time (t_max if alive)."""
    np.random.seed(seed)
    n = len(start) - 1
    state = np.zeros(n, dtype=np.int64)
    infected = np.empty(n, dtype=np.int64); pos_inf = np.full(n, -1, dtype=np.int64)
    recovered = np.empty(n, dtype=np.int64); pos_rec = np.full(n, -1, dtype=np.int64)
    n_inf = 0
    n_rec = 0
    half_edges = np.empty(len(neighbors_flat), dtype=np.int64)
    pos_he = np.full(len(neighbors_flat), -1, dtype=np.int64)
    n_he = 0
    for v in initial_infected:
        if state[v] == I:
            continue
        state[v] = I
        infected[n_inf] = v; pos_inf[v] = n_inf; n_inf += 1
        for p in range(start[v], start[v + 1]):
            half_edges[n_he] = p; pos_he[p] = n_he; n_he += 1

    t = 0.0
    while n_inf > 0:
        total_rate = n_inf + lam * n_he + eta * n_rec
        t += np.random.exponential(1.0 / total_rate)
        if t >= t_max:
            return t_max
        x = np.random.random() * total_rate
        if x < n_inf:                                  # healing I -> R
            v = infected[np.random.randint(n_inf)]
            state[v] = R
            last = infected[n_inf - 1]; infected[pos_inf[v]] = last; pos_inf[last] = pos_inf[v]; n_inf -= 1
            recovered[n_rec] = v; pos_rec[v] = n_rec; n_rec += 1
            for p in range(start[v], start[v + 1]):
                k = pos_he[p]
                last_p = half_edges[n_he - 1]; half_edges[k] = last_p; pos_he[last_p] = k
                pos_he[p] = -1; n_he -= 1
        elif x < n_inf + eta * n_rec:                  # losing immunity R -> S
            v = recovered[np.random.randint(n_rec)]
            state[v] = S
            last = recovered[n_rec - 1]; recovered[pos_rec[v]] = last; pos_rec[last] = pos_rec[v]; n_rec -= 1
        else:                                          # infection try along a random infected half-edge
            v = neighbors_flat[half_edges[np.random.randint(n_he)]]
            if state[v] == S:
                state[v] = I
                infected[n_inf] = v; pos_inf[v] = n_inf; n_inf += 1
                for p in range(start[v], start[v + 1]):
                    half_edges[n_he] = p; pos_he[p] = n_he; n_he += 1
    return t


def extinction_times(graph, first, lam, eta, prefix):
    start, neighbors_flat = graph
    def one_run(r):
        seed = int(np.random.default_rng(prefix + [r]).integers(2**31))
        return simulate(start, neighbors_flat, lam, eta, np.array([first], dtype=np.int64), t_max, seed)
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        return np.array(list(pool.map(one_run, range(runs))))


curves, rows = {}, []
for tau in TAUS:
    graphs = [configuration_model(n, tau, seed=[n, round(100 * tau), g]) for g in range(n_graphs)]
    for name, eta in PROCESSES.items():
        lam = FACTOR * LAMBDA50[(name, tau)]
        for g, graph in enumerate(graphs):
            degrees = np.diff(graph[0])
            K, hub = int(degrees.max()), int(np.argmax(degrees))
            star = make_graph(K + 1, [(0, i) for i in range(1, K + 1)])
            for a, (arm, G, first) in enumerate([("network", graph, hub), ("star", star, 0)]):
                t_end = extinction_times(G, first, lam, eta, [1, a, round(100 * tau), round(10 * eta), g])
                curves[(name, tau, g, arm)] = t_end
                alive = np.mean(t_end >= t_max)
                median = np.median(t_end) if alive < 0.5 else np.inf
                rows.append((name, tau, lam, g, K, arm, alive, median))
                print(f"{name} tau={tau} lam={lam:.4f} graph {g} (K={K}) {arm}: alive at T {alive:.2f}, "
                      f"median {median:.1f}", flush=True)

with open("star_vs_network.csv", "w") as f:
    f.write("process,tau,lambda,graph,d_max,arm,alive_at_T,median_T\n")
    for r in rows:
        f.write(f"{r[0]},{r[1]},{r[2]:.4f},{r[3]},{r[4]},{r[5]},{r[6]:.2f},{r[7]:.1f}\n")
np.savez("extinction_times.npz", **{f"{k[0]}|{k[1]}|{k[2]}|{k[3]}": v for k, v in curves.items()})

colors = {"network": "#2a78d6", "star": "#eb6834"}
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e5e5e5", "font.size": 10})
fig, axes = plt.subplots(2, 2, figsize=(9, 7), sharex=True, sharey=True)
t = np.logspace(-1, 3, 400)
for row, tau in enumerate(TAUS):
    for col, name in enumerate(PROCESSES):
        ax = axes[row, col]
        lam = FACTOR * LAMBDA50[(name, tau)]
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
fig.savefig("network_vs_star.png", dpi=200)
plt.show()
