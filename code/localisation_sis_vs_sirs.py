"""
EXP-S02-CM: where the infection sits, SIS against SIRS (eta = 1 and 0.2), at matched distance from
each model's own threshold lambda*.

Standard run (5 standard graphs of make_graphs(10^4, tau) x 20 runs, 5 uniformly random starting
infected vertices, T_max = 1000), surviving runs only. For each surviving run, rho_v = time_infected_v / T_max.

lambda values (two per model and tau):
    SIRS: the values of item 6 (EXP-I08-CM): lambda* of the parameter table and the item 5 lambda.
          Runs are done by item6_infection_by_degree.runs_on_graph with the same seeds, so they are
          exactly the item 6 runs (check_sirs_matches_item6 tests this).
    SIS:  lambda*_SIS of EXP-S01-CM (0.161, 0.398) and lambda*_SIS times the ratio
          (item 5 lambda) / (lambda*_SIRS, eta = 1, EXP-I11-CM) = 0.4192/0.1768 (tau = 2.5),
          0.6475/0.4872 (tau = 3.3), i.e. 0.381 and 0.529 (Ian's choice (b), 2026-12-05).
          Seeds: run r on graph g uses default_rng([round(100 tau), 999, round(1000 lambda), g, r])
          (999 in place of round(10 eta); marks SIS).

Observables, each computed per surviving run, then mean and standard error over surviving runs
(5 graphs pooled):
    1. rho(d): mean rho_v over vertices with degree in [2^j, 2^(j+1)) (as item 6); shown divided by the
       maximum, 1 for SIS and eta/(1 + eta) for SIRS.
    2. cumulative share: vertices sorted by degree, largest first (ties by vertex index); share of the
       total infected time sum_v rho_v held by the first x*n vertices, for x on a log grid joined with
       the linear grid 0.01, 0.02, ..., 1. Concentration index G = 2 * (area between this curve L(x) and
       the diagonal), computed per run from all n points: with L_k the share of the top k vertices,
       G = 2 * (1/n) sum_k L_k - 1 - 1/n (trapezoid rule). G = 0: no preference for high degree;
       G -> 1: all infected time on the top vertex.
    3. distance from the largest hub: share of the total infected time on vertices at graph distance
       k = 0, 1, 2, ... from the vertex of largest degree (-1 = not connected to it), next to the
       share of vertices at that distance.

Usage:
    python localisation_sis_vs_sirs.py         run everything, write the CSVs, draw the figures
    python localisation_sis_vs_sirs.py plot    only draw the figures from the CSVs

Output: results/localisation/rho_by_degree.csv, cum_share.csv, distance_share.csv,
        localisation_lambda_star.png (lambda*), localisation_larger_lambda.png (larger lambda),
        localisation_rho_by_degree.png (report figure: rho(d)/maximum at lambda* only),
        concentration_index.csv, localisation_cum_share_linear.png (cumulative share, linear x, lambda*)
"""

import csv
import sys
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from numba import njit

from item6_infection_by_degree import runs_on_graph as sirs_runs_on_graph
from run_point import make_graphs
from simulate_sis_cm import _simulate as _simulate_sis

n, t_max, runs_per_graph = 10_000, 1000.0, 20
TAUS = [2.5, 3.3]
# model -> tau -> (lambda*, larger lambda); model = (name, eta)
LAMBDAS = {("SIS", 0.0): {2.5: (0.161, 0.381), 3.3: (0.398, 0.529)},
           ("SIRS", 1.0): {2.5: (0.20, 0.4192), 3.3: (0.52, 0.6475)},
           ("SIRS", 0.2): {2.5: (0.23, 0.4192), 3.3: (0.55, 0.6475)}}
