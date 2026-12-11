"""Exact audit of arbitrary fixed-order ensemble risk ambiguity.

No numerical exponentials: moment identities are checked at rational s>1.
This is not a lower bound on the optimum over all Shellsort words.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import json


def state(bits, d):
    out = []
    for i, bit in enumerate(bits):
        start = 2*d*i
        low = list(range(start, start+d))
        high = list(range(start+d, start+2*d))
        out.extend(high+low if bit else low+high)
    return tuple(out)


def insertion(x, q):
    y = list(x)
    w = c = 0
    for i in range(q, len(x)):
        key, j = y[i], i
        while j >= q:
            c += 1
            if y[j-q] < key:
                break
            y[j] = y[j-q]
            j -= q
            w += 1
        y[j] = key
    return tuple(y), w, c


def distributions(t, d):
    laws = [[], []]
    for bits in product(range(2), repeat=t):
        x = state(bits, d)
        pos = tuple(x.index(a) for a in range(2*d*t))
        laws[sum(bits) % 2].append((bits, x, pos))
    return laws


def marginal(law, selected, part):
    return Counter(tuple(item[part][a] for a in selected) for item in law)


def main():
    rows = []
    position_checks = pair_checks = bit_checks = cost_checks = moment_checks = 0
    for k in range(1, 6):
        t = max(k+1, 3)
        for d in [1, 2, 3, 5]:
            n, q = 2*d*t, 2*d
            laws = distributions(t, d)
            high, low = laws[t % 2], laws[1-t % 2]
            totals_w, totals_c = [[], []], [[], []]
            for parity, law in enumerate(laws):
                for bits, x, pos in law:
                    assert all(x[i] < x[i+q] for i in range(n-q))
                    y, wq, cq = insertion(x, q)
                    assert y == x and wq == 0 and cq == n-q
                    final, w1, c1 = insertion(y, 1)
                    assert final == tuple(range(n))
                    assert w1 == d*d*sum(bits)
                    assert cq+c1 == d*d*sum(bits)+2*n-2*d-1-bits[0]
                    for a in range(n):
                        i, offset = divmod(a, 2*d)
                        expected = 2*d*i+((offset+d) % (2*d) if bits[i] else offset)
                        assert pos[a] == expected
                    cost_checks += 1
                    totals_w[parity].append(w1)
                    totals_c[parity].append(cq+c1)
            # All <=k rank marginals follow analytically from these bit laws.
            for size in range(1, k+1):
                for selected in combinations(range(t), size):
                    assert marginal(laws[0], selected, 0) == marginal(laws[1], selected, 0)
                    bit_checks += 1
            # Entire pair-position laws agree, hence every expected pair-tail.
            for selected in combinations(range(n), 2):
                assert marginal(laws[0], selected, 2) == marginal(laws[1], selected, 2)
                pair_checks += 1
            # Direct higher-order position checks in the smaller instances.
            if n <= 18:
                for size in range(1, k+1):
                    for selected in combinations(range(n), size):
                        assert marginal(laws[0], selected, 2) == marginal(laws[1], selected, 2)
                        position_checks += 1
            assert max(totals_w[t % 2])-max(totals_w[1-t % 2]) == d*d
            assert max(totals_c[t % 2])-max(totals_c[1-t % 2]) == d*d-1
            assert F(sum(totals_w[0]), len(totals_w[0])) == F(t*d*d, 2)
            assert F(sum(totals_w[1]), len(totals_w[1])) == F(t*d*d, 2)
            for s in [F(3, 2), F(2), F(5), F(17)]:
                # s represents exp(theta*d²); evaluated as an exact variable.
                mh = sum(s**sum(bits) for bits, _, _ in high)/len(high)
                ml = sum(s**sum(bits) for bits, _, _ in low)/len(low)
                assert mh == ((1+s)**t+(s-1)**t)/2**t
                assert ml == ((1+s)**t-(s-1)**t)/2**t
                assert mh/ml >= s/t
                moment_checks += 1
            rows.append(dict(k=k, blocks=t, d=d, n=n, gap=q,
                             supportSize=len(high), sameMeanMoves=str(F(t*d*d, 2)),
                             highWorstMoves=t*d*d, lowWorstMoves=(t-1)*d*d,
                             worstMoveDifference=d*d, worstComparisonDifference=d*d-1))
    result = dict(scope='Fixed-order ensemble marginal ambiguity, not a candidate counterexample or optimum lower.',
                  rows=rows, bitMarginalChecks=bit_checks,
                  higherPositionMarginalChecks=position_checks,
                  fullPairPositionChecks=pair_checks, completeWordCostChecks=cost_checks,
                  rationalMomentChecks=moment_checks)
    Path('scratch-root-scaled-parity-risk-audit.json').write_text(
        json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k != 'rows'}))


if __name__ == '__main__':
    main()
