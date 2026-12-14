import numpy as np


class Graph:
    """
    Undirected graph with vertices 0, 1, ..., n-1.

    The neighbours of all vertices are stored one after another in a single
    array `neighbors_flat`. The neighbours of vertex i are the entries
    start[i], ..., start[i+1]-1 of that array.
    """

    def __init__(self, n, edges):
        """n = number of vertices, edges = list/array of pairs (u, v)."""
        edges = np.asarray(edges, dtype=np.int64).reshape(-1, 2)
        self.n = n

        # Each edge {u, v} is stored in both directions: u -> v and v -> u.
        source = np.concatenate([edges[:, 0], edges[:, 1]])
        target = np.concatenate([edges[:, 1], edges[:, 0]])

        # Sort by source vertex, so all neighbours of a vertex are together.
        order = np.argsort(source, kind="stable")
        self.neighbors_flat = target[order]

        # start[i] = where the neighbours of vertex i begin.
        self.start = np.zeros(n + 1, dtype=np.int64)
        self.start[1:] = np.cumsum(np.bincount(source, minlength=n))

    def degree(self, i):
        return self.start[i + 1] - self.start[i]

    def degrees(self):
        return np.diff(self.start)

    def neighbors(self, i):
        return self.neighbors_flat[self.start[i]:self.start[i + 1]]

    def number_of_edges(self):
        return len(self.neighbors_flat) // 2


"""
(0,1)  (0,2)  (1,2)  (2,3)

vertex 0: [1, 2]
vertex 1: [0, 2]
vertex 2: [0, 1, 3]
vertex 3: [2]


neighbors_flat = [1, 2,   0, 2,   0, 1, 3,   2]
                  └v0┘    └v1┘    └──v2──┘   └v3┘

start          = [0, 2, 4, 7, 8]

"""