X_GRID = np.unique(np.concatenate([np.round(np.logspace(-4, 0, 33) * n).astype(int),
                                   np.arange(1, 101) * (n // 100)]))       # number of top vertices

simulate_sis_nogil = njit(nogil=True)(_simulate_sis.py_func)
ROOT = Path(__file__).resolve().parent.parent
out = ROOT / "results" / "localisation"


def ceiling(model):
    name, eta = model
    return 1.0 if name == "SIS" else eta / (1 + eta)


def sis_runs_on_graph(G, g, tau, lam):
    """runs_per_graph SIS standard runs on G; rho_v of every surviving run (one row per run)."""
    def one_run(r):
        rng = np.random.default_rng([round(100 * tau), 999, round(1000 * lam), g, r])
        initial = rng.choice(G.n, size=5, replace=False).astype(np.int64)
        sim_seed = int(rng.integers(2**31))
        return simulate_sis_nogil(G.start, G.neighbors_flat, lam, initial, t_max, 1.0, sim_seed)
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


def distances_from(G, source):
    """Graph distance from source by breadth-first search; -1 if not connected."""
    dist = np.full(G.n, -1, dtype=np.int64)
    dist[source] = 0
    queue = deque([source])
    while queue:
        v = queue.popleft()
        for w in G.neighbors(v):
            if dist[w] < 0:
                dist[w] = dist[v] + 1
                queue.append(w)
    return dist


def concentration_index(cs):
    """G = 2 * area between the cumulative share L_k (k = 1..n, L_0 = 0) and the diagonal, per row."""
    return 2 * cs.mean(axis=1) - 1 - 1 / cs.shape[1]


def check_concentration_index():
    """G = 0 for equal rho_v, 1 - 1/n when all infected time is on the top vertex."""
    m = 1000
    flat = np.cumsum(np.ones((1, m)), axis=1) / m
    top = np.ones((1, m))
    assert abs(concentration_index(flat)[0]) < 1e-12
    assert abs(concentration_index(top)[0] - (1 - 1 / m)) < 1e-12
    print("check: concentration index 0 for equal rho, 1 - 1/n for a single vertex")


def mean_se(values):
    values = np.asarray(values, dtype=float)
    return values.mean(axis=0), values.std(axis=0, ddof=1) / np.sqrt(len(values))


def check_sirs_matches_item6(rows):
    """The SIRS runs reproduce the item 6 CSV (rho per degree bin, number of surviving runs)."""
    with open(ROOT / "results" / "item6" / "infection_by_degree.csv") as f:
        old = list(csv.DictReader(f))
    checked = 0
    for r in rows:
        if r["model"] != "SIRS":
            continue
        match = [o for o in old if float(o["tau"]) == r["tau"] and float(o["eta"]) == r["eta"]
                 and float(o["lambda"]) == round(r["lambda"], 4) and int(o["d_low"]) == r["d_low"]]
        assert len(match) == 1, r
        assert int(match[0]["runs_surviving"]) == r["runs_surviving"]
        old_rho = float(match[0]["rho"])
        assert (np.isnan(old_rho) and np.isnan(r["rho"])) or abs(old_rho - r["rho"]) < 1e-4, (match[0], r)
        checked += 1
    print(f"check: SIRS runs reproduce item 6 ({checked} degree bins)")


def run_all():
    out.mkdir(parents=True, exist_ok=True)
    check_concentration_index()
    deg_rows, cum_rows, dist_rows, index_rows = [], [], [], []
    for tau in TAUS:
        graphs = make_graphs(n, tau)
        degs = [G.degrees() for G in graphs]
        orders = [np.argsort(-d, kind="stable") for d in degs]
        dists = [distances_from(G, int(np.argmax(d))) for G, d in zip(graphs, degs)]
        dist_classes = list(range(max(d.max() for d in dists) + 1)) + [-1]
        vertex_frac = {k: np.mean([np.mean(d == k) for d in dists]) for k in dist_classes}
        for model, by_tau in LAMBDAS.items():
            name, eta = model
            for which, lam in zip(["lambda_star", "larger"], by_tau[tau]):
                per_bin, n_in_bin, cum, shell, gini, survived = {}, {}, [], [], [], 0
                for g, G in enumerate(graphs):
                    if name == "SIS":
                        rho = sis_runs_on_graph(G, g, tau, lam)
                    else:
                        rho = sirs_runs_on_graph(G, g, tau, eta, lam)
                    survived += len(rho)
                    deg = degs[g]
                    bins = np.floor(np.log2(np.maximum(deg, 1))).astype(int)
                    for j in np.unique(bins[deg > 0]):
                        members = (bins == j) & (deg > 0)
                        n_in_bin[j] = n_in_bin.get(j, 0) + members.sum()
                        per_bin.setdefault(j, []).extend(rho[:, members].mean(axis=1))
                    total = rho.sum(axis=1, keepdims=True)
                    cs = np.cumsum(rho[:, orders[g]], axis=1) / total
                    cum.extend(cs[:, X_GRID - 1])
                    gini.extend(concentration_index(cs))
                    shell.extend(np.stack([rho[:, dists[g] == k].sum(axis=1) for k in dist_classes], axis=1)
                                 / total)
                base = {"model": name, "eta": eta, "tau": tau, "lambda": lam, "which": which,
                        "runs_surviving": survived}
                for j in sorted(per_bin):
                    m, se = mean_se(per_bin[j]) if len(per_bin[j]) > 1 else (np.mean(per_bin[j]), np.nan)
                    deg_rows.append({**base, "d_low": 2**j, "d_high": 2**(j + 1) - 1, "vertices": int(n_in_bin[j]),
                                     "rho": float(m), "rho_se": float(se), "ceiling": ceiling(model)})
                m, se = mean_se(cum)
                for k, mk, sk in zip(X_GRID, m, se):
                    cum_rows.append({**base, "top_vertices": int(k), "fraction_of_vertices": k / n,
                                     "share": float(mk), "share_se": float(sk)})
                m, se = mean_se(gini)
                index_rows.append({**base, "index": float(m), "index_se": float(se)})
                m, se = mean_se(shell)
                for k, mk, sk in zip(dist_classes, m, se):
                    dist_rows.append({**base, "distance": k, "vertex_fraction": float(vertex_frac[k]),
                                      "share": float(mk), "share_se": float(sk)})
                top1 = next(r["share"] for r in cum_rows[::-1] if r["top_vertices"] == 100)
                print(f"{name} eta={eta} tau={tau} lam={lam} ({which}): {survived} surviving runs, "
                      f"top 1 % of vertices hold {top1:.3f} of infected time, "
                      f"index {index_rows[-1]['index']:.4f} +- {index_rows[-1]['index_se']:.4f}, shares at distance 0-3: "
                      + " ".join(f"{r['share']:.3f}" for r in dist_rows[-len(dist_classes):][:4]), flush=True)
    check_sirs_matches_item6(deg_rows)
    for name, rows in [("rho_by_degree", deg_rows), ("cum_share", cum_rows), ("distance_share", dist_rows),
                       ("concentration_index", index_rows)]:
        with open(out / f"{name}.csv", "w") as f:
            keys = list(rows[0])
            f.write(",".join(keys) + "\n")
            for r in rows:
                f.write(",".join(f"{r[key]:.5g}" if isinstance(r[key], float) else str(r[key]) for key in keys)
                        + "\n")


def plot():
    import matplotlib.pyplot as plt
    def read(name):
        with open(out / f"{name}.csv") as f:
            return [{k: (v if k in ("model", "which") else float(v)) for k, v in r.items()} for r in csv.DictReader(f)]
    deg_rows, cum_rows, dist_rows = read("rho_by_degree"), read("cum_share"), read("distance_share")
    styles = {("SIS", 0.0): ("#2a78d6", "SIS"), ("SIRS", 1.0): ("#eb6834", "SIRS, η = 1"),
              ("SIRS", 0.2): ("#1baa7c", "SIRS, η = 0.2")}
    plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                         "axes.grid": True, "grid.color": "#e5e5e5", "font.size": 9})

    def sel(rows, model, tau, which):
        return [r for r in rows if r["model"] == model[0] and r["eta"] == model[1] and r["tau"] == tau
                and r["which"] == which]

    for which, title, fname in [("lambda_star", "each model at its own λ* (survival ≈ 1/2)",
                                 "localisation_lambda_star.png"),
                                ("larger", "each model at the larger λ (same ratio λ/λ* for SIS and SIRS η = 1)",
                                 "localisation_larger_lambda.png")]:
        fig, axes = plt.subplots(3, 2, figsize=(11, 12))
        for col, tau in enumerate(TAUS):
            ax = axes[0, col]
            for model, (color, label) in styles.items():
                s = sel(deg_rows, model, tau, which)
                d = np.sqrt([r["d_low"] * (r["d_high"] + 1) for r in s])
                ax.errorbar(d, [r["rho"] / r["ceiling"] for r in s], yerr=[r["rho_se"] / r["ceiling"] for r in s],
                            fmt="o-", ms=4, lw=1.6, capsize=2, color=color,
                            label=f"{label}, λ = {s[0]['lambda']:.3g} ({int(s[0]['runs_surviving'])} runs)")
            ax.set_xscale("log"); ax.set_yscale("log")
            ax.set_xlabel("degree d")
            ax.set_title(f"τ = {tau:g}: fraction of time infected / its maximum")
            ax.legend(frameon=False, fontsize=7.5, loc="lower right")

            ax = axes[1, col]
            for model, (color, label) in styles.items():
                s = sel(cum_rows, model, tau, which)
                x = np.array([r["fraction_of_vertices"] for r in s]); y = np.array([r["share"] for r in s])
                e = np.array([r["share_se"] for r in s])
                ax.plot(x, y, "-", lw=1.8, color=color, label=label)
                ax.fill_between(x, y - e, y + e, color=color, alpha=0.2, lw=0)
            xs = np.logspace(-4, 0, 100)
            ax.plot(xs, xs, ":", color="#555555", lw=1, label="no preference (share = fraction)")
            ax.set_xscale("log"); ax.set_ylim(0, 1.02)
            ax.set_xlabel("fraction of vertices, largest degree first")
            ax.set_title(f"τ = {tau:g}: share of the total infected time", fontsize=9)
            ax.legend(frameon=False, fontsize=7.5, loc="upper left")

            ax = axes[2, col]
            s0 = sel(dist_rows, ("SIS", 0.0), tau, which)
            ks = [int(r["distance"]) for r in s0 if r["vertex_fraction"] > 0]
            x = np.arange(len(ks))
            frac = [next(r["vertex_fraction"] for r in s0 if r["distance"] == k) for k in ks]
            ax.bar(x, frac, width=0.7, color="#d9d9d9", label="share of the vertices")
            for (model, (color, label)), dx in zip(styles.items(), [-0.2, 0, 0.2]):
                s = sel(dist_rows, model, tau, which)
                ax.errorbar(x + dx, [next(r["share"] for r in s if r["distance"] == k) for k in ks],
                            yerr=[next(r["share_se"] for r in s if r["distance"] == k) for k in ks],
                            fmt="o", ms=5, capsize=2, color=color, label=label)
            ax.set_xticks(x, [("not conn." if k < 0 else str(k)) for k in ks])
            ax.set_yscale("log")
            ax.set_xlabel("graph distance from the largest hub")
            ax.set_title(f"τ = {tau:g}: share of the total infected time by distance from the hub", fontsize=9)
            ax.legend(frameon=False, fontsize=7.5)
        for ax, lab in zip(axes[:, 0], ["ρ(d) / maximum (1 for SIS, η/(1+η) for SIRS)",
                                         "cumulative share of infected time", "share of infected time"]):
            ax.set_ylabel(lab)
        fig.suptitle(f"Where the infection sits, SIS vs. SIRS, {title}\n(n = 10⁴, 5 graphs × 20 runs, surviving "
                     "runs; mean ± standard error over runs)", fontsize=10)
        fig.tight_layout()
        fig.savefig(out / fname, dpi=200)

    # report figure: first row only (rho(d) / maximum), each model at its own lambda*
    plt.rcParams.update({"font.size": 13})
    fig, axes = plt.subplots(1, 2, figsize=(11, 5.6), sharey=True)
    for ax, tau in zip(axes, TAUS):
        for model, (color, label) in styles.items():
            s = sel(deg_rows, model, tau, "lambda_star")
            s = [r for r in s if not np.isnan(r["rho"])]
            d = np.sqrt([r["d_low"] * (r["d_high"] + 1) for r in s])
            ax.errorbar(d, [r["rho"] / r["ceiling"] for r in s], yerr=[r["rho_se"] / r["ceiling"] for r in s],
                        fmt="o-", ms=4, lw=1.6, capsize=2, color=color, label=label)
        ax.set_xscale("log"); ax.set_yscale("log")
        ax.set_xlabel("degree d", fontsize=15)
        ax.set_title(f"τ = {tau:g}")
        ax.legend(frameon=False, fontsize=15, loc="lower right")
    axes[0].set_ylabel("ρ(d) / maximum", fontsize=15)
    fig.tight_layout()
    fig.savefig(out / "localisation_rho_by_degree.png", dpi=200)

    # cumulative share with a linear x axis, each model at its own lambda*; legend gives the index G
    index_rows = read("concentration_index")
    fig, axes = plt.subplots(1, 2, figsize=(11, 5.2))
    for ax, tau in zip(axes, TAUS):
        for model, (color, label) in styles.items():
            s = sel(cum_rows, model, tau, "lambda_star")
            x = np.r_[0, [r["fraction_of_vertices"] for r in s]]; y = np.r_[0, [r["share"] for r in s]]
            ax.plot(x, y, "-", lw=1.8, color=color, label=label)
        ax.plot([0, 1], [0, 1], ":", color="#555555", lw=1, label="no preference")
        ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_aspect("equal")
        ax.set_xlabel("fraction of top-degree vertices", fontsize=15)
        ax.set_title(f"τ = {tau:g}")
        ax.legend(frameon=False, fontsize=15, loc="lower right")
    axes[0].set_ylabel("share of infected time", fontsize=15)
    fig.tight_layout()
    fig.savefig(out / "localisation_cum_share_linear.png", dpi=200)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        run_all()
    plot()
