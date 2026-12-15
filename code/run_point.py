"""
Standard run of Part 3(b), item 1: one parameter point (n, tau, lambda, eta).

Protocol
    - 5 configuration-model graphs per (n, tau), 20 runs on each graph
      (100 runs per point).
    - Each run starts from 5 distinct uniformly random infected vertices,
      all other vertices susceptible. New starting vertices for every run.
    - A run is stopped at extinction (I = 0) or at time t_max.
    - Survival probability = fraction of runs still alive at t_max.
    - Prevalence = average of I(t)/n over t in [t_max/2, t_max], computed only
      for runs alive at t_max, then averaged over those runs.
    - Check on t_max: we also return the survival fraction at t_max/2. If it
      differs from the survival at t_max by more than one standard error,
      t_max is too short.

Seeds
    - graph g of (n, tau) uses seed [n, round(100 * tau), g]
    - run r on graph g uses seed [seed, g, r] (starting vertices and
      simulation), so a point can be reproduced exactly.
"""

import numpy as np

from generate_cm import configuration_model
from simulate_sirs_cm import simulate_sirs


def make_graphs(n, tau, n_graphs=5):
    """The n_graphs configuration-model graphs used for every point with this (n, tau)."""
    return [configuration_model(n, tau, seed=[n, round(100 * tau), g])
            for g in range(n_graphs)]


def run_point(graphs, lam, eta, t_max, runs_per_graph=20, n_initial=5,
              seed=0, record_dt=1.0):
    """
    Run SIRS runs_per_graph times on each graph and summarise.

    Returns a dictionary with
        survival        fraction of runs alive at t_max
        survival_se     its standard error sqrt(p(1-p)/runs)
        survival_half   fraction of runs alive at t_max/2 (check on t_max)
        prevalence      mean prevalence of the surviving runs (nan if none survive)
        prevalence_runs prevalence of each surviving run
        t_end           extinction time of each run (= t_max if alive)
        died            True/False for each run
        graph_index     which graph each run used
    """
    t_end, died, graph_index, prevalence_runs = [], [], [], []

    for g, G in enumerate(graphs):
        for r in range(runs_per_graph):
            rng = np.random.default_rng([seed, g, r])
            initial = rng.choice(G.n, size=n_initial, replace=False)
            sim_seed = int(rng.integers(2**31))

            t, d, I_record, _ = simulate_sirs(G, lam, eta, initial, t_max,
                                              record_dt=record_dt, seed=sim_seed)
            t_end.append(t)
            died.append(d)
            graph_index.append(g)

            if not d:
                times = np.arange(len(I_record)) * record_dt
                second_half = times >= t_max / 2
                prevalence_runs.append(I_record[second_half].mean() / G.n)

    t_end = np.array(t_end)
    died = np.array(died)
    runs = len(t_end)

    survival = np.mean(~died)
    return {
        "survival": survival,
        "survival_se": np.sqrt(survival * (1 - survival) / runs),
        "survival_half": np.mean(t_end > t_max / 2),
        "prevalence": np.mean(prevalence_runs) if prevalence_runs else np.nan,
        "prevalence_runs": np.array(prevalence_runs),
        "t_end": t_end,
        "died": died,
        "graph_index": np.array(graph_index),
    }


if __name__ == "__main__":
    import time

    graphs = make_graphs(n=10_000, tau=2.5)
    print("d_max of the 5 graphs:", [int(G.degrees().max()) for G in graphs])

    for lam in [0.05, 0.2, 1.0]:
        t0 = time.time()
        res = run_point(graphs, lam=lam, eta=1.0, t_max=200.0)
        print(f"lambda = {lam}: survival = {res['survival']:.2f} +- {res['survival_se']:.2f}, "
              f"survival at t_max/2 = {res['survival_half']:.2f}, "
              f"prevalence = {res['prevalence']:.4f}  ({time.time() - t0:.1f} s)")
