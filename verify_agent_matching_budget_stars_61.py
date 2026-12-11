"""Independent matching-budget and compatible-star actual-source audit."""
import itertools
import json
import math
from pathlib import Path
from verify_agent_ascending_prefix_router_61 import semigroup
from verify_agent_budget_guarded_extraction_61 import sortpass, budget


def toporanks(n, arcs):
    remaining = set(range(n))
    order = []
    while remaining:
        ready = [v for v in remaining if not any(u in remaining and w==v for u,w in arcs)]
        if not ready:
            return None
        v = min(ready)
        remaining.remove(v)
        order.append(v)
    x = [0]*n
    for rank,v in enumerate(order):
        x[v] = rank
    return x


def matching(n,Q):
    P = []
    for q in Q:
        S = semigroup(P,n)
        if q not in S and any(k*q<n and k*q not in S for k in (2,3)):
            return False
        P.append(q)
    return True


def budget_check(n,Q):
    assert matching(n,Q) and Q[-1] == 1
    G = set(Q)
    assert all(2*q in G for q in Q if 2*q<n)
    odd = sorted(q for q in Q if q%2)
    seeds = [1]
    while 3*seeds[-1]<n:
        nxt = min(s for s in odd if s>seeds[-1])
        assert nxt <= 3*seeds[-1]
        seeds.append(nxt)
    if n>=3:
        m = 0
        while 3**(m+1)*3 <= n:
            m += 1
        assert len(seeds)>m
        selected = set()
        for i,s in enumerate(seeds[:m+1]):
            assert s <= 3**i
            q = s
            while q<n:
                assert q in G and q not in selected
                selected.add(q)
                q *= 2
        assert budget(n,Q) >= budget(n,selected)
        bound = n/math.log(2)*((m+1)*math.log(n)-math.log(3)*m*(m+1)/2)-2*n*(m+1)
        assert budget(n,Q)+1e-8 >= bound


def star_check(n,P,q,centers):
    S = semigroup(P,n)
    old = {(i,i+g) for g in P for i in range(n-g)}
    stars = {c:[c-k*q for k in range(1,c//q+1) if k*q not in S] for c in centers}
    enlarged = old|{(c,a) for c in centers for a in stars[c]}
    compressed = {(i,j) for i,c in enumerate(centers) for j,t in enumerate(centers)
                  if any(t>=a and t-a in S|{0} for a in stars[c])}
    x = toporanks(n,enlarged)
    gamma = toporanks(len(centers),compressed)
    assert (x is None) == (gamma is None)
    if x is None:
        return False
    for g in P:
        y,_,w,_ = sortpass(x,g)
        assert y == x and w == 0
    counts = {}
    y = x[:]
    for end in range(q,n):
        j = end
        count = 0
        while j>=q and y[j-q]>y[j]:
            y[j-q],y[j] = y[j],y[j-q]
            j -= q
            count += 1
        counts[end] = count
    for c in centers:
        assert counts[c] == len(stars[c])
    assert sum(counts.values()) >= sum(len(stars[c]) for c in centers)
    return True


def family(n,pair=False):
    G = {1}
    b = 0
    while (2**b+1 if pair else 3**b)<n:
        q = 2**b+1 if pair else 3**b
        while q<n:
            G.add(q)
            q *= 2
        b += 1
    return sorted(G,reverse=True)


def main():
    small = matched = stars = compatible = families = 0
    for n in range(2,11):
        for mask in range(1 << (n-2)):
            Q = [q for q in range(n-1,1,-1) if mask>>(q-2)&1]+[1]
            small += 1
            if matching(n,Q):
                budget_check(n,Q)
                matched += 1
    for n in (16,32,64,128,256,512,1024,2048,4096):
        for pair in (False,True):
            budget_check(n,family(n,pair))
            families += 1
    for n in range(3,9):
        for mask in range(1 << (n-1)):
            P = [g for g in range(1,n) if mask>>(g-1)&1]
            for q in range(1,n):
                for size in range(1,min(3,n-q)+1):
                    for centers in itertools.combinations(range(q,n),size):
                        compatible += star_check(n,P,q,centers)
                        stars += 1
    result = dict(descending_subset_words=small,matching_words=matched,
                  explicit_matching_family_cases=families,
                  compressed_star_graph_checks=stars,
                  compatible_same_input_key_attainments=compatible,
                  all_checks_passed=True)
    Path('scratch-agent-matching-budget-stars-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
