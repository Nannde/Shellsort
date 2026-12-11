"""Independent state search and literal ordinary-input compiler audit."""
from collections import deque
from heapq import heappop, heappush
from itertools import permutations, product
from pathlib import Path
import json
import random
from scratch_root_oct28_optimal_matching_macro import solve, recursive_baseline


def closure(S, h, n):
    T = set(S) | {h}
    T = {i for i in T if i < n}
    while True:
        U = T | {a+b for a in T for b in T if a+b < n}
        if U == T:
            return frozenset(T)
        T = U


def all_states(n):
    paths = {frozenset({0}): []}
    queue = deque(paths)
    while queue:
        S = queue.popleft()
        for g in range(1, n):
            T = closure(S, g, n)
            if T not in paths:
                paths[T] = paths[S]+[g]
                queue.append(T)
    return paths


def independent_price(n, g, S):
    if g >= n or g in S:
        return 0
    heap = [(0, 0, S)]
    dist = {S: 0}
    serial = 0
    while heap:
        price, _, T = heappop(heap)
        if price != dist[T]:
            continue
        if g in T:
            return price
        for h in range(g, n, g):
            if h in T or any(k < n and k not in T for k in (2*h, 3*h)):
                continue
            U = closure(T, h, n)
            cost = price+n-h
            if cost < dist.get(U, float('inf')):
                dist[U] = cost
                serial += 1
                heappush(heap, (cost, serial, U))
    raise AssertionError('missing completion')


def run_pass(x, g, matching=False):
    a = list(x)
    W = C = 0
    used = set()
    for i in range(g, len(a)):
        j = i
        while j >= g:
            C += 1
            if a[j-g] <= a[j]:
                break
            if matching:
                assert j-g not in used and j not in used
                used.update((j-g, j))
            a[j-g], a[j] = a[j], a[j-g]
            W += 1
            j -= g
    B = max(0, len(a)-g)
    if matching:
        assert 2*C <= 3*B and W+C+B <= 3*B
    return a, W, C, B


def check_macro(x, n, g, S, row):
    y, directW, _, _ = run_pass(x, g)
    a = list(x)
    W = C = B = 0
    T = S
    for h in row['word']:
        assert h % g == 0 and h not in T
        assert all(k >= n or k in T for k in (2*h, 3*h))
        for k in (2*h, 3*h):
            assert all(a[i] <= a[i+k] for i in range(n-k))
        a, w, c, b = run_pass(a, h, True)
        W += w; C += c; B += b
        T = closure(T, h, n)
    assert a == y and W <= directW and B == row['scans']
    assert T == closure(S, g, n)
    assert 2*C <= 3*B and W+C+B <= 3*B
    return len(row['word'])


def main():
    counts = dict(states=0, exact_prices=0, literal_macros=0, matching_passes=0,
                  ordinary_histories=0, binary_histories=0, word_boundaries=0)
    for n in range(2, 13):
        paths = all_states(n)
        counts['states'] += len(paths)
        for S in paths:
            for g in range(1, n+1):
                row = solve(n, g, S)
                assert row['status'] == 'OPTIMAL'
                assert row['scans'] == independent_price(n, g, S)
                counts['exact_prices'] += 1

    for n in range(2, 8):
        for prefix in [[], [n-1], [2], [3, 2], [n+1, 2, 3, 2]]:
            S = frozenset({0})
            for h in prefix:
                S = closure(S, h, n)
            rows = {g: solve(n, g, S) for g in range(1, n+1)}
            for original in permutations(range(n)):
                x = list(original)
                for h in prefix:
                    x = run_pass(x, h)[0]
                for g, row in rows.items():
                    counts['matching_passes'] += check_macro(x, n, g, S, row)
                    counts['literal_macros'] += 1

    rng = random.Random(281029)
    whole_words = [[5, 1], [3, 7, 2, 3, 1], [11, 8, 2, 6, 1, 1]]
    for original in [list(p) for p in product((0, 1), repeat=9)] + [rng.sample(range(9), 9) for _ in range(400)]:
        binary = len(set(original)) <= 2
        counts['binary_histories' if binary else 'ordinary_histories'] += len(whole_words)
        for word in whole_words:
            x = y = original
            S = frozenset({0})
            directW = compiledW = 0
            for g in word:
                row = solve(9, g, S)
                counts['matching_passes'] += check_macro(x, 9, g, S, row)
                for h in row['word']:
                    x, w, _, _ = run_pass(x, h, True)
                    compiledW += w
                y, w, _, _ = run_pass(y, g)
                directW += w
                assert x == y and compiledW <= directW
                S = closure(S, g, 9)
                counts['word_boundaries'] += 1
            assert x == sorted(original)

    exampleS = closure({0}, 5, 9)
    example = solve(9, 1, exampleS)
    baseline = recursive_baseline(9, 1, exampleS)
    assert example['scans'] == 29 < sum(9-h for h in baseline) == 30
    # Unequal runner lengths: prices are N-kg, not a rounded chain length.
    scaled = []
    for n, g in [(26, 3), (27, 3), (28, 3), (35, 4)]:
        S = closure({0}, 5*g, n)
        row = solve(n, g, S)
        assert row['scans'] == independent_price(n, g, S)
        for _ in range(20):
            x = run_pass(rng.sample(range(n), n), 5*g)[0]
            counts['matching_passes'] += check_macro(x, n, g, S, row)
            counts['literal_macros'] += 1
        scaled.append(dict(n=n, g=g, **row))
    assert solve(12, 1, frozenset({0}), state_limit=1)['status'] == 'UNKNOWN'
    result = dict(status='PASS', counts=counts, example=dict(n=9, prefix=[5], target=1,
                  optimum=example, baseline=baseline, baseline_scans=30), unequal_runners=scaled,
                  scope='Exact finite macro optima and actual endpoints; no asymptotic extrapolation')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
