"""Actual source-class upper bounds for truncated Pratt plus odd routers."""
import itertools
import json
import math
import random
from pathlib import Path


def word(A, K):
    n = 1 << A
    gaps = {1}
    for b in range(K+1):
        q = 3**b
        while q < n:
            gaps.add(q)
            q *= 2
    gaps.update((1 << a)-1 for a in range(2, A))
    return sorted(gaps, reverse=True)


def sortpass(values, h):
    x = list(values)
    moves = comparisons = maxinsert = 0
    events = []
    for end in range(h, len(x)):
        j = end
        count = 0
        while j >= h:
            comparisons += 1
            if x[j-h] < x[j]:
                break
            events.append((j-h, j))
            x[j-h], x[j] = x[j], x[j-h]
            j -= h
            count += 1
        moves += count
        maxinsert = max(maxinsert, count)
    return x, moves, comparisons, maxinsert, events


def sortedgap(x, d):
    return all(x[i] < x[i+d] for i in range(len(x)-d))


def source(H):
    return [v for i in range(H) for v in (H+i, i)]


def audit(x, A, K, d, u, v):
    n = len(x)
    Q = word(A, K)
    assert n == 1 << A and sortedgap(x, d)
    total = odd = 0
    preceding_unit = None
    preceding_odd = None
    active = 0
    for q in Q:
        if d == 2 and q % 2:
            if preceding_odd is None:
                assert 3*q >= n
            else:
                assert preceding_odd <= 3*q
        y, moves, comparisons, maxinsert, events = sortpass(x, q)
        assert sortedgap(y, d)
        assert maxinsert <= 8*d and moves <= 8*d*n
        if q % d == 0:
            assert moves == 0 and x == y
        else:
            active += 1
        if preceding_unit is not None:
            conductor = (d-1)*(preceding_unit-1)
            assert preceding_unit <= 7*q
            assert all(j-i < conductor for i, a in enumerate(x)
                       for j in range(i+1, n) if a > x[j])
        if d == 2:
            if q % 2 == 0:
                assert moves == 0 and x == y
            else:
                assert maxinsert <= 1 and moves <= n//2
                endpoints = [i for edge in events for i in edge]
                assert len(set(endpoints)) == len(endpoints)
                odd += 1
                preceding_odd = q
        if math.gcd(q, d) == 1 and q+1 & q == 0 and (q+1).bit_length() % 2 == 0:
            # q=2^a-1 with odd a; includes the final q=1.
            preceding_unit = q
        x = y
        total += moves
    assert x == list(range(n))
    assert active <= u*(K+1)+(v+1)*A
    assert total <= 8*d*n*(u*(K+1)+(v+1)*A)
    if d == 2:
        assert total <= n*odd//2 and odd <= A+K+1
    return total, len(Q), odd


def main():
    rng = random.Random(61200)
    source_inputs = passes = even_samples = dyadic_refinements = 0
    # Exhaustive parity-sorted inputs at n=8, not only the alternating source.
    for evens in itertools.combinations(range(8), 4):
        odds = sorted(set(range(8))-set(evens))
        x = [v for pair in zip(evens, odds) for v in pair]
        _, count, _ = audit(x, 3, 2, 2, 1, 0)
        source_inputs += 1
        passes += count
        even_samples += 1
    for A in range(3, 10):
        n = 1 << A
        K = max(1, int(A/math.log2(A)))
        for u, v in ((1,0), (0,1), (2,0), (1,1), (3,0), (0,2), (2,1), (1,2), (3,1)):
            d = 2**u*3**v
            for _ in range(8):
                x = rng.sample(range(n), n)
                x, _, _, _, _ = sortpass(x, d)
                _, count, _ = audit(x, A, K, d, u, v)
                source_inputs += 1
                passes += count
        x = source(n//2)
        _, count, _ = audit(x, A, K, 2, 1, 0)
        source_inputs += 1
        passes += count
        dyadic_refinements += 1
    result = dict(actual_sorted_source_inputs=source_inputs,
                  actual_complete_passes=passes,
                  exhaustive_n8_parity_refinements=even_samples,
                  original_DH_mixed_word_trajectories=dyadic_refinements,
                  fixed_Pratt_sortedness_classes=9,
                  all_checks_passed=True)
    Path('scratch-agent-mixed-router-sorted-source-upper-audit-61.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
