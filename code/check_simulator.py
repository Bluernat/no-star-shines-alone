"""
Check the simulators against exact mean extinction times on small graphs.

On a graph with a few vertices the SIRS (or SIS) process is a Markov chain on {S, I, R}^n.
Its mean extinction time m solves the linear equations

    q(x) m(x) - sum_y q(x, y) m(y) = 1   for every state x with an infected vertex,
    m(x) = 0                             when nobody is infected,

where q(x, y) is the rate from x to y and q(x) the total rate out of x. We compare the
simulated mean (20000 runs) with this exact value; the difference should be within about
two standard errors.

Checked:
1. simulate_sirs_cm.py (one rate lambda on every edge), SIRS on a star with 3 leaves;
2. the same simulator with eta = 10^6, against the exact SIS chain (SIS in Experiment 4), and
   simulate_sis_cm.py, the SIS simulator without recovered state (SIS in Experiments 1 and 2);
3. the simulator with a rate per edge used in the notebooks (product penalty), on a path with
   two different rates. Its code is read from kaggle_extinction_times.ipynb, so the check
   runs exactly the function used there.

Usage: python check_simulator.py
"""
import itertools
import json
from pathlib import Path

import numpy as np
from numba import njit

from graph_format import Graph
from simulate_sirs_cm import simulate_sirs
from simulate_sis_cm import simulate_sis

S, I, R = 0, 1, 2
RUNS = 20000


def exact_mean_extinction_time(n, edge_rates, eta, initial_infected, sis=False):
    # edge_rates = {(u, v): rate}. For SIS an infected vertex becomes susceptible when it heals.
    states = list(itertools.product([S, I, R], repeat=n))
    index = {state: i for i, state in enumerate(states)}
    A = np.zeros((len(states), len(states)))
    b = np.zeros(len(states))
    for state in states:
        i = index[state]
        if I not in state:
            A[i, i] = 1.0
            continue
        b[i] = 1.0
        for v in range(n):
            if state[v] == I:
                moves = [(S if sis else R, 1.0)]
            elif state[v] == R:
                moves = [(S, eta)]
            else:
                rate = sum(r for (a, c), r in edge_rates.items() if v in (a, c) and state[a + c - v] == I)
                moves = [(I, rate)]
            for new, rate in moves:
                if rate > 0:
                    A[i, i] += rate
                    A[i, index[state[:v] + (new,) + state[v + 1:]]] -= rate
    start = tuple(I if v in initial_infected else S for v in range(n))
    return np.linalg.solve(A, b)[index[start]]


def compare(name, times, exact):
    mean = np.mean(times)
    se = np.std(times) / np.sqrt(len(times))
    print(f"{name}: simulated {mean:.4f} +- {se:.4f}, exact {exact:.4f}, "
          f"difference {abs(mean - exact) / se:.1f} standard errors")
    assert abs(mean - exact) < 4 * se


# 1. SIRS on a star with 3 leaves, root (vertex 0) infected
lam, eta = 1.0, 1.0
star_edges = [(0, 1), (0, 2), (0, 3)]
star = Graph(4, star_edges)
times = [simulate_sirs(star, lam, eta, [0], 1e9, record_dt=1e9, seed=s)[0] for s in range(RUNS)]
compare("SIRS on a star", times, exact_mean_extinction_time(4, {e: lam for e in star_edges}, eta, [0]))

# 2. SIS = SIRS with eta = 10^6, same star
times = [simulate_sirs(star, lam, 1e6, [0], 1e9, record_dt=1e9, seed=s)[0] for s in range(RUNS)]
compare("SIS on a star (eta = 10^6)", times,
        exact_mean_extinction_time(4, {e: lam for e in star_edges}, 1.0, [0], sis=True))
times = [simulate_sis(star, lam, [0], 1e9, record_dt=1e9, seed=s)[0] for s in range(RUNS)]
compare("SIS on a star (simulate_sis_cm)", times,
        exact_mean_extinction_time(4, {e: lam for e in star_edges}, 1.0, [0], sis=True))

# 3. simulator with a rate per edge: path 0 - 1 - 2 with rates 0.3 and 2.0, vertex 1 infected
notebook = json.loads((Path(__file__).parent / "kaggle_extinction_times.ipynb").read_text())
cell = next(c for c in notebook["cells"] if "def simulate(" in "".join(c["source"]))
namespace = {"np": np, "njit": njit}
exec("".join(cell["source"]), namespace)
simulate_per_edge = namespace["simulate"]

path_rates = {(0, 1): 0.3, (1, 2): 2.0}
path = Graph(3, list(path_rates))
source = np.repeat(np.arange(3), path.degrees())
rate = np.array([path_rates[min(u, v), max(u, v)] for u, v in zip(source, path.neighbors_flat)])
times = [simulate_per_edge(path.start, path.neighbors_flat, rate, eta, np.array([1]), 1e9, s)[0]
         for s in range(RUNS)]
compare("SIRS on a path, two rates", times, exact_mean_extinction_time(3, path_rates, eta, [1]))

print("all checks passed")
