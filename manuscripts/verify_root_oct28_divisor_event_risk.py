"""Audit actual retained-divisor inputs and exact narrow-law event weights."""
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
import json


def input3(m):
    return [r*m+j for j in range(m) for r in range(3)]


def run(a, word):
    a = list(a)
    W = C = B = 0
    for g in word:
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


def counts(lo, hi):
    odds = hi//2-lo//2
    def below(x):
        return (x+2)//6
    multiples = below(hi)-below(lo)
    return odds, multiples


def band_stream(n, K, H):
    h = (n-1)//2
    while h >= H:
        yield h, h+h//K
        h = K*h//(K+1)


def main():
    audit = dict(literal_divisor_passes=0, literal_complete_histories=0,
                 exact_band_counts=0, exact_product_laws=0,
                 production_band_steps=0)
    for m in range(2, 36):
        x = input3(m)
        inv = sum(x[i] > x[j] for i in range(len(x)) for j in range(i+1, len(x)))
        assert inv == 3*m*(m-1)//2
        Q = sum((a-i)**2 for i, a in enumerate(x))
        assert Q == m*(m-1)*(3*m-1)
        for g in range(3, len(x), 3):
            y, W, _, _ = run(x, [g])
            assert y == x and W == 0
            audit['literal_divisor_passes'] += 1
        y, W, C, B = run(x, list(range(3, len(x), 3))+[1])
        assert y == list(range(len(x))) and W == inv and W <= C <= W+B
        audit['literal_complete_histories'] += 1
    for lo in range(1, 180):
        for length in [1, 2, 3, 4, 7, 11, 22]:
            hi = lo+length
            M, D = counts(lo, hi)
            assert M == sum(g % 2 for g in range(lo, hi))
            assert D == sum(g % 6 == 3 for g in range(lo, hi))
            assert abs(3*D-M) <= 2
            audit['exact_band_counts'] += 1

    # Products use exact rational arithmetic; the logarithmic estimates
    # are checked separately at high precision, not assumed by counting.
    with localcontext() as ctx:
        ctx.prec = 80
        for K in [2, 4, 8]:
            H = 32*K*(K+1)
            for factor in [3, 7, 17, 41]:
                n = 3*H*factor
                probability = Fraction(1)
                hs = []
                word = []
                for lo, hi in band_stream(n, K, H):
                    M, D = counts(lo, hi)
                    assert D > 0 and M >= Fraction(lo, 4*K)
                    probability *= Fraction(D, M)
                    hs.append(lo)
                    word.append(next(g for g in range(lo, hi) if g % 6 == 3))
                length = len(hs)
                assert sum(Fraction(1, h) for h in hs) <= Fraction(K+1, H)
                ratio = probability*3**length
                logratio = (Decimal(ratio.numerator)/Decimal(ratio.denominator)).ln()
                assert -Decimal(24*K*(K+1))/H <= logratio <= Decimal(12*K*(K+1))/H
                beta_inv = Decimal(K+1)/K
                h0 = (n-1)//2
                lower = (Decimal(h0+K+1)/Decimal(H+K+1)).ln()/beta_inv.ln()
                upper = (Decimal(h0)/H).ln()/beta_inv.ln()+1
                assert lower < length <= upper
                audit['exact_product_laws'] += 1
                if K == 2 and factor in [3, 7]:
                    x = input3(n//3)
                    y, W, _, _ = run(x, word)
                    assert y == x and W == 0
                    y, W, _, _ = run(x, word+[1])
                    assert y == list(range(n)) and W == n*(n-3)//6
                    audit['literal_complete_histories'] += 1

        K = 1 << 16
        H = 1 << 272
        assert H >= 24*K*(K+1)
        production = []
        for power in [272, 276, 280]:
            n = 3*(1 << power)
            length = 0
            for lo, hi in band_stream(n, K, H):
                M, D = counts(lo, hi)
                assert abs(3*D-M) <= 2
                assert M*4*K >= lo and D > 0
                assert 12*K*2 <= lo
                assert 3*D*lo >= M*(lo-12*K)
                assert 3*D*lo <= M*(lo+12*K)
                length += 1
                audit['production_band_steps'] += 1
            production.append(dict(n_expression=f'3*2^{power}', high_passes=length))
        gamma = Decimal(3).ln()/(Decimal(K+1)/K).ln()
        # These exact integer inequalities certify the stated ceiling.
        assert pow(K+1, 71999) < 3*pow(K, 71999)
        assert pow(K+1, 72000) > 3*pow(K, 72000)
    result = dict(status='PASS', counts=audit, production=production,
                  gamma=str(gamma), first_excluded_integer_TOTAL_moment=72000,
                  first_excluded_integer_energy_moment=36000,
                  scope='specific-law risk obstruction and persistent-divisor pass lower; not all-word lower')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
