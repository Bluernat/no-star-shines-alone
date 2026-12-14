import numpy as np
from numba import njit

S, I, R = 0, 1, 2


@njit(cache=True)
def _simulate(start, neighbors_flat, lam, eta, initial_infected, t_max, record_dt, seed):
    """
    Exact continuous-time SIRS on any graph (Gillespie algorithm with thinning).

    Events and their total rates:
        healing         I -> R      rate 1 * (number infected)
        losing immunity R -> S      rate eta * (number recovered)
        infection try               rate lam * (number of half-edges of infected vertices)
    An infection try picks a random half-edge of an infected vertex; the
    vertex at its other end becomes infected only if it is susceptible.
    So every infected-susceptible edge fires at rate lam, without ever
    counting those edges.
    """
    np.random.seed(seed)
    n = len(start) - 1
    state = np.zeros(n, dtype=np.int64)

    # Lists we need to pick uniformly from, with the position of each element
    # so that removing is O(1) (move the last element into the gap).
    infected = np.empty(n, dtype=np.int64);  pos_inf = np.full(n, -1, dtype=np.int64)
    recovered = np.empty(n, dtype=np.int64); pos_rec = np.full(n, -1, dtype=np.int64)
    n_inf = 0
    n_rec = 0

    # Half-edges of infected vertices (a half-edge = a position in neighbors_flat).
    half_edges = np.empty(len(neighbors_flat), dtype=np.int64)
    pos_he = np.full(len(neighbors_flat), -1, dtype=np.int64)
    n_he = 0

    # Total time each vertex spends infected (infected_since = when it last got infected).
    time_infected = np.zeros(n)
    infected_since = np.zeros(n)

    # Number infected recorded at times 0, record_dt, 2*record_dt, ...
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
        total_rate = n_inf + lam * n_he + eta * n_rec
        t += np.random.exponential(1.0 / total_rate)
        if t >= t_max:
            break
        while next_record * record_dt <= t:          # write records up to time t
            I_record[next_record] = n_inf
            next_record += 1

        x = np.random.random() * total_rate

        if x < n_inf:
            # Healing: a uniformly random infected vertex becomes recovered.
            v = infected[np.random.randint(n_inf)]
            state[v] = R
            time_infected[v] += t - infected_since[v]
            last = infected[n_inf - 1]; infected[pos_inf[v]] = last; pos_inf[last] = pos_inf[v]; n_inf -= 1
            recovered[n_rec] = v; pos_rec[v] = n_rec; n_rec += 1
            for p in range(start[v], start[v + 1]):   # remove its half-edges
                k = pos_he[p]
                last_p = half_edges[n_he - 1]; half_edges[k] = last_p; pos_he[last_p] = k
                pos_he[p] = -1; n_he -= 1

        elif x < n_inf + eta * n_rec:
            # Losing immunity: a uniformly random recovered vertex becomes susceptible.
            v = recovered[np.random.randint(n_rec)]
            state[v] = S
            last = recovered[n_rec - 1]; recovered[pos_rec[v]] = last; pos_rec[last] = pos_rec[v]; n_rec -= 1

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
    for k in range(n_inf):                           # vertices still infected at the end
        v = infected[k]
        time_infected[v] += t_end - infected_since[v]
    while next_record < n_records and next_record * record_dt <= t_end:
        I_record[next_record] = n_inf
        next_record += 1
    return t_end, died, I_record, time_infected


def simulate_sirs(G, lam, eta, initial_infected, t_max, record_dt=1.0, seed=0):
    """
    Run SIRS on a Graph (from graph_format.py) until the infection dies or t_max.

    Returns
        t_end     extinction time (= t_max if still alive, i.e. censored)
        died      True if the infection died out before t_max
        I_record  number of infected at times 0, record_dt, 2*record_dt, ...
        time_infected  total time each vertex was infected during the run
    """
    initial_infected = np.asarray(initial_infected, dtype=np.int64)
    return _simulate(G.start, G.neighbors_flat, lam, eta, initial_infected,
                     t_max, record_dt, seed)


if __name__ == "__main__":
    import time
    from generate_cm import configuration_model

    G = configuration_model(n=100_000, tau=2.5, seed=1)
    hub = int(np.argmax(G.degrees()))

    t0 = time.time()
    t_end, died, I_record, time_infected = simulate_sirs(G, lam=0.2, eta=1.0, initial_infected=[hub],
                                          t_max=100.0, seed=1)
    print(f"died: {died}, t_end: {t_end:.2f}, infected at the end: {I_record[-1]}")
    print(f"time: {time.time() - t0:.1f} s (includes compiling the first time)")
