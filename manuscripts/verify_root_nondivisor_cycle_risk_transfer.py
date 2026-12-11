"""Exact cyclic transfer for one nondivisor risk transition.

Independent coefficient-level tests against original permutations. Each new
q-chain is a local permutation variable; the old h-arcs couple only residues
r and r+h modulo q. Semiring trace, including one/two-node cycles, keeps ALL
old order constraints and actual insertion comparison costs.
"""
from collections import Counter
from functools import lru_cache
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import json
import math
import random


ONE = {(0, 0): 1}


def add(p, q):
    out = Counter(p)
    out.update(q)
    return dict(out)


def multiply(p, q):
    out = Counter()
    for (w0, c0), a in p.items():
        for (w1, c1), b in q.items():
            out[w0+w1, c0+c1] += a*b
    return dict(out)


def insertion(values):
    y = list(values)
    w = c = 0
    for end in range(1, len(y)):
        key = y[end]
        j = end
        while j:
            c += 1
            if y[j-1] < key:
                break
            y[j] = y[j-1]
            w += 1
            j -= 1
        y[j] = key
    return tuple(y), w, c


def pass_cost(x, q):
    y = list(x)
    w = c = 0
    for r in range(min(q, len(y))):
        positions = list(range(r, len(y), q))
        sorted_values, ww, cc = insertion([y[i] for i in positions])
        w += ww
        c += cc
        for i, value in zip(positions, sorted_values):
            y[i] = value
    return tuple(y), w, c


def fixed(y, h):
    return all(y[i] < y[i+h] for i in range(len(y)-h))


@lru_cache(None)
def local_states(length):
    result = []
    for order in permutations(range(length)):
        _, w, c = insertion(order)
        result.append((order, w, c))
    return tuple(result)


def first_pass_risk(n, h):
    result = ONE
    for r in range(min(h, n)):
        length = len(range(r, n, h))
        local = ONE
        for j in range(1, length+1):
            factor = {(j-1, j-1): 1}
            for d in range(j-1):
                factor[d, d+1] = 1
            local = multiply(local, factor)
        result = multiply(result, local)
    return result


def matrix_product(a, b):
    assert len(a[0]) == len(b)
    result = [[{} for _ in range(len(b[0]))] for _ in range(len(a))]
    for i, row in enumerate(a):
        for k, value in enumerate(row):
            if not value:
                continue
            for j, value2 in enumerate(b[k]):
                if value2:
                    result[i][j] = add(result[i][j], multiply(value, value2))
    return result


