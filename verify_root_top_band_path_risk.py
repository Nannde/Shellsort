"""Independent exact path-polynomial formula and sharp output-risk extrema.

Two descending gaps N/2<=q<h<N have length<=2 chains. Old order constraints
become forced zero swap bits and hard-core exclusions on a path forest.
No registered verifier imports; full original inputs are executed separately.
"""
from collections import Counter
from itertools import permutations
from math import ceil, comb
from pathlib import Path
import json
import random


def convolution(p, q):
    out = [0]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i+j] += a*b
    return out


def binomial_poly(m):
    return [comb(m, k) for k in range(m+1)]


def path_polynomial(length):
    return [comb(length+1-k, k) for k in range(ceil(length/2)+1)]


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
    return tuple(y), w, c


def fixed(y, gap):
    return all(y[i] < y[i+gap] for i in range(len(y)-gap))


def classify(y, h, q):
    n = len(y)
    assert ceil(n/2) <= q < h < n
    assert fixed(y, h) and fixed(y, q)
    m, a = n-q, h-q
    forced = set()
    conflict = []
    for r in range(m-a):
        t = r+a
        lo0, hi0, lo1, hi1 = y[r], y[r+q], y[t], y[t+q]
        assert lo0 < hi1                         # actual old h-order
        if hi0 > hi1:
            forced.add(r)                       # swap-source alone forbidden
        if lo0 > lo1:
            forced.add(t)                       # swap-target alone forbidden
        if hi0 > lo1:
            conflict.append((r, t))              # both swapped forbidden
    adjacency = {r: [] for r in range(m) if r not in forced}
    for r, t in conflict:
        if r in adjacency and t in adjacency:
            adjacency[r].append(t)
            adjacency[t].append(r)
    assert all(len(row) <= 2 for row in adjacency.values())
    unseen = set(adjacency)
    lengths = []
    while unseen:
        start = min(unseen)
        queue = [start]
        unseen.remove(start)
        size = 0
        degree_sum = 0
        while queue:
            r = queue.pop()
            size += 1
            degree_sum += len(adjacency[r])
            for t in adjacency[r]:
                if t in unseen:
                    unseen.remove(t)
                    queue.append(t)
        assert degree_sum == 2*(size-1)
        lengths.append(size)
    return forced, lengths, conflict


def predicted(y, h, q):
    n = len(y)
    forced, lengths, conflict = classify(y, h, q)
    result = binomial_poly(n-h)
    for length in lengths:
        result = convolution(result, path_polynomial(length))
    comparison_count = (n-h)+(n-q)
    return {(w, comparison_count): coefficient for w, coefficient in enumerate(result)}, lengths


def extremal_outputs(n, q):
    m = n-q
    high = [None]*n
    low = [None]*n
    for r in range(m):
        high[r], high[r+q] = 2*r, 2*r+1
        low[r], low[r+q] = m-1-r, n-1-r
    for r in range(m, q):
        high[r] = m+r
        low[r] = r
    assert sorted(high) == sorted(low) == list(range(n))
    return tuple(high), tuple(low)


def explicit_inverse_risk(y, h, q):
    n = len(y)
    m = n-q
    out = Counter()
    for mask in range(1 << m):
        z = list(y)
        for r in range(m):
            if mask >> r & 1:
                z[r], z[r+q] = z[r+q], z[r]
        if not fixed(z, h):
            continue
        yy, w, c = pass_cost(z, q)
        assert yy == y and c == m and w == mask.bit_count()
        out[w] += 1
    return [out[k] for k in range(max(out)+1)]


def main():
    prefixes = actual_inputs = output_laws = 0
    components = forced_vertices = 0
    for n in range(3, 9):
        inputs = list(permutations(range(n)))
        for q in range(ceil(n/2), n):
            for h in range(q+1, n):
                laws = {}
                for x in inputs:
                    z, w0, c0 = pass_cost(x, h)
                    y, w1, c1 = pass_cost(z, q)
                    assert c0+c1 == 2*n-h-q
                    laws.setdefault(y, Counter())[w0+w1, c0+c1] += 1
                    actual_inputs += 1
                for y, actual in laws.items():
                    law, lengths = predicted(y, h, q)
                    assert law == dict(actual)
                    forced, _, _ = classify(y, h, q)
                    forced_vertices += len(forced)
                    components += len(lengths)
                    assert max(w for w, _ in law) == n-h+sum(ceil(length/2) for length in lengths)
                    output_laws += 1
                prefixes += 1
        print(f'N={n}: every top two-gap prefix/output agrees with exact path-risk formula', flush=True)

    extreme_cases = 0
    for n in range(3, 81):
        for q in range(ceil(n/2), n):
            for h in range(q+1, n):
                high, low = extremal_outputs(n, q)
                assert fixed(high, h) and fixed(low, h)
                assert fixed(high, q) and fixed(low, q)
                high_forced, high_lengths, _ = classify(high, h, q)
                low_forced, low_lengths, _ = classify(low, h, q)
                m, a, b = n-q, h-q, n-h
                unavoidable = max(0, 2*a-m)
                assert not high_forced and high_lengths == [1]*m
                assert low_lengths == [1]*unavoidable
                assert len(low_forced) == m-unavoidable
                assert min(m, 2*b) == m-unavoidable
                if n <= 16:
                    assert explicit_inverse_risk(high, h, q) == binomial_poly(m)
                    assert explicit_inverse_risk(low, h, q) == binomial_poly(unavoidable)
                extreme_cases += 1

    rng = random.Random(311)
    large_classifications = 0
    for _ in range(200):
        n = rng.randrange(16, 4097)
        q = rng.randrange(ceil(n/2), n-1)
        h = rng.randrange(q+1, n)
        high, low = extremal_outputs(n, q)
        forced0, sizes0, _ = classify(high, h, q)
        forced1, sizes1, _ = classify(low, h, q)
        assert len(sizes0) == n-q and not forced0
        assert len(sizes1) == max(0, 2*(h-q)-(n-q))
        large_classifications += 1

    result = dict(top_two_gap_prefixes=prefixes,
                  actual_original_input_runs=actual_inputs,
                  exact_output_risk_polynomials=output_laws,
                  classified_path_components=components,
                  classified_forced_zero_variables=forced_vertices,
                  sharp_extremal_output_parameter_cases=extreme_cases,
                  larger_N_linear_classification_cases=large_classifications,
                  passed=True,
                  scope='Uniform exact fixed-output risk law for ceil(N/2)<=q<h<N; no small-risk theorem for lower bands or many nondivisor passes.')
    Path('scratch-root-top-band-path-risk-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
