import numpy as np

from graph_format import Graph


def sample_degrees(n, tau, rng):
    """
    Degrees from formula (4) of the project sheet:
        d_i = 2 + floor(U_i^(-1/(tau-1))),  U_i uniform on (0, 1].
    Every degree is at least 3 and P(D >= 2 + k) = k^(-(tau-1)).
    """
    u = 1.0 - rng.random(n)          # uniform on (0, 1], avoids dividing by 0
    degrees = 2 + np.floor(u ** (-1.0 / (tau - 1.0))).astype(np.int64)

    # The number of half-edges must be even to pair them all.
    if degrees.sum() % 2 == 1:
        degrees[rng.integers(n)] += 1
    return degrees


def configuration_model(n, tau, seed=None):
    """
    Erased configuration model with power-law degrees.

    1. sample the degrees d_1, ..., d_n
    2. give vertex i exactly d_i half-edges and pair all half-edges
       uniformly at random (shuffle the list and take consecutive pairs)
    3. remove self-loops and keep only one copy of repeated edges
    """
    rng = np.random.default_rng(seed)
    degrees = sample_degrees(n, tau, rng)

    # Step 2: random pairing of the half-edges.
    half_edges = np.repeat(np.arange(n), degrees)
    rng.shuffle(half_edges)
    edges = half_edges.reshape(-1, 2)

    # Step 3: remove self-loops ...
    edges = edges[edges[:, 0] != edges[:, 1]]
    # ... and repeated edges. Write each edge as (smaller, larger) and encode
    # it as one number u * n + v, so that repeated edges are equal numbers.
    edges = np.sort(edges, axis=1)
    codes = np.unique(edges[:, 0] * n + edges[:, 1])
    edges = np.column_stack([codes // n, codes % n])

    return Graph(n, edges)


if __name__ == "__main__":
    G = configuration_model(n=10_000, tau=2.5, seed=2)
    print("vertices:", G.n)
    print("edges:", G.number_of_edges())
    print("minimum degree:", G.degrees().min())
    print("maximum degree:", G.degrees().max())
