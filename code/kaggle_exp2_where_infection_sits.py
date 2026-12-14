"""
Kaggle version of exp2_where_infection_sits.py (self-contained: paste into one notebook cell and run).

Experiment 2: where does the infection sit? SIS, SIRS (eta = 1) and SIRS (eta = 0.2), tau = 2.5 and 3.3,
each at lambda_50 and at 1.5 * lambda_50 of that process; the figures use 1.5 * lambda_50.
n = 10^4, the 5 standard graphs, 40 runs per graph, each started from 5 random infected vertices,
T = 1000. Only surviving runs are used; rho_v = (time vertex v is infected during [0, T]) / T.
SIS is simulated as SIRS with eta = 10^6.

    rho(d)  mean rho_v over the degree class [2^j, 2^(j+1)), divided by its maximum (1 for SIS, eta/(1+eta) for SIRS)
    S(x)    share of sum_v rho_v held by the fraction x of vertices of largest degree (ties by index)
    G       2 * (area between S and the diagonal) = 2 * mean_k S_k - 1 - 1/n

Outputs in the working directory: rho_by_degree.csv, share_curve.csv, summary.csv, Localisation1.png, Localisation2.png
Seeds: run r on graph g uses default_rng([2, round(100 tau), round(10 eta), round(10^4 lambda), g, r]).
"""

import os
from concurrent.futures import ThreadPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
from numba import njit

n, t_max, n_graphs, runs_per_graph = 10_000, 1000.0, 5, 40
TAUS = [2.5, 3.3]
PROCESSES = {"SIS": 1e6, "SIRS eta=1": 1.0, "SIRS eta=0.2": 0.2}
FACTORS = [1.0, 1.5]
# lambda_50 from code/lambda50_calibration.py (results/lambda50/lambda50.csv), 200 runs per lambda
LAMBDA50 = {("SIS", 2.5): 0.17128, ("SIRS eta=1", 2.5): 0.18057, ("SIRS eta=0.2", 2.5): 0.24258,
            ("SIS", 3.3): 0.40578, ("SIRS eta=1", 3.3): 0.49070, ("SIRS eta=0.2", 3.3): 0.61128}
S, I, R = 0, 1, 2


