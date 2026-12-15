"""
EXP-I08-CM (item 6 of the Part 3(b) plan): fraction of time infected against degree.

Standard run (5 standard graphs of make_graphs(10^4, tau) x 20 runs, 5 uniformly random
starting infected vertices, T_max = 1000). For each surviving run, rho_v = time_infected_v / T_max.
Vertices are grouped in degree bins [2^j, 2^(j+1)); rho(d) of a bin = mean of rho_v over its
vertices, then mean over the surviving runs (5 graphs pooled), standard error from the spread
between surviving runs.

Seeds: run r on graph g uses default_rng([round(100 tau), round(10 eta), round(1000 lambda), g, r]).

Usage:
    python item6_infection_by_degree.py         run everything, write the CSV, draw the figure
    python item6_infection_by_degree.py plot    only draw the figure from the CSV

Output: results/item6/infection_by_degree.csv and infection_by_degree.png
"""

import csv
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from numba import njit

from run_point import make_graphs
from simulate_sirs_cm import _simulate

n, t_max, runs_per_graph = 10_000, 1000.0, 20
# (tau, eta): (lambda*, lambda of EXP-I07-CM)
COMBINATIONS = {(2.5, 1.0): (0.20, 0.4192), (2.5, 0.2): (0.23, 0.4192),
                (3.3, 1.0): (0.52, 0.6475), (3.3, 0.2): (0.55, 0.6475)}

simulate_nogil = njit(nogil=True)(_simulate.py_func)          # group's simulator, run in threads
out = Path(__file__).resolve().parent.parent / "results" / "item6"


def runs_on_graph(G, g, tau, eta, lam):
    """runs_per_graph standard runs on G; returns rho_v of every surviving run (one row per run)."""
    def one_run(r):
        rng = np.random.default_rng([round(100 * tau), round(10 * eta), round(1000 * lam), g, r])
        initial = rng.choice(G.n, size=5, replace=False).astype(np.int64)
        sim_seed = int(rng.integers(2**31))
        return simulate_nogil(G.start, G.neighbors_flat, lam, eta, initial, t_max, 1.0, sim_seed)
    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(one_run, range(runs_per_graph)))
    rho = []
    for t_end, died, I_record, time_infected in results:
        if died:
            continue
        rho.append(time_infected / t_max)
        # check: mean of rho_v = time average of I(t)/n (I recorded every 1 time unit)
        assert abs(rho[-1].mean() - I_record[:-1].mean() / G.n) < 0.01 * rho[-1].mean() + 1e-3
    return np.array(rho).reshape(-1, G.n)


def run_all():
    rows = []
    for (tau, eta), lams in COMBINATIONS.items():
        graphs = make_graphs(n, tau)
        bound = eta / (1 + eta)
        for lam in lams:
            per_bin = {}                         # bin j -> list of per-run bin means
            n_in_bin = {}                        # bin j -> total number of vertices over the 5 graphs
            hub_rho, survived = [], 0
            for g, G in enumerate(graphs):
                deg = G.degrees()
                rho = runs_on_graph(G, g, tau, eta, lam)
                survived += len(rho)
                hub_rho += list(rho[:, np.argmax(deg)])
                bins = np.floor(np.log2(np.maximum(deg, 1))).astype(int)
                for j in np.unique(bins[deg > 0]):
                    members = (bins == j) & (deg > 0)
                    n_in_bin[j] = n_in_bin.get(j, 0) + members.sum()
                    per_bin.setdefault(j, []).extend(rho[:, members].mean(axis=1))
            for j in sorted(per_bin):
                values = np.array(per_bin[j])
                rows.append({"tau": tau, "eta": eta, "lambda": lam, "d_low": 2**j, "d_high": 2**(j + 1) - 1,
                             "vertices": int(n_in_bin[j]), "runs_surviving": survived,
                             "rho": values.mean() if len(values) else np.nan,
                             "rho_se": values.std(ddof=1) / np.sqrt(len(values)) if len(values) > 1 else np.nan,
                             "bound": bound})
            print(f"tau={tau} eta={eta} lam={lam}: {survived} surviving runs, "
                  f"rho of the largest hub = {np.mean(hub_rho):.3f} (bound {bound:.3f})", flush=True)
            for r in rows[-len(per_bin):]:
                print(f"   d {r['d_low']:>5}-{r['d_high']:<5} ({r['vertices']:>5} vertices): "
                      f"rho = {r['rho']:.4f} +- {r['rho_se']:.4f}")

            with open(out / "infection_by_degree.csv", "w") as f:
                keys = list(rows[0])
                f.write(",".join(keys) + "\n")
                for r in rows:
                    f.write(",".join(f"{r[key]:.4f}" if isinstance(r[key], float) else str(r[key])
                                     for key in keys) + "\n")


def plot():
    import matplotlib.pyplot as plt
    with open(out / "infection_by_degree.csv") as f:
        rows = [{key: float(value) for key, value in row.items()} for row in csv.DictReader(f)]
    plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                         "axes.grid": True, "grid.color": "#e5e5e5", "font.size": 10})
    fig, axes = plt.subplots(2, 2, figsize=(11, 8), sharex="row", sharey=True)
    for ax, ((tau, eta), lams) in zip(axes.flat, COMBINATIONS.items()):
        for lam, color, name in zip(lams, ["#eb6834", "#2a78d6"], ["λ* (survival ≈ 1/2)", "larger λ (item 5)"]):
            sel = [r for r in rows if r["tau"] == tau and r["eta"] == eta and r["lambda"] == round(lam, 4)]
            d = np.sqrt([r["d_low"] * (r["d_high"] + 1) for r in sel])      # geometric centre of the bin
            ax.errorbar(d, [r["rho"] for r in sel], yerr=[r["rho_se"] for r in sel], fmt="o-", ms=5,
                        lw=1.8, capsize=2, color=color, label=f"{name}: λ = {lam:.3g}")
        ax.axhline(eta / (1 + eta), color="#555555", ls="--", lw=1, label="maximum η/(1+η)")
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_title(f"τ = {tau:g}, η = {eta:g}")
        ax.set_xlabel("degree d")
        ax.set_ylabel("fraction of time infected ρ(d)")
        ax.legend(frameon=False, fontsize=8, loc="lower right")
    fig.suptitle("Fraction of time infected against degree (n = 10⁴, 5 graphs × 20 runs, surviving runs, "
                 "degree bins [2^j, 2^(j+1)))", fontsize=10)
    fig.tight_layout()
    fig.savefig(out / "infection_by_degree.png", dpi=200)


if __name__ == "__main__":
    out.mkdir(parents=True, exist_ok=True)
    if len(sys.argv) == 1:
        run_all()
    plot()
