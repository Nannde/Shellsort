"""Independent exact audit of variable-capacity certificate covering."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import json


def closure(mask, g, n):
    out = mask | (1 << g)
    for d in range(g, n):
        if out >> (d-g) & 1:
            out |= 1 << d
    return out


def capacity(mask, g, n):
    return sum(not (mask >> d & 1) for d in range(g,n,g))


def price(n,g,k,half_hole=False):
    if not half_hole:
        return (k+1)*(n-g)
    q,r = divmod(n,g)
    def v(length):
        return min(length*(length-1)//2,length*k//2)
    return n-g+r*v(q+1)+(g-r)*v(q)


def semigroups(n):
    result = []
    for mask in range(1,1 << n,2):
        values = [i for i in range(n) if mask >> i & 1]
        if all(a+b>=n or mask >> (a+b)&1 for a in values for b in values):
            result.append(mask)
    return result


def compile_caps(n, caps, half_hole=False):
    state, word, paid = 1, [], 0
    while not state & 2:
        ready = [g for g in range(1,n) if caps[g-1] and
                 not state >> g & 1 and capacity(state,g,n)<=caps[g-1]]
        if not ready:
            return state, word, paid
        g = min(ready)
        paid += price(n,g,capacity(state,g,n),half_hole)
        word.append(g)
        state = closure(state,g,n)
    return state, word, paid


def best_path(n,half_hole=False):
    @lru_cache(None)
    def dp(state):
        if state & 2:
            return 0, ()
        proposals = []
        for g in range(1,n):
            if not state >> g & 1:
                rest, word = dp(closure(state,g,n))
                proposals.append((price(n,g,capacity(state,g,n),half_hole)+rest,(g,)+word))
        return min(proposals)
    return dp(1)


def literal(source, word, certificate):
    a = list(source)
    n = len(a)
    state = 1
    W = C = B = R = 0
    for g in word:
        k = capacity(state,g,n)
        for i in range(g,n):
            x,j,shifts = a[i],i,0
            B += 1
            while j >= g:
                C += 1
                if a[j-g]<x:
                    break
                a[j] = a[j-g]
                j -= g
                W += 1
                shifts += 1
            a[j] = x
            R += int(shifts and j<g)
            assert shifts <= k
        state = closure(state,g,n)
    assert a == sorted(source)
    assert C == B+W-R and C <= certificate
    assert W <= certificate-B
    assert W+C+B <= 2*certificate


def main():
    counts = dict(cap_assignments=0,semigroups=0,literal_histories=0,dual_items=0)
    rows = []
    for n in range(2,10):
        states = semigroups(n)
        proper = [s for s in states if not s&2]
        counts['semigroups'] += len(states)
        limits = [(n-1)//g for g in range(1,n)]
        item_cuts = {(g,k): sum(1<<j for j,s in enumerate(proper)
                                      if not s>>g&1 and capacity(s,g,n)<=k)
                     for g,limit in enumerate(limits,1) for k in range(1,limit+1)}
        full = (1<<len(proper))-1
        optimum = optimum_half = None
        for caps in product(*(range(k+1) for k in limits)):
            hit = 0
            for g,k in enumerate(caps,1):
                if k:
                    hit |= item_cuts[g,k]
            state, word, paid = compile_caps(n,caps)
            assert bool(state&2) == (hit==full)
            counts['cap_assignments'] += 1
            if state&2:
                cover_price = sum((k+1)*(n-g) for g,k in enumerate(caps,1) if k)
                assert paid <= cover_price
                optimum = cover_price if optimum is None else min(optimum,cover_price)
                cover_half = sum(price(n,g,k,True) for g,k in enumerate(caps,1) if k)
                state_half,word_half,paid_half = compile_caps(n,caps,True)
                assert state_half==state and word_half==word and paid_half<=cover_half
                optimum_half = cover_half if optimum_half is None else min(optimum_half,cover_half)
            else:
                # The compiler's actual terminal state is itself a missed cut.
                assert all(not k or state>>g&1 or capacity(state,g,n)>k
                           for g,k in enumerate(caps,1))
        value, word = best_path(n)
        assert value == optimum
        half_value, half_word = best_path(n,True)
        assert half_value == optimum_half
        if n<=8:
            for source in permutations(range(n)):
                literal(source,word,value)
                literal(source,half_word,half_value)
                counts['literal_histories'] += 2
        # Harmonic level1 cover hits every proper-semigroup cut.
        for s in proper:
            assert sum(min(F(1),F(24,g)) for g in range(1,n)
                       if not s>>g&1 and capacity(s,g,n)<=1)>=1
        rows.append(dict(n=n,exact_certificate_optimum=value,word=word,
                         half_hole_optimum=half_value,half_hole_word=half_word))
    for n in range(10,19):
        value,word = best_path(n)
        half_value,half_word = best_path(n,True)
        rows.append(dict(n=n,exact_path_optimum=value,word=word,
                         half_hole_path_optimum=half_value,half_hole_word=half_word))
    duals = []
    for n in (2,3,8,31,64,128,257,1024):
        prefix = [F(0)]*(n+1)
        for t in range(2,n+1):
            prefix[t] = prefix[t-1]+F(2*(n-t+1),t)
        for g in range(1,n):
            for k in range(1,(n-1)//g+1):
                load = prefix[min(n,(k+1)*g)]-prefix[g]
                assert load <= (k+1)*(n-g)
                sharp = price(n,g,k,True)
                assert load/2 <= sharp
                assert (k+2)*(n-g) <= 2*sharp <= 2*(k+1)*(n-g)
                counts['dual_items'] += 1
        H = sum((F(1,t) for t in range(1,n+1)),F(0))
        assert prefix[n] == 2*((n+1)*H-2*n)
        duals.append(dict(n=n,dual_lower=str(prefix[n])))
    out = dict(status='PASS',counts=counts,optima=rows,duals=duals,
               scope='Capacity-certificate objective only, not the true worst-input optimum.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({key:value for key,value in out.items() if key != 'duals'}))


if __name__ == '__main__':
    main()
