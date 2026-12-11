"""Independent exact stage feedback and immutable-prefix cost audits."""
import itertools
import json
from pathlib import Path
from verify_agent_ascending_prefix_router_61 import semigroup
from verify_agent_budget_guarded_extraction_61 import sortpass


def toporanks(n,arcs):
    outgoing = [[] for _ in range(n)]
    degree = [0]*n
    for i,j in arcs:
        outgoing[i].append(j)
        degree[j] += 1
    ready = [i for i in range(n) if degree[i] == 0]
    order = []
    while ready:
        i = ready.pop()
        order.append(i)
        for j in outgoing[i]:
            degree[j] -= 1
            if degree[j] == 0:
                ready.append(j)
    if len(order)<n:
        return None
    x = [0]*n
    for rank,i in enumerate(order):
        x[i] = rank
    return x


def fixed(x,P):
    return all(x[i]<x[i+g] for g in P for i in range(len(x)-g))


def holes(n,P,q):
    S = semigroup(P,n)
    return [(j,i) for i in range(n) for j in range(i+q,n,q) if j-i not in S]


def brute_stage(n,P,q):
    best = weighted = 0
    for x in itertools.permutations(range(n)):
        if not fixed(x,P):
            continue
        value = sum(x[i]>x[j] for i in range(n) for j in range(i+q,n,q))
        weight = sum((1+j%3)*(x[i]>x[j]) for i in range(n) for j in range(i+q,n,q))
        assert value == sortpass(x,q)[2]
        best = max(best,value)
        weighted = max(weighted,weight)
    return best,weighted


def feedback(n,P,q):
    old = {(i,i+g) for g in P for i in range(n-g)}
    H = holes(n,P,q)
    best = weighted = 0
    for mask in range(1 << len(H)):
        F = [edge for a,edge in enumerate(H) if mask>>a&1]
        x = toporanks(n,old|set(F))
        if x is not None:
            best = max(best,len(F))
            weighted = max(weighted,sum(1+j%3 for j,i in F))
    for edge in H:
        assert toporanks(n,old|{edge}) is not None
    return best,weighted


def twoq_source(n,q):
    x = [0]*n
    base = 0
    for r in range(q):
        positions = list(range(r,n,q))
        length = len(positions)
        h = length//2
        values = [h+k//2 if k%2==0 else k//2 for k in range(length)]
        for position,v in zip(positions,values):
            x[position] = base+v
        base += length
    return x


def descending_baseline(n,q):
    x = []
    remaining = n
    while remaining >= 2*q:
        base = len(x)
        x.extend(base+v for v in list(range(1,2*q,2))+list(range(0,2*q,2)))
        remaining -= 2*q
    if remaining > q:
        L = remaining-q
        local = list(range(1,2*L,2))+list(range(2*L,remaining))+list(range(0,2*L,2))
    else:
        local = list(range(remaining))
    base = len(x)
    x.extend(base+v for v in local)
    return x


def main():
    exact = weighted = descending = parity = severe = 0
    for n in range(2,6):
        for mask in range(1 << (n-1)):
            P = [g for g in range(1,n) if mask>>(g-1)&1]
            for q in range(1,n):
                assert brute_stage(n,P,q) == feedback(n,P,q)
                exact += 1
                weighted += 1
    for n in range(4,65):
        for q in range(1,n):
            x = descending_baseline(n,q)
            assert sorted(x) == list(range(n)) and fixed(x,range(q+1,n))
            actual = sortpass(x,q)[2]
            target = q*(n//(2*q))+max(0,n%(2*q)-q)
            assert actual == target and 2*actual >= n-q
            descending += 1
            if 2*q<n:
                x = twoq_source(n,q)
                assert fixed(x,[2*q])
                phi = sum((len(range(r,n,q))//2)*((len(range(r,n,q))//2)+1)//2 for r in range(q))
                assert sortpass(x,q)[2] == phi
                parity += 1
    for q in range(4,33):
        k = q//3
        P = list(range(q-k,q))+list(range(q+1,q+k+1))
        n = 2*q
        H = holes(n,P,q)
        assert len(H) == q
        selected = list(range(0,q,k+1))
        old = {(i,i+g) for g in P for i in range(n-g)}
        F = {(q+i,i) for i in selected}
        x = toporanks(n,old|F)
        assert x is not None and fixed(x,P)
        actual = sortpass(x,q)[2]
        assert actual == (q+k)//(k+1)
        # Every nearer pair of selected reverse edges creates a 2-backedge cycle.
        for i in range(q):
            for j in range(i+1,min(q,i+k+1)):
                assert toporanks(n,old|{(q+i,i),(q+j,j)}) is None
        severe += 1
    result = dict(exact_acyclic_subset_stage_optima=exact,
                  nonnegative_key_weight_optima=weighted,
                  descending_actual_baseline_inputs=descending,
                  exact_twoq_sorted_source_cases=parity,
                  arbitrary_order_feedback_ratio_examples=severe,
                  all_checks_passed=True)
    Path('scratch-agent-stage-feedback-functional-audit-61.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
