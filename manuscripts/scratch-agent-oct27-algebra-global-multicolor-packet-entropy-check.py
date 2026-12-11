"""Fresh actual multicolor row audit, independent from the old FP checker."""
from itertools import permutations
from math import gcd
from pathlib import Path
from random import Random
import json


def held(a,g):
    return all(a[i] < a[i+g] for i in range(max(0,len(a)-g)))


def insertion(a,g):
    w = c = 0
    events = []
    for i in range(g,len(a)):
        j = i
        while j >= g:
            c += 1
            if a[j-g] < a[j]:
                break
            events.append(tuple(sorted((a[j-g],a[j]))))
            a[j-g],a[j] = a[j],a[j-g]
            w += 1
            j -= g
    return w,c,max(0,len(a)-g),events


def graph(a,g):
    n = len(a)
    edges = [(a[i],a[j]) for i in range(n) for j in range(i+g,n,g)
             if a[i]>a[j]]
    neighbors = [set() for _ in range(n)]
    for x,y in edges:
        neighbors[x].add(y)
        neighbors[y].add(x)
    components = []
    pending = set(range(n))
    while pending:
        root = pending.pop()
        component = {root}
        queue = [root]
        while queue:
            x = queue.pop()
            for y in neighbors[x]-component:
                component.add(y)
                pending.remove(y)
                queue.append(y)
        components.append(component)
    return edges,neighbors,components


def audit(source,H,t,R,counts,rng):
    B = 1 << t
    assert R >= 2
    a = list(source)
    n = len(a)
    oldH = R*H
    oldgaps = [oldH]
    d = 1
    while d < oldH:
        oldgaps.append(oldH+d)
        d *= B
    # The actual old row and current anchor are fully executed and recorded.
    for g in oldgaps+[H]:
        w,c,s,events = insertion(a,g)
        counts['paid_prefix_moves'] += w
        counts['paid_prefix_comparisons'] += c
        counts['paid_prefix_scans'] += s
    originpos = [0]*n
    for i,key in enumerate(a):
        originpos[key] = i
    if n <= 6:
        subsets = [{i for i in range(n) if mask >> i & 1} for mask in range(1,1 << n)]
    else:
        subsets = [set(range(n))]
        for width in (2,3,5):
            subsets += [set(range(lo,min(n,lo+width))) for lo in range(0,n,width)]
        subsets += [set(rng.sample(range(n),min(n,k))) for k in (3,7,13)]
    ledgers = [dict(I=I,support=[1 << key if key in I else 0 for key in range(n)],fee=0)
               for I in subsets]
    gaps = []
    d = 1
    while d < H:
        gaps.append((H+d,d))
        d *= B
    earlier = []
    k = (R+B-3)//(B-1)
    L = 1+k*B
    T = sum(((R-1)*r+B-2)//(B-1) for r in range(1,B))
    assert 2*T == B*R-1-gcd(R-1,B-1)
    U = min((B-1)*(L-1),2*T)
    for g,d in reversed(gaps):
        assert gcd(g//d,B) == 1 and all(p % (B*d) == 0 for p in earlier)
        assert held(a,B*g) and held(a,L*g)
        counts['actual_parent_checks'] += 2
        counts['not_2g_sorted_entries'] += not held(a,2*g)
        edges,neighbors,components = graph(a,g)
        assert max((len(x) for x in neighbors),default=0) <= U
        pos = [0]*n
        for i,key in enumerate(a):
            pos[key] = i
        colors = [(pos[key]//d) % B for key in range(n)]
        assert all(colors[x] != colors[y] for x,y in edges)
        for ledger in ledgers:
            I,support = ledger['I'],ledger['support']
            for key,bits in enumerate(support):
                while bits:
                    bit = bits & -bits
                    origin = bit.bit_length()-1
                    assert (originpos[origin]-pos[key]) % (B*d) == 0
                    counts['origin_residue_checks'] += 1
                    bits ^= bit
            total_ii = 0
            for component in components:
                union_by_color = [0]*B
                population = [0]*B
                oldproduct = 1
                for key in component:
                    union_by_color[colors[key]] |= support[key]
                    if key in I:
                        population[colors[key]] += 1
                        assert support[key] >> key & 1
                        oldproduct *= support[key].bit_count()
                union = 0
                for bits in union_by_color:
                    assert not union & bits
                    union |= bits
                N = sum(population)
                ii = sum(x in I and y in I for x,y in edges if x in component)
                total_ii += ii
                if N:
                    newproduct = union.bit_count()**N
                    # Direct exact product payment, no floating logarithms.
                    assert newproduct**U >= oldproduct**U * (1 << (2*ii))
                    assert ii <= U*(N-max(population))
                    counts['component_packet_checks'] += 1
                for key in component:
                    support[key] = union
            ledger['fee'] += total_ii
            k = len(I)
            assert (1 << (2*ledger['fee'])) <= k**(U*k)
        w,c,s,events = insertion(a,g)
        assert len(events) == len(edges) == w
        assert sorted(events) == sorted(tuple(sorted(edge)) for edge in edges)
        counts['actual_row_passes'] += 1
        counts['actual_moves'] += w
        counts['actual_comparisons'] += c
        counts['actual_scans'] += s
        earlier.append(g)
    counts['histories'] += 1
    counts['packet_ledgers'] += len(ledgers)


def main():
    counts = dict(histories=0,packet_ledgers=0,component_packet_checks=0,
                  origin_residue_checks=0,actual_parent_checks=0,
                  not_2g_sorted_entries=0,actual_row_passes=0,
                  actual_moves=0,actual_comparisons=0,actual_scans=0,
                  paid_prefix_moves=0,paid_prefix_comparisons=0,paid_prefix_scans=0)
    rng = Random(281004)
    for n in range(2,7):
        for source in permutations(range(n)):
            audit(source,2,1,2,counts,rng)
    for H,t,R in ((4,2,2),(8,2,2),(16,2,4),(16,3,2),(32,3,4),(8,3,8),
                  (8,2,8),(8,2,16),(16,1,8)):
        n = min(240,2*R*H+19)
        for repetition in range(10):
            source = list(range(n))
            rng.shuffle(source)
            audit(source,H,t,R,counts,rng)
    result = dict(scope='new MP multicolor actual complete-pass support audit only',counts=counts)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
