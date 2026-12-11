"""Exact four-region calibration for the new rank/physical signed bank.

Uses a subadditive harmonic rank fee so every comparison is rational.
No registered verifier, audit, or laboratory is accessed.
"""
from fractions import Fraction
from itertools import permutations
from random import Random
import json
from scratch_root_oct19_joint_signed_frames import kernel


def potential(x,ks,fee):
    return sum((ks[j-i]*fee[x[i]-x[j]] for i in range(len(x))
                for j in range(i+1,len(x)) if x[i]>x[j]),Fraction(0))


def check(x,ks,fee):
    n = len(x)
    ds = [Fraction(0)] + [sum((fee[x[i]-x[i+h]] for i in range(n-h)
                               if x[i]>x[i+h]),Fraction(0))
                           for h in range(1,n)]
    for u in range(1,n):
        for v in range(1,n-u):
            assert ds[u+v] <= ds[u]+ds[v]
    before = potential(x,ks,fee)
    count = 0
    for i in range(n):
        for j in range(i+1,n):
            a,b = x[i],x[j]
            if a<=b:
                continue
            g = j-i
            rhs = ks[g]*fee[a-b]
            for z,c in enumerate(x):
                if z in (i,j):
                    continue
                if i<z<j:
                    u,v = z-i,j-z
                    if b<c<a:
                        rhs += ks[u]*fee[a-c]+ks[v]*fee[c-b]
                    elif c<b:
                        rhs += ks[u]*(fee[a-c]-fee[b-c])
                    else:
                        rhs += ks[v]*(fee[c-b]-fee[c-a])
                elif z<i:
                    t = i-z
                    f = (Fraction(0) if c<b else fee[c-b]
                         if c<a else fee[c-b]-fee[c-a])
                    rhs += (ks[t+g]-ks[t])*f
                else:
                    t = z-j
                    f = (fee[a-c]-fee[b-c] if c<b else fee[a-c]
                         if c<a else Fraction(0))
                    rhs += (ks[t+g]-ks[t])*f
            y = list(x)
            y[i],y[j] = y[j],y[i]
            assert before-potential(y,ks,fee) == rhs, (x,i,j)
            count += 1
    return count


if __name__ == '__main__':
    rng = Random(1910202621)
    inputs = exchanges = 0
    for n in range(2,13):
        ss,ws,_ = kernel(n,Fraction(1,4),Fraction(1,8))
        ks = [Fraction(0)] + [sum((d*ws[h//d] for d in ss if h%d==0),
                                 Fraction(0)) for h in range(1,n)]
        fee = [Fraction(0)]
        for r in range(1,n):
            fee.append(fee[-1]+Fraction(1,r))
        samples = permutations(range(n)) if n<=5 else (
                    rng.sample(range(n),n) for _ in range(20))
        for x in samples:
            exchanges += check(x,ks,fee)
            inputs += 1
    print(json.dumps(dict(ordinary_inputs=inputs,
                          inverted_exchanges=exchanges,
                          rank_fee_transitivity='PASS',
                          exact_four_region_identity='PASS')))
