"""Fresh pure calibration of one joint signed divisor-frame potential.

No frozen verifier, registration, lab JSON, or audit is read or written.
All local identities use exact Fraction coefficients.
"""
from fractions import Fraction
from random import Random
import json


def smooth(n):
    out = set()
    a = 1
    while a < n:
        b = a
        while b < n:
            out.add(b)
            b *= 3
        a *= 2
    return out


def kernel(n, epsilon, eta):
    ss = smooth(n)
    ds = [0] + [n + 1] * (n - 1)
    for h in range(1, n):
        ds[h] = 1 + min(ds[h-g] for g in ss if g <= h)
    ws = [Fraction(0)] + [(1-epsilon)**ds[h]-eta for h in range(1,n)]
    ks = [Fraction(0)] + [sum((ws[h//d] for d in ss if h % d == 0),
                              Fraction(0)) for h in range(1,n)]
    for g in ss:
        assert ks[g] == (1-epsilon-eta)*sum(g%d==0 for d in ss)
    return ss, ws, ks


def value(x, ks):
    return sum((ks[j-i] for i in range(len(x)) for j in range(i+1,len(x))
                if x[i] > x[j]), Fraction(0))


def frames(x, ss, ws):
    n = len(x)
    return sum((ws[(j-i)//d] for d in ss for i in range(n)
                for j in range(i+d,n,d) if x[i]>x[j]), Fraction(0))


def run(src, word, ss, ws, ks):
    x = list(src)
    start = value(x,ks)
    assert start == frames(x,ss,ws)
    own = internal = external = Fraction(0)
    moves = 0
    for g in word:
        for j in range(g,len(x)):
            z = j
            while z >= g and x[z-g] > x[z]:
                i,z2 = z-g,z
                a,b = x[i],x[z2]
                ins = sum((ks[c-i]+ks[z2-c] for c in range(i+1,z2)
                           if b<x[c]<a), Fraction(0))
                ext = Fraction(0)
                for c in list(range(i))+list(range(z2+1,len(x))):
                    if b<x[c]<a:
                        t = i-c if c<i else c-z2
                        ext += ks[t+g]-ks[t]
                before = value(x,ks)
                x[i],x[z2] = x[z2],x[i]
                assert before-value(x,ks) == ks[g]+ins+ext
                own += ks[g]
                internal += ins
                external += ext
                moves += 1
                z -= g
    assert x == sorted(src)
    assert start == own+internal+external
    return moves


if __name__ == '__main__':
    rng = Random(1910202616)
    histories = moves = 0
    for n in range(2,19):
        for eps,eta in [(Fraction(1,4),Fraction(1,8)),
                        (Fraction(1,8),Fraction(1,8))]:
            ss,ws,ks = kernel(n,eps,eta)
            for _ in range(15):
                word = list(ss) + rng.choices(sorted(ss),k=3)
                rng.shuffle(word)
                word.append(1)
                src = rng.sample(range(n),n)
                moves += run(src,word,ss,ws,ks)
                histories += 1
    print(json.dumps(dict(histories=histories,actual_exchanges=moves,
                          exact_joint_frame_and_exchange_identity='PASS')))
