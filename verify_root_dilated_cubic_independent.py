"""Independent raw-moment checks for the proposed k/(tk+1) cubic.

Finite checks supplement, and do not replace, the symbolic all-parameter proof.
This file does not import the agent's potential or bridge implementations.
"""
from itertools import combinations_with_replacement
from pathlib import Path
import hashlib
import json
import random


def numerator(a, t):
    k = len(a)
    p = t*k+1
    b = [k*x+i for i, x in enumerate(a)]
    u2 = sum(d*(k-d)*sum((b[i]-b[(i+d) % k])**2 for i in range(k))
             for d in range(1, k))
    u3 = sum((k-2*d)*sum((b[i]-b[(i+d) % k])**3 for i in range(k))
             for d in range(1, k))
    z3 = sum((k*x-sum(b))**3 for x in b)
    return -6*k*p*(p-2)*u2-k*(p-2)*u3+2*p*z3


def edge_check(a, r, t):
    k = len(a)
    b = list(a)
    b[r] += 1
    fee = sum(max(0, a[i]-a[r]-(i < r)) for i in range(k) if i != r)
    den = 12*k**5*((t*k)**2-1)
    # den*t*(k*k-1)/6 is an integer.
    slack = den*t*(k*k-1)//6+numerator(b,t)-numerator(a,t)-den*fee
    assert slack >= 0, (a,r,t,slack)
    return slack


def insertion(x, q):
    a = list(x)
    moves = 0
    for i in range(q,len(a)):
        v = a[i]
        j = i
        while j >= q and a[j-q] > v:
            a[j] = a[j-q]
            j -= q
            moves += 1
        a[j] = v
    return a,moves


def main():
    counts = dict(integer_bridges=0, random_edges=0, terminal_cancellations=0,
                  affine_inputs=0, actual_suffixes=0)
    for k,tmax in [(2,10),(3,6),(4,4),(5,2),(6,1)]:
        for t in range(1,tmax+1):
            for y in combinations_with_replacement(range(t*k+1),k-1):
                a = [0]+[t*i-y[i-1] for i in range(1,k)]
                edge_check(a,0,t)
                counts['integer_bridges'] += 1
    rng = random.Random(20261011)
    for _ in range(120):
        k = rng.randrange(2,41)
        t = rng.randrange(1,501)
        y = sorted(rng.randrange(t*k+1) for _ in range(k-1))
        a = [0]+[t*i-y[i-1] for i in range(1,k)]
        for r in range(min(k,4)):
            edge_check(a,r,t)
            a = [a[-1]+1]+a[:-1]
            counts['random_edges'] += 1
        origin = numerator([0]*k,t)
        for rem in range(k):
            assert numerator([int(i<rem) for i in range(k)],t) == origin
            counts['terminal_cancellations'] += 1
    for k in range(2,13):
        for t in range(1,6):
            blocks = t*(k-1)+2
            x = [k*a-(t*k-1)*r for a in range(blocks) for r in range(k)]
            n = len(x)
            assert len(set(x)) == n
            for q in (k,t*k+1):
                assert all(x[i] < x[i+q] for i in range(n-q))
            inv = sum(x[i] > x[j] for i in range(n) for j in range(i+1,n))
            assert 24*inv == 4*n*t*(k*k-1)-k*t*(k*k-1)*(t*k-2)
            out,moves = insertion(x,1)
            assert moves == inv and out == sorted(x)
            counts['affine_inputs'] += 1
            # One actual arbitrary suffix, finishing in 1, spends at most reserve.
            word = [rng.randrange(1,n+5) for _ in range(5)]+[1]
            a = x
            spent = 0
            for q in word:
                a,w = insertion(a,q)
                spent += w
            assert a == sorted(x) and spent <= inv
            counts['actual_suffixes'] += 1
    root = Path(__file__).resolve().parent
    names = ['verify_root_dilated_cubic_independent.py']
    result = dict(all_checks_passed=True, checks=counts, finite_checks_only=True,
                  lean_verified=False, global_optimality_claimed=False,
                  hashes={n:hashlib.sha256((root/n).read_bytes()).hexdigest() for n in names})
    (root/'scratch-root-dilated-cubic-independent-audit.json').write_text(
        json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
