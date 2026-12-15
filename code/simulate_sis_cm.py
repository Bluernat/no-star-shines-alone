import numpy as np
from numba import njit

S, I = 0, 1


@njit(cache=True)
def _simulate(start, neighbors_flat, lam, initial_infected, t_max, record_dt, seed):
    """
    Exact continuous-time SIS on any graph (Gillespie algorithm with thinning).

    Same algorithm as simulate_sirs_cm._simulate with the recovered state removed:
        healing         I -> S      rate 1 * (number infected)
        infection try               rate lam * (number of half-edges of infected vertices)
    An infection try picks a random half-edge of an infected vertex; the
    vertex at its other end becomes infected only if it is susceptible.
    So every infected-susceptible edge fires at rate lam.
    """
    np.random.seed(seed)
    n = len(start) - 1
    state = np.zeros(n, dtype=np.int64)

    infected = np.empty(n, dtype=np.int64);  pos_inf = np.full(n, -1, dtype=np.int64)
    n_inf = 0

    half_edges = np.empty(len(neighbors_flat), dtype=np.int64)
    pos_he = np.full(len(neighbors_flat), -1, dtype=np.int64)
    n_he = 0

    time_infected = np.zeros(n)
    infected_since = np.zeros(n)

    n_records = int(t_max / record_dt) + 1
    I_record = np.zeros(n_records, dtype=np.int64)
    next_record = 0

    for v in initial_infected:
        if state[v] == I:
            continue
        state[v] = I
        infected[n_inf] = v; pos_inf[v] = n_inf; n_inf += 1
        for p in range(start[v], start[v + 1]):
            half_edges[n_he] = p; pos_he[p] = n_he; n_he += 1

    t = 0.0
    while n_inf > 0:
        total_rate = n_inf + lam * n_he
        t += np.random.exponential(1.0 / total_rate)
        if t >= t_max:
            break
        while next_record * record_dt <= t:
            I_record[next_record] = n_inf
            next_record += 1

        x = np.random.random() * total_rate

        if x < n_inf:
            # Healing: a uniformly random infected vertex becomes susceptible again.
            v = infected[np.random.randint(n_inf)]
            state[v] = S
            time_infected[v] += t - infected_since[v]
            last = infected[n_inf - 1]; infected[pos_inf[v]] = last; pos_inf[last] = pos_inf[v]; n_inf -= 1
            for p in range(start[v], start[v + 1]):
                k = pos_he[p]
                last_p = half_edges[n_he - 1]; half_edges[k] = last_p; pos_he[last_p] = k
                pos_he[p] = -1; n_he -= 1
        else:
            # Infection try along a uniformly random half-edge of an infected vertex.
            v = neighbors_flat[half_edges[np.random.randint(n_he)]]
            if state[v] == S:
                state[v] = I
                infected_since[v] = t
                infected[n_inf] = v; pos_inf[v] = n_inf; n_inf += 1
                for p in range(start[v], start[v + 1]):
                    half_edges[n_he] = p; pos_he[p] = n_he; n_he += 1

    died = n_inf == 0
    t_end = t if died else t_max
    for k in range(n_inf):
        v = infected[k]
        time_infected[v] += t_end - infected_since[v]
    while next_record < n_records and next_record * record_dt <= t_end:
        I_record[next_record] = n_inf
        next_record += 1
    return t_end, died, I_record, time_infected


def simulate_sis(G, lam, initial_infected, t_max, record_dt=1.0, seed=0):
    """
    Run SIS on a Graph (from graph_format.py) until the infection dies or t_max.
    Returns (t_end, died, I_record, time_infected) as simulate_sirs_cm.simulate_sirs.
    """
    initial_infected = np.asarray(initial_infected, dtype=np.int64)
    return _simulate(G.start, G.neighbors_flat, lam, initial_infected, t_max, record_dt, seed)
