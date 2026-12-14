"""
Experiment 2: where does the infection sit? SIS, SIRS (eta = 1) and SIRS (eta = 0.2), tau = 2.5 and 3.3.

Same observables as Ian's EXP-S02-CM, with one rule for lambda: each process runs at
lambda_50 and at 1.5 * lambda_50 of that process and tau (results/lambda50/lambda50.csv); the
figures use 1.5 * lambda_50. n = 10^4, the 5 standard graphs, 40 runs per graph, each run started
from 5 uniformly random infected vertices, T = 1000. Only surviving runs are used.
For each surviving run, rho_v = (time vertex v is infected during [0, T]) / T.
SIS is simulated as SIRS with eta = 10^6.

Observables (per surviving run, then mean and standard error over surviving runs):
    rho(d)  mean rho_v over the degree class [2^j, 2^(j+1)), divided by its largest possible value
            (1 for SIS, eta/(1+eta) for SIRS)
    S(x)    share of sum_v rho_v held by the fraction x of vertices of largest degree (ties by index)
    G       2 * (area between S and the diagonal) = 2 * mean_k S_k - 1 - 1/n
    shares of the top 1% and 10% of vertices, and of the largest hub

Usage: python exp2_where_infection_sits.py -> results/exp2/*.csv, results/Localisation1.png, Localisation2.png
Seeds: run r on graph g uses default_rng([2, round(100 tau), round(10 eta), round(10^4 lambda), g, r]).
"""

import csv
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from numba import njit

from generate_cm import configuration_model
from simulate_sirs_cm import _simulate

n, t_max, n_graphs, runs_per_graph = 10_000, 1000.0, 5, 40
TAUS = [2.5, 3.3]
PROCESSES = {"SIS": 1e6, "SIRS eta=1": 1.0, "SIRS eta=0.2": 0.2}
FACTORS = [1.0, 1.5]

simulate = njit(nogil=True)(_simulate.py_func)
root = Path(__file__).resolve().parent.parent
out = root / "results" / "exp2"


def lambda50(name, tau):
    with open(root / "results" / "lambda50" / "lambda50.csv") as f:
        for row in csv.DictReader(f):
            if row["process"] == name and float(row["tau"]) == tau:
                return float(row["lambda50"])
    raise KeyError((name, tau))


def ceiling(eta):
    return 1.0 if eta > 1e5 else eta / (1 + eta)


def rho_of_surviving_runs(G, g, tau, lam, eta):
    """rho_v of every surviving run on graph G (one row per run)."""
    def one_run(r):
        rng = np.random.default_rng([2, round(100 * tau), round(10 * eta), round(1e4 * lam), g, r])
        initial = rng.choice(G.n, size=5, replace=False).astype(np.int64)
        _, died, _, time_infected = simulate(G.start, G.neighbors_flat, lam, eta, initial, t_max, t_max,
                                             int(rng.integers(2**31)))
        return died, time_infected / t_max
    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(one_run, range(runs_per_graph)))
    return [rho for died, rho in results if not died]


def mean_se(values):
    values = np.asarray(values, dtype=float)
    return values.mean(axis=0), values.std(axis=0, ddof=1) / np.sqrt(len(values))


def main():
    out.mkdir(parents=True, exist_ok=True)
    max_degree = 2 ** 14
    bins = 2 ** np.arange(15)                      # degree classes [2^j, 2^(j+1))
    x_grid = np.arange(0, 101) / 100
    rho_rows, share_rows, summary_rows = [], [], []

    for tau in TAUS:
        graphs = [configuration_model(n, tau, seed=[n, round(100 * tau), g]) for g in range(n_graphs)]
        for name, eta in PROCESSES.items():
            for factor in FACTORS:
                lam = factor * lambda50(name, tau)
                rho_by_class, curves, G_index, top1, top10, hub_share, hub_rho = [], [], [], [], [], [], []
                for g, G in enumerate(graphs):
                    deg = G.degrees()
                    assert deg.max() < max_degree
                    order = np.lexsort((np.arange(n), -deg))          # largest degree first, ties by index
                    cls = np.floor(np.log2(np.maximum(deg, 1))).astype(int)
                    for rho in rho_of_surviving_runs(G, g, tau, lam, eta):
                        per_class = np.full(len(bins), np.nan)
                        for j in np.unique(cls):
                            per_class[j] = rho[cls == j].mean() / ceiling(eta)
                        rho_by_class.append(per_class)
                        S = np.cumsum(rho[order]) / rho.sum()
                        curves.append(np.concatenate([[0.0], S])[np.round(x_grid * n).astype(int)])
                        G_index.append(2 * S.mean() - 1 - 1 / n)
                        top1.append(S[n // 100 - 1])
                        top10.append(S[n // 10 - 1])
                        hub_share.append(S[0])
                        hub_rho.append(rho[order[0]] / ceiling(eta))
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
                summary_rows.append((name, tau, factor, lam, runs_alive,
                                     *mean_se(G_index), *mean_se(top1), *mean_se(top10),
                                     *mean_se(hub_share), *mean_se(hub_rho)))

                with open(out / "rho_by_degree.csv", "w") as f:
                    f.write("process,tau,factor,lambda,d_low,rho_over_max,se,runs\n")
                    for r in rho_rows:
                        f.write(",".join(str(v) for v in r) + "\n")
                with open(out / "share_curve.csv", "w") as f:
                    f.write("process,tau,factor,lambda,x,S,se\n")
                    for r in share_rows:
                        f.write(",".join(str(v) for v in r) + "\n")
                with open(out / "summary.csv", "w") as f:
                    f.write("process,tau,factor,lambda,surviving_runs,G,G_se,top1,top1_se,top10,top10_se,"
                            "hub_share,hub_share_se,hub_rho_over_max,hub_rho_se\n")
                    for r in summary_rows:
                        f.write(",".join(f"{v:.6g}" if isinstance(v, float) else str(v) for v in r) + "\n")

    import matplotlib.pyplot as plt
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
            d_mid = [r[4] * np.sqrt(2) for r in rows]
            ax.errorbar(d_mid, [r[5] for r in rows], yerr=[r[6] for r in rows], fmt="o-", ms=4, capsize=2,
                        color=colors[name], label=f"{labels[name]}, λ = {rows[0][3]:.3f} ({runs_alive} runs)")
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_title(f"τ = {tau}, λ = 1.5 λ50")
        ax.set_xlabel("degree d")
        ax.legend(fontsize=8, loc="lower right")
    axes[0].set_ylabel("ρ(d) / maximum")
    fig.tight_layout()
    fig.savefig(root / "results" / "Localisation1.png", dpi=200)

    # Figure (b): share curve S(x), linear x, at 1.5 lambda_50
    fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharey=True)
    for ax, tau in zip(axes, TAUS):
        for name in PROCESSES:
            rows = [r for r in share_rows if r[0] == name and r[1] == tau and r[2] == 1.5]
            s = [r for r in summary_rows if r[0] == name and r[1] == tau and r[2] == 1.5][0]
            ax.plot([r[4] for r in rows], [r[5] for r in rows], color=colors[name],
                    label=f"{labels[name]}, G = {s[5]:.3f}")
        ax.plot([0, 1], [0, 1], ":", color="grey", lw=1)
        ax.set_title(f"τ = {tau}, λ = 1.5 λ50")
        ax.set_xlabel("fraction x of vertices, largest degree first")
        ax.legend(fontsize=8, loc="lower right")
    axes[0].set_ylabel("share S(x) of the total infected time")
    fig.tight_layout()
    fig.savefig(root / "results" / "Localisation2.png", dpi=200)


if __name__ == "__main__":
    main()
