"""Independent full-word ordinary numeric replay and padding-law audit.

Compiles only the NEW standalone C++ insertion reference. Imports392's
frozen DP as algorithm under test, without its mutating __main__ driver.
"""
from pathlib import Path
from fractions import Fraction
from random import Random
import json
import subprocess
import tempfile
from scratch_root_coupled_greedy_matching_rank_credit import expected_rank_credit

ROOT = Path(__file__).resolve().parent


def numeric_realization(code):
    rank = code.count(0)
    lo, hi = 0, rank + 1
    x = []
    for c in code:
        if c == 0:
            x.append(lo)
            lo += 1
        elif c == 1:
            x.append(rank)
        else:
            x.append(hi)
            hi += 1
    assert sorted(x) == list(range(len(x)))
    return x, rank


def numeric_run(x, rank, H, word):
    a = list(x)
    alpha = beta = 0
    route = [a.index(rank)]
    for d in word:
        h = H + d
        for i in range(h, len(a)):
            key = a[i]
            j = i
            while j >= h and a[j-h] > key:
                old = a[j-h]
                alpha += old == rank
                beta += key == rank
                if old == rank:
                    route.append(j)
                if key == rank:
                    route.append(j-h)
                a[j] = old
                j -= h
            a[j] = key
    return alpha, beta, route


def main():
    with tempfile.TemporaryDirectory(prefix='shell393-') as td:
        exe = Path(td) / 'ordinary-counter.exe'
        subprocess.run(['g++', '-O3', '-std=c++17',
                        str(ROOT / 'scratch-root-rank-credit-three-halves-counter.cpp'),
                        '-o', str(exe)], check=True, capture_output=True, text=True)
        p = subprocess.run([str(exe)], check=True, capture_output=True, text=True)
    rows = [json.loads(line) for line in p.stdout.splitlines()]
    expected = {8: (40320, 58240, 17920, 223900, [0,23023,16674,623]),
                10: (3628800, 5459184, 1830384, 25087968,
                     [0,1939356,1550268,137419,1750,7])}
    dpchecks = 0
    for row in rows:
        H = row['H']
        words, alpha, beta, moves, hist = expected[H]
        assert (row['words'], row['alphaSum'], row['betaSum'], row['wholeMovesSum']) == (words, alpha, beta, moves)
        assert row['alphaHistogram'] == hist + [0] * (H+1-len(hist))
        assert sum(hist) == words
        assert sum(i*n for i,n in enumerate(hist)) == alpha
        assert alpha-beta == words
        rank = row['rank']
        code = [0 if v < rank else 1 if v == rank else 2 for v in row['input']]
        for state, target in [(code, Fraction(alpha, words)),
                              ([2-c for c in code[::-1]], Fraction(beta, words))]:
            pos = state.index(1)
            mask = sum(1 << i for i,c in enumerate(state) if c == 0)
            r = expected_rank_credit(H, mask, pos)
            assert r['status'] == 'exact'
            assert Fraction(r['expectedLargerRankCredit']) == target
            dpchecks += 1
    assert Fraction(rows[1]['alphaSum'],rows[1]['words']) == Fraction(3,2) + Fraction(37,8400)
    base = [int(c) for c in '12022200002222200000']
    bx, rank = numeric_realization(base)
    assert rank == 10
    rng = Random(393)
    histories = padding_dp_checks = 0
    for q in [1,2,3,5]:
        for extra in [0,1,5]:
            H = 9*q+1+extra
            code = [0] * H + [2] * H
            for i in range(10):
                code[q*i] = base[i]
                code[H+q*i] = base[10+i]
            x, marked = numeric_realization(code)
            assert marked == H
            mask = sum(1 << i for i,c in enumerate(code) if c == 0)
            r = expected_rank_credit(H, mask, code.index(1), timeout_seconds=15)
            assert r['status'] == 'exact' and Fraction(r['expectedLargerRankCredit']) == Fraction(12637,8400)
            assert r['memoStates'] == 101
            padding_dp_checks += 1
            for _ in range(80):
                word = list(range(H))
                rng.shuffle(word)
                restricted = [d//q for d in word if d%q == 0 and d//q < 10]
                aa, bb, route = numeric_run(x, marked, H, word)
                a0,b0,r0 = numeric_run(bx,rank,10,restricted)
                embed = lambda pos: q*pos if pos < 10 else H+q*(pos-10)
                assert (aa,bb,route) == (a0,b0,list(map(embed,r0)))
                histories += 1
    audit = dict(scope='Finite ordinary ALL-word counter and analytic inert-padding law; no general constant upper or unbounded growth',
                 leanVerified=False,
                 independentOrdinaryAllWordHistories=sum(r['words'] for r in rows),
                 fullWordReports=rows, exactCounterAndReflectedDPChecks=dpchecks,
                 exactEmbeddedDPChecks=padding_dp_checks,
                 sameWordEmbeddedNumericRouteChecks=histories,
                 counterExpectation='12637/8400', excessOverThreeHalves='37/8400',
                 allHClaim='Every H>=10 has an attaining central rank-H state with this SAME distribution, not increasing expectation')
    (ROOT / 'scratch-root-rank-credit-three-halves-boundary-audit.json').write_text(
        json.dumps(audit, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(audit, ensure_ascii=False))


if __name__ == '__main__':
    main()
