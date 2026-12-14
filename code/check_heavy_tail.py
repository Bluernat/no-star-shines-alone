"""
Check that our configuration model really is a heavy-tailed (power-law) network.

We test three things on the generated graphs (degrees AFTER removing
self-loops and repeated edges, i.e. the graph we actually simulate on):

1. Degree distribution. Formula (4) gives P(D >= k) = (k-2)^-(tau-1), so on
   a log-log plot the empirical P(D >= k) must be a straight line with
   slope -(tau-1). We plot it against this exact formula.

2. Tail exponent. We estimate tau - 1 from the data with the Hill estimator
   (the standard estimator for power-law tails) and compare with the true
   value.

3. Largest degree and second moment. For a power law the largest degree
   grows like n^(1/(tau-1)). For tau < 3 the mean degree stays fixed but
   the average of D^2 keeps growing with n (infinite variance): that is
   what "heavy-tailed" means. For tau > 3 it settles to a constant.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from generate_cm import configuration_model

taus = [2.3, 2.5, 2.7, 3.5]
results = Path(__file__).parent.parent / "results"


def hill_estimate(degrees, top_fraction=0.01):
    """Hill estimator of tau - 1 from the largest top_fraction of the degrees."""
    x = np.sort(degrees - 2)[::-1].astype(float)     # D - 2 has P(D-2 >= j) = j^-(tau-1)
    k = int(len(x) * top_fraction)
    return k / np.sum(np.log(x[:k] / x[k]))


# ---------------------------------------------------------------- tests 1 and 2
n = 1_000_000
plt.figure(figsize=(8, 6))
print(f"Tail exponent (n = {n:,}):")
for tau in taus:
    G = configuration_model(n, tau, seed=1)
    degrees = G.degrees()

    k = np.unique(degrees)
    ccdf = np.array([np.mean(degrees >= value) for value in k])   # P(D >= k)
    line, = plt.plot(k, ccdf, "o", markersize=4, label=f"τ = {tau}")
    k_theory = k[k >= 3]
    plt.plot(k_theory, (k_theory - 2.0) ** (-(tau - 1)), "--", color=line.get_color(), linewidth=2)

    print(f"  tau = {tau}:  true tau-1 = {tau - 1:.2f},  Hill estimate = {hill_estimate(degrees):.2f}")

plt.xscale("log")
plt.yscale("log")
plt.xlabel("degree k", fontsize=18)
plt.ylabel("P(D ≥ k)", fontsize=18)
plt.title(f"Degree distribution (n = {n:,}); dashed = theory", fontsize=17)
plt.legend(fontsize=15)
plt.tick_params(labelsize=14)
plt.tight_layout()
plt.savefig(results / "check_degree_distribution.png", dpi=200)
plt.show()

# ---------------------------------------------------------------- test 3
sizes = [10_000, 30_000, 100_000, 300_000, 1_000_000]
seeds = range(10)

# A single graph can have one enormous hub, so we take the median over graphs.
print("\nLargest degree and average of D^2 (median over 10 graphs):")
plt.figure(figsize=(8, 6))
for tau in taus:
    d_max, second_moment = [], []
    for n in sizes:
        graphs = [configuration_model(n, tau, seed=s).degrees() for s in seeds]
        d_max.append(np.median([d.max() for d in graphs]))
        second_moment.append(np.median([np.mean(d.astype(float) ** 2) for d in graphs]))
        print(f"  tau = {tau}, n = {n:>9,}:  d_max = {d_max[-1]:9.0f}"
              f"  (n^(1/(tau-1)) = {n ** (1 / (tau - 1)):9.0f}),  mean of D^2 = {second_moment[-1]:9.1f}")

    line, = plt.plot(sizes, d_max, "o", markersize=9, label=f"τ = {tau}")
    plt.plot(sizes, np.array(sizes, dtype=float) ** (1 / (tau - 1)), "--", color=line.get_color(), linewidth=2)

plt.xscale("log")
plt.yscale("log")
plt.xlabel("number of vertices n", fontsize=18)
plt.ylabel("largest degree (median over graphs)", fontsize=17)
plt.title("Largest degree vs n; dashed = n^(1/(τ-1))", fontsize=17)
plt.legend(fontsize=15)
plt.tick_params(labelsize=14)
plt.tight_layout()
plt.savefig(results / "check_max_degree.png", dpi=200)
plt.show()
