"""Independent all-N/all-gap finite sandwich and fixed-gap sharp leading term.

Exact two-list lcm-relaxation upper, random old-chain block-order lower,
actual pass maxima on small parameters, explicit conditional-expectation
block witness and whole-prefix reverse lift. No frozen verifier imports.
"""
from functools import lru_cache
from math import comb, gcd
from pathlib import Path
import json
import random


def capacity(n, q):
    if q >= n:
        return 0
    a, t = divmod(n, q)
    return (q-t)*comb(a, 2)+t*comb(a+1, 2)


def sandwich(n, h, q):
    g = gcd(h, q)
    k = h//g
    lcm = k*q
    eligible = capacity(n, q)-capacity(n, lcm)
    bonus_twice = 0
    local_upper = 0
    for r in range(min(n, q)):
        length = len(range(r, n, q))
        a, t = divmod(length, k)
        bonus_twice += (a+1)*comb(t, 2)+a*comb(k-t, 2)
        # Old138 local source ceiling sum_(s=1)^(k-1) s*n_s*(n_s+1)/2,
        # computed by two arithmetic-series sums; no iteration over lcm.
        local_upper += comb(a+1, 2)*(k*(k-1)//2)
        local_upper += (a+1)*(t*(t-1)//2)
    assert eligible+bonus_twice == 2*local_upper
    assert 2*bonus_twice <= n*(k-1)
    return eligible, bonus_twice, local_upper


def runpass(x, q):
    y = list(x)
    w = c = 0
    for end in range(q, len(y)):
        key = y[end]
        j = end
        while j >= q:
            c += 1
            if y[j-q] < key:
                break
            y[j] = y[j-q]
            j -= q
            w += 1
        y[j] = key
    return tuple(y), w, c


def pair_count_matrix(n, h, q):
    nonempty = min(n, h)
    matrix = [[0]*nonempty for _ in range(nonempty)]
    for u in range(n):
        for v in range(u+q, n, q):
            if u % h != v % h:
                # If chain of v is ranked BELOW chain of u, pair inverted.
                matrix[v % h][u % h] += 1
    return matrix


def conditional_block_source(n, h, q):
    matrix = pair_count_matrix(n, h, q)
    remaining = set(range(min(n, h)))
    order = []
    while remaining:
        # Conditional expectation: choose next lowest-rank whole oldlist.
        # It pays its matrix row versus all remaininglists; the as-yet
        # unranked crosspairs continue with half expectation.
        scores = {r: sum(matrix[r][s]-matrix[s][r] for s in remaining if s != r)
                  for r in remaining}
        chosen = max(remaining, key=lambda r: (scores[r], -r))
        assert scores[chosen] >= 0
        remaining.remove(chosen)
        order.append(chosen)
    x = [None]*n
    rank = 0
    for r in order:
        for i in range(r, n, h):
            x[i] = rank
            rank += 1
    eligible, bonus_twice, upper = sandwich(n, h, q)
    _, moves, comparisons = runpass(x, q)
    assert moves*2 >= eligible and moves <= upper
    assert all(x[i] < x[i+h] for i in range(max(0, n-h)))
    original = x[:]
    for r in range(min(n, h)):
        positions = list(range(r, n, h))
        for i, value in zip(positions, reversed([x[i] for i in positions])):
            original[i] = value
    y, first_w, first_c = runpass(original, h)
    assert y == tuple(x) and first_w == first_c == capacity(n, h)
    return moves, comparisons, x


def exact_maximum(n, h, q):
    lengths = tuple(len(range(r, n, h)) for r in range(min(n, h)))

    @lru_cache(None)
    def dp(a):
        if a == lengths:
            return 0
        low = {r+h*k for r, count in enumerate(a) for k in range(count)}
        maximum = 0
        for r, count in enumerate(a):
            if count == lengths[r]:
                continue
            v = r+h*count
            reward = v//q-sum(i in low for i in range(v % q, v, q))
            nxt = list(a)
            nxt[r] += 1
            maximum = max(maximum, reward+dp(tuple(nxt)))
        return maximum
    value = dp((0,)*len(lengths))
    return value, dp.cache_info().currsize


def main():
    formula_checks = sources = dp_cases = dp_states = 0
    for n in range(0, 25):
        for h in range(1, n+3):
            for q in range(1, n+3):
                eligible, bonus_twice, upper = sandwich(n, h, q)
                if n <= 12 or (h <= 6 and q <= 7):
                    actual, states = exact_maximum(n, h, q)
                    assert (eligible+1)//2 <= actual <= upper
                    dp_cases += 1
                    dp_states += states
                if n <= 18:
                    conditional_block_source(n, h, q)
                    sources += 1
                formula_checks += 1
        if n in (12, 18, 24):
            print(f'N<={n}: all gaps, sharp lcm-relaxation formulas and actual maxima passed', flush=True)
    rng = random.Random(317)
    large_cases = 0
    for _ in range(180):
        n = rng.randrange(25, 180)
        h = rng.randrange(1, n+3)
        q = rng.randrange(1, n+3)
        conditional_block_source(n, h, q)
        large_cases += 1
    asymptotic_rows = []
    for h, q in ((3,2), (5,3), (7,5), (8,6), (9,7), (4,12)):
        for multiplier in (10, 100, 1000, 10**6):
            n = h*q*multiplier
            eligible, bonus_twice, upper = sandwich(n, h, q)
            g = gcd(h, q)
            coefficient = (h-g)/(4*h*q)
            # N divisiblebyh/q so the leading eligible capacity difference
            # has EXACT cancellation of the -N/2 terms.
            assert 2*h*q*eligible == n*n*(h-g)
            assert 2*bonus_twice <= n*(h//g-1)
            asymptotic_rows.append(dict(N=n, h=h, q=q,
                                        leading_coefficient=coefficient,
                                        lower_twice=eligible, upper=upper,
                                        error_twice=bonus_twice))
    result = dict(all_finite_parameter_formula_checks=formula_checks,
                  explicit_conditional_expectation_block_sources=sources,
                  larger_actual_block_and_paid_prefix_sources=large_cases,
                  independent_exact_max_DP_cases=dp_cases,
                  independent_exact_DP_states=dp_states,
                  sharp_fixed_gap_leading_examples=asymptotic_rows,
                  passed=True,
                  scope='Uniform one-pass Fix(h) sandwich for arbitrary N,h,q and exact fixed-gap quadratic leading coefficient; does not prove exact finite block optimality or long-word common-source packing.')
    Path('scratch-root-arbitrary-gap-pair-sandwich-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k != 'sharp_fixed_gap_leading_examples'}, ensure_ascii=False))


if __name__ == '__main__':
    main()
