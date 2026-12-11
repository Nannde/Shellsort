"""Independent production schedule and real retained-order block audits."""
from collections import deque
from fractions import Fraction
from math import gcd
from pathlib import Path
from random import Random
import hashlib
import json
import scratch_root_oct28_paired_narrow_schedule as production


def apply(a, g):
    a = list(a)
    W = C = B = 0
    for i in range(g, len(a)):
        B += 1
        key, j = a[i], i
        while j >= g:
            C += 1
            if a[j-g] <= key:
                break
            a[j] = a[j-g]
            j -= g
            W += 1
        a[j] = key
    return a, W, C, B


def sorted_at(a, d):
    return all(a[i] < a[i+d] for i in range(len(a)-d))


def energy(a):
    return sum((x-i)**2 for i, x in enumerate(a))


def residue_representatives(d, q):
    # Independent BFS retains actual nonnegative path lengths and sums.
    result = [None]*d
    result[0] = (0, 0)
    queue = deque([0])
    while queue:
        r = queue.popleft()
        depth, value = result[r]
        for g in [q, q-2]:
            s = (r+g) % d
            if result[s] is None:
                result[s] = (depth+1, value+g)
                queue.append(s)
    assert all(x is not None for x in result)
    assert all(depth <= d-1 and value <= (d-1)*q for depth, value in result)
    assert all(value % d == r for r, (_, value) in enumerate(result))
    return result


def toy_pairs(n, K, H, rng):
    h = (n-1)//2
    while h >= H:
        choices = list(range(h if h % 2 else h+1, h+h//K, 2))
        q = rng.choice(choices)
        yield h, q
        h = K*h//(K+1)-2


def main():
    rng = Random(28731)
    audit = dict(residue_certificates=0, real_inputs=0, real_pair_blocks=0,
                 ordinary_passes=0, production_blocks=0,
                 rational_invariant_checks=0)
    for d in range(1, 65):
        for q in range(3, 80, 2):
            assert gcd(d, gcd(q, q-2)) == 1
            residue_representatives(d, q)
            audit['residue_certificates'] += 1
    for n in [128, 257, 512, 1025]:
        for d in [1, 2, 3, 5, 6, 10, 15, 31]:
            for repeat in range(3):
                original = list(range(n))
                rng.shuffle(original)
                original = apply(original, d)[0]
                a = original
                assert sorted_at(a, d)
                total = 0
                lastq = None
                for h, q in toy_pairs(n, 4, 64, rng):
                    if lastq is not None:
                        assert q < lastq
                    before = energy(a)
                    b, W, C, B = apply(a, q)
                    a, W2, C2, B2 = apply(b, q-2)
                    assert energy(a) <= energy(b) <= before
                    assert sorted_at(a, d) and sorted_at(a, q) and sorted_at(a, q-2)
                    assert energy(a) <= n*((d-1)*q)**2
                    assert max(abs(x-i) for i, x in enumerate(a)) <= max(0, (d-1)*q-1)
                    assert W+C+B+W2+C2+B2 <= 64*d*n
                    total += W+C+B+W2+C2+B2
                    lastq = q-2
                    audit['real_pair_blocks'] += 1
                    audit['ordinary_passes'] += 2
                a, W, C, B = apply(a, 1)
                total += W+C+B
                assert a == list(range(n))
                assert W+C+B <= 18*d*n*64
                audit['ordinary_passes'] += 1
                audit['real_inputs'] += 1

    # Actual production constants, with no giant physical arrays allocated.
    K, H = production.K, production.H
    alpha = Fraction(K-2, K)
    assert H >= 3*K
    rho = 1-Fraction(1, 2048)+Fraction(1 << 86, 1 << 100)
    assert rho <= alpha**2
    records = []
    for exponent in [272, 276, 280]:
        n = 3*(1 << exponent)
        count = 0
        scans = 0
        previous = n
        digest = hashlib.sha256()
        generated = production.word(n, Random(exponent))
        for h, hi in production.bands(n):
            q, companion = next(generated), next(generated)
            assert q % 2 == 1 and h <= q < hi and companion == q-2
            assert previous > q > companion > 1
            assert gcd(q, companion) == 1 and not (q % 3 == companion % 3 == 0)
            hn = K*h//(K+1)-2
            assert alpha*h <= hn < h
            assert hn+hn//K <= h-2
            assert 2*q <= 2*(n-1)
            scans += 2*n-q-companion
            digest.update(f'{q},{companion};'.encode())
            previous = companion
            count += 1
            audit['rational_invariant_checks'] += 1
            audit['production_blocks'] += 1
        assert next(generated) == 1
        assert list(generated) == []
        digest.update(b'1;')
        assert count <= (1 << 17)*n.bit_length()
        records.append(dict(n_expression=f'3*2^{exponent}', blocks=count,
                            passes=2*count+1, scans=str(scans+n-1),
                            word_sha256=digest.hexdigest()))
    for n in [1, 2, 3, 30, 100]:
        w = list(production.word(n, rng))
        assert w == ([] if n == 1 else [1])
    result = dict(status='PASS', counts=audit, production=records,
                  scope='production paired law and deterministic Fix(d) bound; toy histories do not test SN drift')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
