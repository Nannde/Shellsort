"""A complete all-N fixed Shellsort word built from certified (5,11)-tiles.

This module writes nothing and imports no registered implementation.
Only fixed-size macro certificate generation is separate in its driver.
"""
from fractions import Fraction as F
from itertools import product

ANCHORS = (5, 11)
MACRO = (4, 1)
MOVE_PRICE = F(31, 11)


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for first in range(total+1):
        for rest in compositions(total-first, parts-1):
            yield (first,)+rest


def queue_counts(z):
    """525's exact queue/held-prefix bijection, specialized to q5,r11."""
    if len(z) != 5 or sum(z) != 11 or min(z) < 0:
        raise ValueError('five nonnegative queue counts of sum11 required')
    a = [0]
    accumulated = 0
    for j in range(1,5):
        accumulated += z[j]
        a.append(2*j-accumulated)
    least = min(a)
    return tuple(v-least for v in a)


def marker_fee(a, residue):
    """Actual whole (4,1) fee of one smaller endpoint, no stage maxima."""
    low = {r+5*j for r in range(5) for j in range(a[r])}
    marker = residue+5*a[residue]
    fee = 0
    for gap in MACRO:
        fee += marker//gap-sum(u < marker and (marker-u)%gap == 0 for u in low)
        counts = [sum(u%gap == r for u in low) for r in range(gap)]
        marker = marker%gap+gap*counts[marker%gap]
        low = {r+gap*j for r in range(gap) for j in range(counts[r])}
        assert marker not in low
    return fee


def fixed_graph():
    queues = tuple(compositions(11,5))
    states = tuple(queue_counts(z) for z in queues)
    assert len(set(states)) == len(states) == 1365
    index = {z:u for u,z in enumerate(queues)}
    edges = []
    for u,z in enumerate(queues):
        a = states[u]
        for r in range(5):
            if not z[r]:
                continue
            new = list(z)
            new[r] -= 1
            new[(r+1)%5] += 1
            v = index[tuple(new)]
            raw = tuple(a[j]+int(j == r) for j in range(5))
            assert states[v] == tuple(t-min(raw) for t in raw)
            edges.append((u,v,r,marker_fee(a,r)))
    assert len(edges) == 5005
    return states, tuple(edges)


def make_fixed_dual():
    """Find and then check a fixed rational all-edge proof; no Karp oracle."""
    states, edges = fixed_graph()
    H = [0]*len(states)
    for iteration in range(len(states)):
        nxt = H.copy()
        for u,v,r,w in edges:
            nxt[v] = max(nxt[v], H[u]+11*w-31)
        if nxt == H:
            break
        H = nxt
    else:
        raise AssertionError('claimed price has no finite dual')
    assert all(11*w <= 31+H[v]-H[u] for u,v,r,w in edges)
    adj = [[] for _ in states]
    for ei,(u,v,r,w) in enumerate(edges):
        if 11*w == 31+H[v]-H[u]:
            adj[u].append((v,ei))
    color = [0]*len(states)
    parent = [None]*len(states)
    cycle = None
    for root in range(len(states)):
        if color[root]:
            continue
        color[root] = 1
        stack = [(root,0)]
        while stack and cycle is None:
            u,k = stack[-1]
            if k == len(adj[u]):
                color[u] = 2
                stack.pop()
                continue
            stack[-1] = (u,k+1)
            v,ei = adj[u][k]
            if not color[v]:
                color[v] = 1
                parent[v] = (u,ei)
                stack.append((v,0))
            elif color[v] == 1:
                path = []
                at = u
                while at != v:
                    prev,edge = parent[at]
                    path.append(edge)
                    at = prev
                cycle = tuple(reversed(path))+(ei,)
        if cycle is not None:
            break
    assert cycle is not None
    assert 11*sum(edges[ei][3] for ei in cycle) == 31*len(cycle)
    return dict(pair=ANCHORS,macro=MACRO,price_numerator=31,price_denominator=11,
                states=states,edges=edges,potential_scaled=tuple(H),
                tight_cycle=cycle,iterations=iteration+1,
                scope='fixed complete all-edge certificate; arbitrary-N ordinary upper '
                      'uses the proved rank-separated replica argument')


def coarse_scales(n, *, max_cells=1000000):
    if type(n) is not int or n < 1:
        raise ValueError('positive integer original length required')
    values = []
    five = 1
    while five < n:
        value = five
        while value < n:
            if len(values) >= max_cells:
                return None
            values.append(value)
            value *= 11
        five *= 5
    return tuple(sorted(values,reverse=True))


def fixed_sorter(n, *, max_cells=1000000):
    scales = coarse_scales(n,max_cells=max_cells)
    if scales is None:
        return dict(status='UNKNOWN',word=None,bound=None,reason='coarse cell budget')
    word = tuple(g*H for H in scales for g in MACRO if g*H < n)
    scans = sum(n-gap for gap in word)
    W = MOVE_PRICE*n*len(scales)
    return dict(status='PROVED_ALL_INPUT_FIXED_SORTER',n=n,word=word,
                scales=scales,cells=len(scales),passes=len(word),
                moves_upper=W,scans=scans,comparisons_upper=W+scans,
                total_upper=2*W+2*scans,
                total_definition='W+C+Bscan',
                scope='one complete fixed word on the original arbitrary input; '
                      'all acquisition, actual moves/comparisons/scans included')


def literal_word(x,word):
    x = list(x)
    W = C = B = 0
    rows = []
    for gap in word:
        w = c = b = 0
        for i in range(gap,len(x)):
            b += 1
            key,j = x[i],i
            while j >= gap:
                c += 1
                if x[j-gap] < key:
                    break
                x[j] = x[j-gap]
                j -= gap
                w += 1
            x[j] = key
        W += w; C += c; B += b
        rows.append((gap,w,c,b))
    return dict(output=tuple(x),moves=W,comparisons=C,scans=B,
                total=W+C+B,rows=tuple(rows))
