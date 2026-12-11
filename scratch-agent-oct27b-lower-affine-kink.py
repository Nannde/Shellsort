"""Fresh exact check for the all-K original-affine two-key kink lemma."""
from fractions import Fraction
from itertools import product
from pathlib import Path
from random import Random
import json


def run(K, rng):
    q = 1 << K
    widths = [1 << (K-j-1) for j in range(K)]
    params = list(product(*(range(L) for L in widths)))
    index = {E: t for t, E in enumerate(params)}
    couplings = []
    for j, L in enumerate(widths):
        for ell in range(L.bit_length()-1):
            delta = 1 << ell
            pairs = []
            for t, E in enumerate(params):
                if not ((E[j] >> ell) & 1):
                    F = list(E)
                    F[j] += delta
                    pairs.append((t, index[tuple(F)]))
            couplings.append((j, delta, pairs))
    cases = []
    for _ in range(80):
        a = rng.randrange(-3*q, 4*q)
        b = rng.randrange(-3*q, 4*q)
        if a == b:
            b += 1
        cases.append((a, b))
    pairchecks = contractions = 0
    largest = Fraction()
    witness = None
    for a, b in cases:
        ca = [1-2*((a % q >> j) & 1) for j in range(K)]
        cb = [1-2*((b % q >> j) & 1) for j in range(K)]
        aa = [a+q*sum(c*x for c, x in zip(ca, E)) for E in params]
        bb = [b+q*sum(c*x for c, x in zip(cb, E)) for E in params]
        p = Fraction(sum(x > y for x, y in zip(aa, bb)), len(params))
        active = [j for j in range(K) if ca[j] != cb[j]]
        Lstar = widths[min(active)] if active else 1
        total = Fraction()
        refined = Fraction()
        rare = Fraction()
        for j, delta, pairs in couplings:
            cost = 0
            crosses = 0
            for t, u in pairs:
                before = abs(aa[t]-aa[u])+abs(bb[t]-bb[u])
                st, su = sorted((aa[t], bb[t])), sorted((aa[u], bb[u]))
                after = sum(abs(x-y) for x, y in zip(st, su))
                drop = before-after
                assert drop >= 0
                cross = (aa[t]-bb[t])*(aa[u]-bb[u]) < 0
                assert drop <= 2*q*delta*cross
                if cross:
                    assert drop == 2*min(abs(aa[t]-bb[t]), abs(aa[u]-bb[u]))
                cost += drop
                crosses += cross
                pairchecks += 1
                contractions += drop > 0
            C = Fraction(cost, len(pairs)*q*delta)
            total += C
            if j in active:
                cp = Fraction(crosses, len(pairs))
                bound = Fraction(delta*(2 if j == min(active) else 1), Lstar)
                assert cp <= bound
                assert cp <= 2*p
                refined += 2*bound
                rare += 2*min(2*p, Fraction(2*delta, Lstar))
            else:
                assert C == 0
        assert total <= refined
        assert total <= rare
        assert total < 6
        if total > largest:
            largest, witness = total, [a, b]
    return dict(K=K, q=q, samples=len(params), cases=len(cases),
                pairchecks=pairchecks, positive_contractions=contractions,
                max_total=[largest.numerator, largest.denominator], witness=witness)


def main():
    rng = Random(27102026)
    rows = [run(K, rng) for K in range(2, 6)]
    out = dict(scope='Exact full original laws; all-K proof is in note. No rough-history capacity claimed.', rows=rows)
    Path('scratch-agent-oct27b-lower-affine-kink-audit.json').write_text(json.dumps(out, indent=2), encoding='utf-8')
    print(json.dumps(out))


if __name__ == '__main__':
    main()
