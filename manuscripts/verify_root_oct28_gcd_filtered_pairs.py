"""Exact divisor constants, full candidate sets, and production rejection."""
from fractions import Fraction
from math import gcd
from pathlib import Path
from random import Random
import hashlib
import json
import scratch_root_oct28_gcd_filtered_pairs as production


class Scripted:
    def __init__(self, values):
        self.values = iter(values)
        self.calls = 0

    def randrange(self, count):
        value = next(self.values)
        assert 0 <= value < count
        self.calls += 1
        return value


def main():
    audit = dict(exact_small_prime_bounds=0, candidate_set_checks=0,
                 conditional_cost_checks=0, production_pairs=0,
                 forced_rejection_checks=0)
    # Rational upper bounds for p^(-1/4), avoiding float constants.
    root_bounds = [(2, Fraction(6,7)), (3, Fraction(4,5)),
                   (5, Fraction(7,10)), (7, Fraction(5,8)),
                   (11, Fraction(3,5)), (13, Fraction(3,5))]
    divisor_constant = Fraction(1)
    for prime, upper in root_bounds:
        assert upper**4 > Fraction(1, prime)
        divisor_constant *= 1/(1-upper)**2
        audit['exact_small_prime_bounds'] += 1
    assert divisor_constant < 1 << 24
    K, H = production.K, production.H
    epsilon = Fraction(1, 1 << 14)
    delta = Fraction(1, 4096)
    alpha = Fraction(K-2, K)
    assert Fraction(1, 1 << 15)+Fraction(1, 1 << 317) < epsilon
    assert (1-Fraction(1,2048))/(1-epsilon) <= 1-delta
    assert 1/(1-epsilon) <= 2
    assert 1-delta+Fraction(1 << 87, 1 << 100) <= alpha**2

    rng = Random(28901)
    # Full finite candidate sets check the union count and conditional law
    # arithmetic. Their small h does NOT claim production drift constants.
    for h in range(64, 1024, 7):
        toyK = 8
        candidates = [q for q in range(h, h+h//toyK) if q % 2]
        for previous in [2*h+1, 3*h-1, 4*h-1]:
            if previous % 2 == 0:
                previous += 1
            bad = [q for q in candidates if gcd(previous,q)**3 > h]
            divisors = [d for d in range(1, previous+1) if previous % d == 0 and d**3 > h]
            union = {q for d in divisors for q in candidates if q % d == 0}
            assert set(bad) == union
            union_count = sum(sum(q % d == 0 for q in candidates) for d in divisors)
            assert len(bad) <= union_count
            for d in divisors:
                assert sum(q % d == 0 for q in candidates) <= Fraction(len(candidates), d)+1
            audit['candidate_set_checks'] += 1
            good = [q for q in candidates if q not in union]
            if good:
                # Nonnegative conditional mean comparison, with independent
                # arbitrary scores so it does not assume a favorable ordering.
                scores = {q: rng.randrange(1000) for q in candidates}
                full = Fraction(sum(scores.values()), len(candidates))
                allowed = Fraction(sum(scores[q] for q in good), len(good))
                assert allowed <= full/(1-Fraction(len(bad), len(candidates)))
                audit['conditional_cost_checks'] += 1

    # An actual two-block production history containing a rejected anchor.
    D = H+1
    bad_q = (K+1)*D
    previous = (K+3)*D
    old_h = (K+1)*bad_q//K
    assert old_h <= previous < old_h+old_h//K
    h = K*old_h//(K+1)-2
    first = h if h % 2 else h+1
    assert h <= bad_q < h+h//K and gcd(previous,bad_q) == D and D**3 > h
    good_q = bad_q+2
    while gcd(previous,good_q)**3 > h:
        good_q += 2
    assert good_q < h+h//K
    fake = Scripted([(bad_q-first)//2, (good_q-first)//2])
    selected = production.sample_anchor(h, previous, fake)
    assert selected == good_q and fake.calls == 2
    audit['forced_rejection_checks'] += 1

    production_records = []
    for power in [480, 484, 488]:
        n = 3*(1 << power)
        generated = production.word(n, Random(power))
        h = (n-1)//2
        previous = None
        last = n
        count = 0
        digest = hashlib.sha256()
        scans = 0
        while h >= H:
            q, companion = next(generated), next(generated)
            assert h <= q < h+h//K and q % 2 and companion == q-2
            assert last > q > companion > 1
            if previous is not None:
                assert previous < 4*h and gcd(previous,q)**3 <= h
            assert gcd(q,companion) == 1
            scans += 2*n-q-companion
            digest.update(f'{q},{companion};'.encode())
            previous, last = q, companion
            hn = K*h//(K+1)-2
            assert hn >= alpha*h and hn+hn//K <= h-2
            h = hn
            count += 1
            audit['production_pairs'] += 1
        assert next(generated) == 1 and list(generated) == []
        digest.update(b'1;')
        assert count <= (1 << 17)*n.bit_length()
        production_records.append(dict(n_expression=f'3*2^{power}', pairs=count,
                                       scans=str(scans+n-1), word_sha256=digest.hexdigest()))
    for n in [1, 2, 9, 100, 10000]:
        assert list(production.word(n, rng)) == ([] if n == 1 else [1])
    result = dict(status='PASS', counts=audit, production=production_records,
                  forced_rejection=dict(candidate_common_divisor_bits=D.bit_length(),
                                        draws=fake.calls),
                  scope='filtered input-independent law; no all-input deterministic improvement claimed')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