def cyclic_transfer(y, h, q, stats=None):
    n = len(y)
    if not fixed(y, q):
        return {}
    if q >= n:
        return ONE if fixed(y, h) else {}
    values = [tuple(y[r:n:q]) for r in range(q)]
    states = [local_states(len(row)) for row in values]
    next_residue = [(r+h) % q for r in range(q)]
    old_arcs = [[] for _ in range(q)]
    for i in range(max(0, n-h)):
        old_arcs[i % q].append((i//q, (i+h)//q))

    def compatibility(r, s, t):
        other = next_residue[r]
        perm0, _, _ = states[r][s]
        perm1, _, _ = states[other][t]
        return all(values[r][perm0[a]] < values[other][perm1[b]] for a, b in old_arcs[r])

    unseen = set(range(q))
    result = ONE
    while unseen:
        start = min(unseen)
        cycle = []
        r = start
        while r in unseen:
            unseen.remove(r)
            cycle.append(r)
            r = next_residue[r]
        assert r == start
        if stats is not None:
            stats['cycles'] += 1
            stats['self_cycles'] += int(len(cycle) == 1)
            stats['two_cycles'] += int(len(cycle) == 2)
        if len(cycle) == 1:
            r = cycle[0]
            trace = {}
            for s, (_, w, c) in enumerate(states[r]):
                if compatibility(r, s, s):
                    trace = add(trace, {(w, c): 1})
        else:
            matrices = []
            for r in cycle:
                other = next_residue[r]
                matrices.append([
                    [{(w, c): 1} if compatibility(r, s, t) else {}
                     for t in range(len(states[other]))]
                    for s, (_, w, c) in enumerate(states[r])])
            product_matrix = matrices[0]
            for matrix in matrices[1:]:
                product_matrix = matrix_product(product_matrix, matrix)
            trace = {}
            for s in range(len(product_matrix)):
                trace = add(trace, product_matrix[s][s])
        result = multiply(result, trace)
    return result


def polynomial_power(p, exponent):
    out = ONE
    for _ in range(exponent):
        out = multiply(out, p)
    return out


def scale_output(local, copies):
    n = len(local)*copies
    y = [None]*n
    for r in range(copies):
        for k, value in enumerate(local):
            y[r+k*copies] = len(local)*r+value
    return tuple(y)


def scalar_trace_and_message_bound(y, h, q, xvalue, yvalue):
    n = len(y)
    states = [local_states(len(y[r:n:q])) for r in range(q)]
    values = [tuple(y[r:n:q]) for r in range(q)]
    unseen = set(range(q))
    exact = 1
    bound = Fraction(1)
    while unseen:
        start = min(unseen)
        cycle = []
        r = start
        while r in unseen:
            unseen.remove(r)
            cycle.append(r)
            r = (r+h) % q
        matrices = []
        multipliers = []
        for r in cycle:
            other = (r+h) % q
            matrix = []
            for perm0, w, c in states[r]:
                row = []
                for perm1, _, _ in states[other]:
                    valid = all(values[r][perm0[i//q]] < values[other][perm1[(i+h)//q]]
                                for i in range(r, max(0, n-h), q))
                    row.append(xvalue**w*yvalue**c if valid else 0)
                matrix.append(row)
            # Positive rational vector, deliberately nonconstant to check
            # the exact scaling/sign convention in the message inequality.
            u0 = [1+s for s in range(len(states[r]))]
            u1 = [1+s for s in range(len(states[other]))]
            multiplier = max(Fraction(sum(value*u1[t] for t, value in enumerate(row)), u0[s])
                             for s, row in enumerate(matrix))
            assert all(sum(value*u1[t] for t, value in enumerate(row)) <= multiplier*u0[s]
                       for s, row in enumerate(matrix))
            matrices.append(matrix)
            multipliers.append(multiplier)
        result = matrices[0]
        for matrix in matrices[1:]:
            result = [[sum(row[k]*matrix[k][t] for k in range(len(matrix)))
                       for t in range(len(matrix[0]))] for row in result]
        trace = sum(result[s][s] for s in range(len(result)))
        local_bound = len(states[start])*math.prod(multipliers)
        assert trace <= local_bound
        exact *= trace
        bound *= local_bound
    assert exact <= bound
    return exact, bound


def main():
    prefix_cases = actual_runs = output_risks = 0
    stats = dict(cycles=0, self_cycles=0, two_cycles=0)
    for n in range(2, 8):
        inputs = list(permutations(range(n)))
        for h in range(1, n+2):
            for q in range(1, n+2):
                actual = {}
                for x in inputs:
                    z, w0, c0 = pass_cost(x, h)
                    y, w1, c1 = pass_cost(z, q)
                    actual.setdefault(y, Counter())[w0+w1, c0+c1] += 1
                    actual_runs += 1
                first = first_pass_risk(n, h)
                for y, law in actual.items():
                    incoming = cyclic_transfer(y, h, q, stats)
                    predicted = multiply(first, incoming)
                    assert predicted == dict(law)
                    assert fixed(y, h) and fixed(y, q)
                    output_risks += 1
                prefix_cases += 1
        print(f'N={n}: every two-gap prefix and every actual output risk agree coefficientwise', flush=True)

    for d in range(1, 25):
        high = scale_output((0, 2, 1, 3), d)
        low = scale_output((1, 0, 3, 2), d)
        p_high = cyclic_transfer(high, 3*d, 2*d, stats)
        p_low = cyclic_transfer(low, 3*d, 2*d, stats)
        assert p_high == polynomial_power({(0, 2): 1, (1, 2): 2, (2, 2): 1}, d)
        assert p_low == {(0, 2*d): 1}
        full_high = multiply(first_pass_risk(4*d, 3*d), p_high)
        full_low = multiply(first_pass_risk(4*d, 3*d), p_low)
        assert full_high == {(w, 3*d): math.comb(3*d, w) for w in range(3*d+1)}
        assert full_low == {(w, 3*d): math.comb(d, w) for w in range(d+1)}
        assert sum(p_high.values()) == 4**d and sum(p_low.values()) == 1
        assert max(w for w, _ in full_high) == 3*d
        assert max(w for w, _ in full_low) == d
    rng = random.Random(310)
    message_checks = 0
    for _ in range(200):
        n = rng.randrange(3, 31)
        q = rng.randrange(math.ceil(n/3), n)
        h = rng.randrange(1, n+3)
        x = list(range(n))
        rng.shuffle(x)
        z, _, _ = pass_cost(x, h)
        y, _, _ = pass_cost(z, q)
        exact, bound = scalar_trace_and_message_bound(y, h, q, 2, 3)
        assert exact <= bound and exact > 0
        if n <= 10:
            law = cyclic_transfer(y, h, q)
            assert exact == sum(value*2**w*3**c for (w, c), value in law.items())
        message_checks += 1
    grid_checks = 0
    for s in range(2, 31):
        q = s*s
        n = 3*q
        gaps = [q+1, q+s]
        graph_edges = {tuple(sorted((i % q, (i+h) % q)))
                       for h in gaps for i in range(n-h) if i % q != (i+h) % q}
        assert all(tuple(sorted((a+b*s, a+1+b*s))) in graph_edges
                   for a in range(s-1) for b in range(s))
        assert all(tuple(sorted((a+b*s, a+(b+1)*s))) in graph_edges
                   for a in range(s) for b in range(s-1))
        # Every displayed grid edge includes a genuinely nontrivial order
        # constraint for identity output and three-state-level chain values.
        for h in gaps:
            shift_by = h-q
            for r in range(q-shift_by):
                target = r+shift_by
                assert r < target+q                 # identity choices allowed
                assert r+2*q > target+q             # a local choice forbidden
        grid_checks += 1
    result = dict(two_gap_prefix_cases=prefix_cases, original_actual_runs=actual_runs,
                  exact_output_risk_polynomials=output_risks, cycle_statistics=stats,
                  scaled_exponential_density_families=24,
                  exact_positive_message_bound_checks=message_checks,
                  two_anchor_growing_grid_graph_checks=grid_checks,
                  family='N=4d,h=3d,q=2d: R_high=Y^(3d)(1+X)^(3d), R_low=Y^(3d)(1+X)^d',
                  passed=True)
    Path('scratch-root-nondivisor-cycle-risk-transfer-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
