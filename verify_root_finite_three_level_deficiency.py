"""Independent all-finite-length extension of the sharp three-level theorem.

N<=3q, q<h<2q. Gcd classes can have unequal lengths, so deficiency has two
separate boundary activation counts. No imports from registered verifiers.
"""
from functools import lru_cache
from math import gcd
from pathlib import Path
import json
import random


def formula(n, h, q):
    g = gcd(h, q)
    u = max(0, n-q)+max(0, n-2*q)
    first = min(g, max(0, n-h-q+g))
    second = max(0, n-3*q+g)
    d = first+second
    ah = max(0, n-h)+max(0, n-2*h)
    return u, d, ah


def coprime_clock(n, h, q):
    assert gcd(h, q) == 1 and q < h < 2*q and 0 <= n <= 3*q
    if n <= q:
        return list(range(n))
    p = h+q
    if n < p:
        v = n-q
    elif n < 3*q:
        v = n-2*q
    else:
        v = 2*q-h
    inverse = pow(h, -1, p)
    scores = [((i-v)*inverse) % p for i in range(n)]
    order = sorted(range(n), key=lambda i: (scores[i], i))
    x = [0]*n
    for rank, i in enumerate(order):
        x[i] = rank
    assert all(x[i] < x[i+h] for i in range(max(0, n-h)))
    return x


def general_clock(n, h, q):
    g = gcd(h, q)
    x = [None]*n
    offset = 0
    class_deficits = []
    for r in range(min(g, n)):
        positions = list(range(r, n, g))
        m = len(positions)
        local = coprime_clock(m, h//g, q//g)
        for i, rank in zip(positions, local):
            x[i] = offset+rank
        offset += m
        class_deficits.append(int(m >= (h+q)//g)+int(m == 3*q//g))
    assert offset == n
    return x, sum(class_deficits)


def pass_cost(x, q):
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
    return y, w, c


def check_actual(n, h, q):
    x, class_d = general_clock(n, h, q)
    u, d, ah = formula(n, h, q)
    assert class_d == d
    assert sorted(x) == list(range(n))
    assert all(x[i] < x[i+h] for i in range(max(0, n-h)))
    y, w, c = pass_cost(x, q)
    assert (w, c) == (u-d, u)
    assert all(y[i] < y[i+q] for i in range(max(0, n-q)))
    original = x[:]
    for r in range(min(h, n)):
        sites = list(range(r, n, h))
        for i, rank in zip(sites, reversed([x[i] for i in sites])):
            original[i] = rank
    entering, first_w, first_c = pass_cost(original, h)
    assert entering == x and first_w == first_c == ah
    assert (first_w+w, first_c+c) == (ah+u-d, ah+u)
    return n


def independent_maxima(n, h, q):
    # Joint tuple stores separate optima W, C, W+C. A single traversal of
    # h-chain ideal states is enough; transitions use direct low-rank counts.
    lengths = tuple(len(range(r, n, h)) for r in range(min(h, n)))

    @lru_cache(None)
    def dp(a):
        if a == lengths:
            return 0, 0, 0
        low = {r+h*k for r, count in enumerate(a) for k in range(count)}
        best = [-1, -1, -1]
        for r, count in enumerate(a):
            if count == lengths[r]:
                continue
            v = r+h*count
            smaller_before = sum(i in low for i in range(v % q, v, q))
            w = v//q-smaller_before
            c = w+int(smaller_before > 0)
            nxt = list(a)
            nxt[r] += 1
            future = dp(tuple(nxt))
            for j, gain in enumerate((w, c, w+c)):
                best[j] = max(best[j], gain+future[j])
        return tuple(best)
    values = dp((0,)*len(lengths))
    return values, dp.cache_info().currsize


def main():
    actual_cases = actual_positions = unequal_classes = 0
    for q in range(2, 31):
        for h in range(q+1, 2*q):
            for n in range(3*q+1):
                actual_positions += check_actual(n, h, q)
                actual_cases += 1
                unequal_classes += int(n % gcd(h, q) != 0)
        if q in (6, 15, 30):
            print(f'q<={q}: all finite lengths and actual W/C common sources passed', flush=True)
    dp_cases = dp_states = 0
    for q in range(2, 7):
        for h in range(q+1, 2*q):
            for n in range(3*q+1):
                values, states = independent_maxima(n, h, q)
                u, d, ah = formula(n, h, q)
                assert values == (u-d, u, 2*u-d)
                dp_cases += 1
                dp_states += states
        print(f'q<={q}: independent exact W/C/joint maxima passed for allN', flush=True)
    rng = random.Random(313)
    large_cases = 0
    for _ in range(300):
        q = rng.randrange(31, 4097)
        h = rng.randrange(q+1, 2*q)
        n = rng.randrange(3*q+1)
        actual_positions += check_actual(n, h, q)
        large_cases += 1
    result = dict(all_finite_length_actual_source_cases=actual_cases,
                  unequal_gcd_class_source_cases=unequal_classes,
                  actual_source_positions=actual_positions,
                  larger_parameter_actual_source_cases=large_cases,
                  independent_W_C_joint_max_DP_cases=dp_cases,
                  independent_DP_states=dp_states,
                  passed=True,
                  formula='U=(N-q)+ +(N-2q)+; D=min(g,(N-h-q+g)+)+(N-3q+g)+; maxW=U-D,maxC=U; q<h<2q,0<=N<=3q',
                  scope='Exact finite entry-class pass and paid two-pass maxima; arbitrary larger chain counts and long-word joint budgets remain open.')
    Path('scratch-root-finite-three-level-deficiency-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
