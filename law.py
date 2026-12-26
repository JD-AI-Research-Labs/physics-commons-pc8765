"""Reference specification for PC-8765. Running the file only runs small checks.

atom_masses(k) is finite but the generic box sum is prohibitively expensive.
The shortcut for early steps is a proved failure of the first comparison.
"""
from fractions import Fraction as Q
from heapq import heappop, heappush
from itertools import product
from math import comb, isqrt

ETA = Q(1, 2**256)
TARGET = Q(63, 32)
SPLITS = (Q(0), Q(1, 2), Q(1))


def amplitudes(k):
    a = Q(1, 2**(k+5))
    return a, 1-a


def radius(n):
    j = (20*n-1).bit_length()
    return Q(isqrt(256*n*j-1)+1, n)


def add_pair(law, amplitude, weight):
    if weight:
        for t in (2-amplitude, 2+amplitude):
            law[t] = law.get(t, Q(0)) + weight/2


def background(k):
    law = {}
    for i in range(1, k+1):
        for a in amplitudes(i):
            add_pair(law, a, ETA/2**(i+1))
    for a in (Q(0), Q(1)):
        add_pair(law, a, ETA/2**(k+1))
    return law


def crossing(edges, labels, start, end):
    adj = {}
    for (a, b), t in zip(edges, labels):
        adj.setdefault(a, []).append((b, t))
        adj.setdefault(b, []).append((a, t))
    costs = {start: Q(0)}
    queue = [(Q(0), start)]
    while queue:
        cost, a = heappop(queue)
        if a == end:
            return cost
        if costs[a] != cost:
            continue
        for b, t in adj[a]:
            if b not in costs or cost+t < costs[b]:
                costs[b] = cost+t
                heappush(queue, (cost+t, b))
    raise ValueError("the terminals are disconnected")


def average(edges, start, end, law):
    assert sum(law.values()) == 1
    value = Q(0)
    for labels in product(law, repeat=len(edges)):
        prob = Q(1)
        for t in labels:
            prob *= law[t]
        value += prob * crossing(edges, labels, start, end)
    return value


def upper(n, law):
    points = range(-6*n, 6*n+1)
    edges = [((x, y), (x+dx, y+dy))
             for x in points for y in points for dx, dy in [(1, 0), (0, 1)]
             if x+dx in points and y+dy in points]
    return average(edges, (0, 0), (2*n, 0), law)/(2*n)


def increment(k, previous, remaining):
    n = k+1
    error = Q(3, 2**(k+6))
    # Every candidate has mean two. The straight path gives U_n <= 2.
    if 2-radius(n)-error <= TARGET:
        return {}, remaining
    base = background(k)
    for t, mass in previous.items():
        base[t] = base.get(t, Q(0)) + mass
    a, b = amplitudes(k)
    for x in SPLITS:
        extra = {}
        add_pair(extra, a, remaining*(1-x)/2)
        add_pair(extra, b, remaining*x/2)
        estimates = []
        for j in (0, 1):
            law = base.copy()
            for t, mass in extra.items():
                law[t] += mass
            add_pair(law, Q(j), remaining/2)
            estimates.append(upper(n, law))
        if (estimates[0]-radius(n)-error > TARGET
                and estimates[1]+error < TARGET):
            return extra, remaining/2
    return {}, remaining


def atom_masses(k):
    """Return {time: exact probability} for the four atoms of index k."""
    if type(k) is not int or k < 1:
        raise ValueError("index must be a positive integer")
    previous, remaining = {}, 1-ETA
    for i in range(1, k+1):
        extra, remaining = increment(i, previous, remaining)
        previous.update(extra)  # distinct steps have disjoint support
    return {2+sign*a: ETA/2**(k+2)+previous.get(2+sign*a, Q(0))
            for a in amplitudes(k) for sign in (-1, 1)}


def checks():
    # Exhaust both path costs, using the same routine as the box sum.
    straight = [(i, 0) for i in range(6)]
    other = [(0, 0)] + [(i, 1) for i in range(6)] + [(5, 0)]
    edges = [e for path in (straight, other) for e in zip(path, path[1:])]
    p = {}
    add_pair(p, Q(1), Q(1))
    saved = 2-average(edges, (0, 0), (5, 0), p)/5
    formula = Q(sum(comb(12, j)*max(0, 2*j-16) for j in range(13)), 5*2**12)
    assert saved == formula and (1-ETA)**12*saved > 2-TARGET
    print("detour saving per step at amplitude 1", saved)
    assert 8**64 * ETA < 1 and 2-Q(1, 64) > TARGET
    for k in (1, 2, 8, 24):
        masses = atom_masses(k)
        assert len(masses) == 4 and set(masses.values()) == {ETA/2**(k+2)}
        bg = background(k)
        assert sum(bg.values()) == ETA
        assert sum(t*w for t, w in bg.items()) == 2*ETA
        print("index", k, "4 masses each equal to 2^", -(258+k))
    assert upper(2, {Q(2): Q(1)}) == 2
    print("constant-law full box, n=2, U_n=2")
    for n in (2, 21, 10000000):
        u = n*radius(n)
        assert (u-1)**2 < 256*n*(20*n-1).bit_length() <= u**2
    print("integer rounding verified")


if __name__ == "__main__":
    checks()
