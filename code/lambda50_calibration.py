"""
lambda_50 for SIS, SIRS (eta = 1) and SIRS (eta = 0.2) on the configuration model, n = 10^4.

lambda_50 is the rate at which half of the runs are still infected at T = 1000. Protocol:
the 5 standard graphs (seed [n, round(100 tau), g], as Ian's make_graphs), 40 runs per graph
(200 per lambda), each run started from 5 uniformly random infected vertices.
SIS is simulated as SIRS with eta = 10^6.

lambda_50 comes from a logistic fit of survival against log(lambda) (maximum likelihood on the
individual runs); the 90% interval is a bootstrap over the runs.

Usage: python lambda50_calibration.py  -> results/lambda50/scan.csv, lambda50.csv, survival_vs_lambda.png
Seeds: run r on graph g at lambda uses default_rng([7, round(100 tau), round(10 eta), round(10^4 lambda), g, r]).
"""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from numba import njit

from generate_cm import configuration_model
from simulate_sirs_cm import _simulate

n, t_max, n_graphs, runs_per_graph = 10_000, 1000.0, 5, 40
TAUS = [2.5, 3.3]
PROCESSES = {"SIS": 1e6, "SIRS eta=1": 1.0, "SIRS eta=0.2": 0.2}
# rough lambda_50 from Ian's scans; the grid is guess * 1.15^j, j = -4..4
GUESS = {("SIS", 2.5): 0.16, ("SIS", 3.3): 0.40,
         ("SIRS eta=1", 2.5): 0.18, ("SIRS eta=1", 3.3): 0.49,
         ("SIRS eta=0.2", 2.5): 0.23, ("SIRS eta=0.2", 3.3): 0.61}

simulate = njit(nogil=True)(_simulate.py_func)    # same simulator, released GIL so threads run in parallel
out = Path(__file__).resolve().parent.parent / "results" / "lambda50"


def make_graphs(tau):
    return [configuration_model(n, tau, seed=[n, round(100 * tau), g]) for g in range(n_graphs)]


def survival_runs(graphs, tau, lam, eta):
    """Alive at t_max (True/False) and alive at t_max/2 for every run."""
    def one_run(job):
        g, r = job
        G = graphs[g]
        rng = np.random.default_rng([7, round(100 * tau), round(10 * eta), round(1e4 * lam), g, r])
        initial = rng.choice(G.n, size=5, replace=False).astype(np.int64)
        t_end, died, _, _ = simulate(G.start, G.neighbors_flat, lam, eta, initial, t_max, t_max,
                                     int(rng.integers(2**31)))
        return not died, t_end > t_max / 2
    jobs = [(g, r) for g in range(n_graphs) for r in range(runs_per_graph)]
    with ThreadPoolExecutor(4) as pool:
        res = np.array(list(pool.map(one_run, jobs)))
    return res[:, 0], res[:, 1]


def fit_lambda50(log_lam, alive):
    """Logistic regression alive ~ a + b log(lambda) by Newton's method; returns lambda_50 = exp(-a/b)."""
    X = np.column_stack([np.ones_like(log_lam), log_lam])
    w = np.array([0.0, 1.0])
    for _ in range(100):
        p = 1 / (1 + np.exp(-X @ w))
        hessian = X.T @ (X * (p * (1 - p))[:, None]) + 1e-9 * np.eye(2)
        step = np.linalg.solve(hessian, X.T @ (alive - p))
        w += step
        if np.abs(step).max() < 1e-10:
            break
    return np.exp(-w[0] / w[1])


def main():
    out.mkdir(parents=True, exist_ok=True)
    scan_rows, fit_rows = [], []
    for tau in TAUS:
        graphs = make_graphs(tau)
        for name, eta in PROCESSES.items():
            lams = GUESS[(name, tau)] * 1.15 ** np.arange(-4, 5)
            log_lam, alive = [], []
            for lam in lams:
                a, a_half = survival_runs(graphs, tau, lam, eta)
                log_lam += [np.log(lam)] * len(a)
                alive += list(a)
                scan_rows.append((name, tau, lam, a.mean(), a_half.mean()))
                print(f"{name} tau={tau} lam={lam:.4f}: alive {a.mean():.3f} (at T/2 {a_half.mean():.3f})",
                      flush=True)
            log_lam, alive = np.array(log_lam), np.array(alive, dtype=float)
            lam50 = fit_lambda50(log_lam, alive)
            # bootstrap: resample runs within each lambda
            rng = np.random.default_rng(0)
            m = n_graphs * runs_per_graph
            boot = []
            for _ in range(500):
                idx = np.concatenate([k * m + rng.integers(m, size=m) for k in range(len(lams))])
                boot.append(fit_lambda50(log_lam[idx], alive[idx]))
            lo, hi = np.percentile(boot, [5, 95])
            fit_rows.append((name, tau, lam50, lo, hi))
            print(f"==> {name} tau={tau}: lambda_50 = {lam50:.4f} [{lo:.4f}, {hi:.4f}]", flush=True)

            with open(out / "scan.csv", "w") as f:
                f.write("process,tau,lambda,survival,survival_half\n")
                for r in scan_rows:
                    f.write(f"{r[0]},{r[1]},{r[2]:.5f},{r[3]:.4f},{r[4]:.4f}\n")
            with open(out / "lambda50.csv", "w") as f:
                f.write("process,tau,lambda50,lo90,hi90\n")
                for r in fit_rows:
                    f.write(f"{r[0]},{r[1]},{r[2]:.5f},{r[3]:.5f},{r[4]:.5f}\n")

    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.5), sharey=True)
    colors = {"SIS": "#2a78d6", "SIRS eta=1": "#eb6834", "SIRS eta=0.2": "#1baf7a"}
    for ax, tau in zip(axes, TAUS):
        for name in PROCESSES:
            rows = [r for r in scan_rows if r[0] == name and r[1] == tau]
            lam50 = [r[2] for r in fit_rows if r[0] == name and r[1] == tau][0]
            ax.plot([r[2] for r in rows], [r[3] for r in rows], "o-", color=colors[name],
                    label=f"{name}, λ50 = {lam50:.3f}")
        ax.axhline(0.5, color="grey", lw=0.8, ls=":")
        ax.set_xscale("log")
        ax.set_title(f"τ = {tau}")
        ax.set_xlabel("λ")
        ax.legend(fontsize=8)
    axes[0].set_ylabel("fraction of runs alive at T = 1000")
    fig.tight_layout()
    fig.savefig(out / "survival_vs_lambda.png", dpi=200)


if __name__ == "__main__":
    main()