def configuration_model(n, tau, seed):
    """Erased configuration model (same as generate_cm.py). Returns (start, neighbors_flat)."""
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
    edges = np.column_stack([codes // n, codes % n])
    source = np.concatenate([edges[:, 0], edges[:, 1]])
    target = np.concatenate([edges[:, 1], edges[:, 0]])
    neighbors_flat = target[np.argsort(source, kind="stable")]
    start = np.zeros(n + 1, dtype=np.int64)
    start[1:] = np.cumsum(np.bincount(source, minlength=n))
    return start, neighbors_flat


@njit(nogil=True)
def simulate(start, neighbors_flat, lam, eta, initial_infected, t_max, seed):
    """Exact SIRS (same as simulate_sirs_cm.py). Returns (died, total time each vertex was infected)."""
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
    time_infected = np.zeros(n)
    infected_since = np.zeros(n)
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
            break
        x = np.random.random() * total_rate
        if x < n_inf:                                  # healing I -> R
            v = infected[np.random.randint(n_inf)]
            state[v] = R
            time_infected[v] += t - infected_since[v]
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
                infected_since[v] = t
                infected[n_inf] = v; pos_inf[v] = n_inf; n_inf += 1
                for p in range(start[v], start[v + 1]):
                    half_edges[n_he] = p; pos_he[p] = n_he; n_he += 1

    died = n_inf == 0
    t_end = t if died else t_max
    for k in range(n_inf):                             # vertices still infected at the end
        v = infected[k]
        time_infected[v] += t_end - infected_since[v]
    return died, time_infected


def rho_of_surviving_runs(graph, g, tau, lam, eta):
    start, neighbors_flat = graph
    def one_run(r):
        rng = np.random.default_rng([2, round(100 * tau), round(10 * eta), round(1e4 * lam), g, r])
        initial = rng.choice(n, size=5, replace=False).astype(np.int64)
        died, time_infected = simulate(start, neighbors_flat, lam, eta, initial, t_max, int(rng.integers(2**31)))
        return died, time_infected / t_max
    with ThreadPoolExecutor(os.cpu_count()) as pool:
        results = list(pool.map(one_run, range(runs_per_graph)))
    return [rho for died, rho in results if not died]


def mean_se(values):
    values = np.asarray(values, dtype=float)
    return values.mean(axis=0), values.std(axis=0, ddof=1) / np.sqrt(len(values))


bins = 2 ** np.arange(15)                              # degree classes [2^j, 2^(j+1))
x_grid = np.arange(0, 101) / 100
rho_rows, share_rows, summary_rows = [], [], []
for tau in TAUS:
    graphs = [configuration_model(n, tau, seed=[n, round(100 * tau), g]) for g in range(n_graphs)]
    for name, eta in PROCESSES.items():
        ceiling = 1.0 if eta > 1e5 else eta / (1 + eta)
        for factor in FACTORS:
            lam = factor * LAMBDA50[(name, tau)]
            rho_by_class, curves, G_index, top1, top10, hub_share, hub_rho = [], [], [], [], [], [], []
            for g, graph in enumerate(graphs):
                deg = np.diff(graph[0])
                assert deg.max() < 2 ** 15
                order = np.lexsort((np.arange(n), -deg))          # largest degree first, ties by index
                cls = np.floor(np.log2(deg)).astype(int)
                for rho in rho_of_surviving_runs(graph, g, tau, lam, eta):
                    per_class = np.full(len(bins), np.nan)
                    for j in np.unique(cls):
                        per_class[j] = rho[cls == j].mean() / ceiling
                    rho_by_class.append(per_class)
                    S_curve = np.cumsum(rho[order]) / rho.sum()
                    curves.append(np.concatenate([[0.0], S_curve])[np.round(x_grid * n).astype(int)])
                    G_index.append(2 * S_curve.mean() - 1 - 1 / n)
                    top1.append(S_curve[n // 100 - 1])
                    top10.append(S_curve[n // 10 - 1])
                    hub_share.append(S_curve[0])
                    hub_rho.append(rho[order[0]] / ceiling)
            runs_alive = len(curves)
            print(f"{name} tau={tau} lam={lam:.4f} ({factor} lambda_50): {runs_alive} surviving runs, "
                  f"G = {np.mean(G_index):.3f}, top 1% {np.mean(top1):.3f}, top 10% {np.mean(top10):.3f}",
                  flush=True)
            rho_by_class = np.array(rho_by_class)
            for j in range(len(bins)):
                col = rho_by_class[:, j]
                col = col[~np.isnan(col)]
                if len(col) > 0:
                    se = col.std(ddof=1) / np.sqrt(len(col)) if len(col) > 1 else np.nan
                    rho_rows.append((name, tau, factor, lam, 2 ** j, col.mean(), se, len(col)))
            m, se = mean_se(curves)
            for x, a, b in zip(x_grid, m, se):
                share_rows.append((name, tau, factor, lam, x, a, b))
            summary_rows.append((name, tau, factor, lam, runs_alive, *mean_se(G_index), *mean_se(top1),
                                 *mean_se(top10), *mean_se(hub_share), *mean_se(hub_rho)))

with open("rho_by_degree.csv", "w") as f:
    f.write("process,tau,factor,lambda,d_low,rho_over_max,se,runs\n")
    for r in rho_rows:
        f.write(",".join(str(v) for v in r) + "\n")
with open("share_curve.csv", "w") as f:
    f.write("process,tau,factor,lambda,x,S,se\n")
    for r in share_rows:
        f.write(",".join(str(v) for v in r) + "\n")
with open("summary.csv", "w") as f:
    f.write("process,tau,factor,lambda,surviving_runs,G,G_se,top1,top1_se,top10,top10_se,"
            "hub_share,hub_share_se,hub_rho_over_max,hub_rho_se\n")
    for r in summary_rows:
        f.write(",".join(f"{v:.6g}" if isinstance(v, float) else str(v) for v in r) + "\n")

colors = {"SIS": "#2a78d6", "SIRS eta=1": "#eb6834", "SIRS eta=0.2": "#1baf7a"}
labels = {"SIS": "SIS", "SIRS eta=1": "SIRS, η = 1", "SIRS eta=0.2": "SIRS, η = 0.2"}
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e5e5e5", "font.size": 10})

# Figure (a): rho(d) / maximum against degree, at 1.5 lambda_50
fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
for ax, tau in zip(axes, TAUS):
    for name in PROCESSES:
        rows = [r for r in rho_rows if r[0] == name and r[1] == tau and r[2] == 1.5]
        runs_alive = [r[4] for r in summary_rows if r[0] == name and r[1] == tau and r[2] == 1.5][0]
        ax.errorbar([r[4] * np.sqrt(2) for r in rows], [r[5] for r in rows], yerr=[r[6] for r in rows],
                    fmt="o-", ms=4, capsize=2, color=colors[name],
                    label=f"{labels[name]}, λ = {rows[0][3]:.3f} ({runs_alive} runs)")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_title(f"τ = {tau}, λ = 1.5 λ50")
    ax.set_xlabel("degree d")
    ax.legend(fontsize=8, loc="lower right")
axes[0].set_ylabel("ρ(d) / maximum")
fig.tight_layout()
fig.savefig("Localisation1.png", dpi=200)

# Figure (b): share curve S(x), at 1.5 lambda_50
fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
for ax, tau in zip(axes, TAUS):
    for name in PROCESSES:
        rows = [r for r in share_rows if r[0] == name and r[1] == tau and r[2] == 1.5]
        s = [r for r in summary_rows if r[0] == name and r[1] == tau and r[2] == 1.5][0]
        ax.plot([r[4] for r in rows], [r[5] for r in rows], color=colors[name], label=f"{labels[name]}, G = {s[5]:.3f}")
    ax.plot([0, 1], [0, 1], ":", color="grey", lw=1)
    ax.set_title(f"τ = {tau}, λ = 1.5 λ50")
    ax.set_xlabel("fraction x of vertices, largest degree first")
    ax.legend(fontsize=8, loc="lower right")
axes[0].set_ylabel("share S(x) of the total infected time")
fig.tight_layout()
fig.savefig("Localisation2.png", dpi=200)
plt.show()
