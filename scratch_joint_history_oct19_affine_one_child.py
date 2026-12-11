"""Literal arbitrary-order finite AS5--AS8 check, independent research."""
from itertools import permutations
from random import Random


def tree_height(order):
    if not order:
        return 0
    priority = {a: i for i, a in enumerate(order)}
    def solve(sites):
        if not sites:
            return 0
        root = min(range(len(sites)), key=lambda k: priority[sites[k]])
        return 1+max(solve(sites[:root]), solve(sites[root+1:]))
    return solve(sorted(order))


def check(q, order, exhaustive_edges=False):
    x = [2*(q-1-i) for i in range(q)]
    x += [2*(q-1-i)+1 for i in range(q)]
    source_origin = sink_origin = 0
    m, constant, parity = q, 2*(q-1), 1
    active = moves = left = right = zero = 0
    seen = set()
    for absolute in order:
        a = absolute-(sink_origin-source_origin)
        success = m > 0 and 0 <= a < m and 2*a-parity > 0
        expected = ({source_origin+i for i in range(m-a)}
                    if success else set())
        actual = set()
        gap = q+absolute
        # This is the actual complete insertion pass on all 2q positions.
        for i in range(gap, 2*q):
            j = i
            while j >= gap and x[j-gap] > x[j]:
                assert j == i
                actual.add(j-gap)
                x[j-gap], x[j] = x[j], x[j-gap]
                moves += 1
                j -= gap
        assert actual == expected, (q, order, absolute, m, a, parity)
        seen.add(absolute)
        if success:
            active += 1
            if 2*a < m:
                sink_origin += 2*a
                constant += -2*a+parity
                parity = -parity
                m -= 2*a
                right += 1
                zero += int(a == 0)
            elif 2*a > m:
                shift = m-a
                source_origin += shift
                sink_origin += shift
                constant -= 2*shift
                m = 2*a-m
                left += 1
            else:
                m = 0
        for i in range(m):
            assert x[source_origin+i] == constant-2*i
            assert x[q+sink_origin+i] == constant-2*i+parity
        if exhaustive_edges:
            # Independent all-future-edge assertion, beyond the current phase.
            for b in range(1, q):
                local = b-(sink_origin-source_origin)
                predicted = (m > 0 and 0 <= local < m
                             and 2*local-parity > 0)
                edges = ({source_origin+i for i in range(m-local)}
                         if predicted else set())
                literal = {i for i in range(q-b) if x[i] > x[q+i+b]}
                assert literal == edges
                if b in seen:
                    assert not literal
    assert active <= tree_height(order)
    assert moves <= q*tree_height(order)
    return len(order), moves, active, left, right, zero


def main():
    totals = [0]*7
    for q in range(2, 9):
        for order in permutations(range(1, q)):
            row = check(q, order, True)
            totals[0] += 1
            for j, v in enumerate(row, 1):
                totals[j] += v
    rng = Random(19101920)
    for q in (16, 32, 64, 128, 256, 512):
        for _ in range(120):
            order = rng.sample(range(1, q), rng.randrange(q))
            row = check(q, order, q <= 32)
            totals[0] += 1
            for j, v in enumerate(row, 1):
                totals[j] += v
    print(dict(zip(('histories', 'passes', 'successes', 'active_phases',
                    'left_children', 'right_children', 'zero_pivots'), totals)))
    print('AS5--AS8 actual finite full-bank recursion and Cartesian price PASS')


if __name__ == '__main__':
    main()
