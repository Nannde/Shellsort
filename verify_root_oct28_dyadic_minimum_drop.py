"""Exact reachable-state audit for the dyadic-minimum potential boundary.

All-size proof is in the companion note. This checker imports no old
research verifier or optimizer. Real prefix scans remain fully charged.
"""
from collections import deque
from fractions import Fraction
from pathlib import Path
import json
import random
from scratch_root_oct28_shared_companion_acquisition import generate


def close(S, g, n):
    mask = (1 << n)-1
    step = g
    while step < n:
        S = (S | (S << step)) & mask
        step *= 2
    return S


def member(S, g, n):
    return g >= n or bool((S >> g)&1)


def minima(S, n):
    data = S.to_bytes((n+7)//8, 'little')
    def held(i):
        return i >= n or bool(data[i//8] & (1 << (i%8)))
    answer = []
    for v in range((n-1).bit_length()):
        d = 1 << v
        q = 1
        while not held(d*q):
            q += 2
        answer.append(q)
    return answer


def step_check(S, g, n):
    assert not member(S, g, n)
    assert member(S, 2*g, n) and member(S, 3*g, n)
    T = (S | (S << g)) & ((1 << n)-1)
    assert T == close(S, g, n)
    old = minima(S, n)
    new = minima(T, n)
    v = (g & -g).bit_length()-1
    ratio = Fraction(1)
    for j, (a, b) in enumerate(zip(old, new)):
        assert a >= b and a <= 3*b
        if j < v:
            assert a == b
        else:
            next_old = old[j+1] if j+1 < len(old) else 1
            assert b >= next_old
        ratio *= Fraction(a, b)
    assert ratio <= old[v] <= 3*(g >> v)
    return T, ratio, old, new


def compile_prefix(targets, n):
    S = 1
    word = []
    def acquire(g):
        nonlocal S
        if member(S, g, n):
            return
        acquire(2*g)
        acquire(3*g)
        if member(S, g, n):
            return
        assert member(S, 2*g, n) and member(S, 3*g, n)
        S = close(S, g, n)
        word.append(g)
    for target in targets:
        acquire(target)
    return word, S


def literal(original, word):
    a = list(original)
    n = len(a)
    W = C = B = 0
    for g in word:
        assert all(a[i] <= a[i+2*g] for i in range(n-2*g))
        assert all(a[i] <= a[i+3*g] for i in range(n-3*g))
        used = set()
        w = c = 0
        for i in range(g, n):
            j = i
            while j >= g:
                c += 1
                if a[j-g] <= a[j]:
                    break
                assert j-g not in used and j not in used
                used.update((j-g, j))
                a[j-g], a[j] = a[j], a[j-g]
                w += 1
                j -= g
        b = n-g
        assert 2*c <= 3*b and w+c+b <= 3*b
        W += w; C += c; B += b
    return a, (W, C, B)


def column_completion(S,n):
    initial=minima(S,n);word=[];price=0
    for v,t in reversed(list(enumerate(initial))):
        assert minima(S,n)[v]==t
        p=0;power=1
        while power<t:p+=1;power*=3
        price+=p*n-(1<<v)*(power-1)//2
        for j in range(p-1,-1,-1):
            h=(1<<v)*3**j
            assert h<n and not member(S,h,n)
            assert member(S,2*h,n) and member(S,3*h,n)
            word.append(h);S=close(S,h,n)
    assert member(S,1,n) and price==sum(n-h for h in word)
    return word,price


def main():
    counters = dict(reachable_states=0, exact_transitions=0, family_cases=0,
                    literal_histories=0, literal_matching_passes=0)
    for n in range(2, 17):
        queue = deque([1]); seen = {1}
        while queue:
            S = queue.popleft()
            counters['reachable_states'] += 1
            for g in range(1, n):
                if member(S, g, n) or not member(S, 2*g, n) or not member(S, 3*g, n):
                    continue
                T, _, _, _ = step_check(S, g, n)
                counters['exact_transitions'] += 1
                if T not in seen:
                    seen.add(T); queue.append(T)

    rows = []
    rng = random.Random(281030)
    for k in range(2, 11):
        g = 3**k
        n = 3*4**k+1
        A = {j: 4**j*3**(k-j) for j in range(2, k+1)}
        targets = [2*g, 3*g]+[A[j]-g for j in A]
        S = 1
        for h in targets:
            S = close(S, h, n)
        T, ratio, old, new = step_check(S, g, n)
        for j in range(8, k-1):
            assert old[2*j]*3 >= 5*3**(k-j)
            assert new[2*j] <= 3**(k-j)
        if k >= 10:
            assert ratio >= Fraction(5, 3)**(k-9)
        word, prefixS = compile_prefix(targets, n)
        assert prefixS == S and g not in word
        prefixB = sum(n-h for h in word)
        row = dict(k=k, n=n, g=g, exact_potential_ratio=str(ratio),
                   changed_layers=[dict(v=i, old=x, new=y) for i,(x,y) in enumerate(zip(old,new)) if x != y],
                   prefix_passes=len(word), prefix_scans=prefixB,
                   target_scans=n-g, target_present_in_prefix=False)
        old_columns,old_price=column_completion(S,n)
        new_columns,new_price=column_completion(T,n)
        saving=old_price-(n-g)-new_price
        if k>=10:assert 3*saving>=2*n*(k-9)-3*(n-g)
        sc=generate(n,complete=False);paid_prefix=sc['word'][:sc['prefix_end']]
        actual=1
        for h in paid_prefix:
            assert member(actual,2*h,n) and member(actual,3*h,n)
            actual=close(actual,h,n)
        assert actual==S
        scB=sum(n-h for h in paid_prefix)
        row['column_comparison']=dict(old_completion_passes=len(old_columns),
                    new_completion_passes=len(new_columns),old_completion_scans=old_price,
                    intervention_plus_new_scans=n-g+new_price,exact_scan_saving=saving,
                    shared_paid_prefix_scans=scB,whole_old_scans=scB+old_price,
                    whole_new_scans=scB+n-g+new_price,
                    execution_scope='ordinary_histories' if k<=5 else 'arithmetic_only')
        if k <= 5:
            inputs = [list(range(n-1, -1, -1)), rng.sample(range(n), n),
                      [rng.randrange(2) for _ in range(n)]]
            row['actual_costs'] = []
            row['actual_complete_comparisons']=[]
            for original in inputs:
                x, prefix_cost = literal(original, word)
                _, target_cost = literal(x, [g])
                assert prefix_cost[2] == prefixB and target_cost[2] == n-g
                row['actual_costs'].append(dict(prefix_W_C_B=prefix_cost,
                                               target_W_C_B=target_cost))
                counters['literal_histories'] += 1
                counters['literal_matching_passes'] += len(word)+1
                xx,cost_old=literal(original,paid_prefix+old_columns)
                yy,cost_new=literal(original,paid_prefix+[g]+new_columns)
                assert xx==yy==sorted(original)
                assert cost_old[2]==scB+old_price and cost_new[2]==scB+n-g+new_price
                assert cost_old[2]-cost_new[2]==saving
                row['actual_complete_comparisons'].append(dict(old_W_C_B=cost_old,new_W_C_B=cost_new))
                counters['literal_histories']+=2
                counters['literal_matching_passes']+=2*len(paid_prefix)+len(old_columns)+len(new_columns)+1
        counters['family_cases'] += 1
        rows.append(row)
    result = dict(status='PASS', counters=counters, rows=rows,
                  scope='Old reachable-potential identities plus DC1--2 actual column-completion saving, with OLD SC paid prefix; not an improved global asymptotic upper or all-word lower')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(dict(status=result['status'], counters=counters,
                         final_family_case=rows[-1])))


if __name__ == '__main__':
    main()
