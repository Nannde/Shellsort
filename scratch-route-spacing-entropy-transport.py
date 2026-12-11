"""Exact complete-pass spacing mixing; no frozen imports or file writes.

The matrix is obtained by integrating the actual sorting permutation along
the positive interpolation X(i)+t*(X(i+q)-X(i)). Fractions remove knot error.
"""
from fractions import Fraction as F
from math import gcd, log, sqrt


def ordinary_sort(x, g):
    y = list(x)
    for r in range(g):
        ids = list(range(r, len(x), g))
        values = sorted(y[i] for i in ids)
        for i, v in zip(ids, values):
            y[i] = v
    return y


def marked_moves(x, g):
    """Source-site smaller-endpoint fees for this one actual pass."""
    return [sum(x[i] > x[j] for i in range(j % g, j, g))
            for j in range(len(x))]


def spacing(x, q):
    n = len(x)
    return [x[(i+q) % n]+((i+q)//n)*n-x[i] for i in range(n)]


def interpolation_transport(x, q, g):
    n = len(x)
    if any(x[i] >= x[i+q] for i in range(max(0, n-q))):
        raise ValueError('actual q-sorted ordinary input required')
    d = spacing(x, q)
    assert min(d) > 0
    v = [x[i]-i for i in range(n)]
    matrix = [[F(0) for j in range(n)] for i in range(n)]
    cycles = gcd(n, g)
    T = n//cycles
    period = T*g
    all_knots = {F(0), F(1)}
    for r in range(cycles):
        ids = [(r+j*g) % n for j in range(T)]
        a = [v[i]+j*g for j, i in enumerate(ids)]
        b = [d[i] for i in ids]
        for j in range(T):
            for k in range(j):
                slope = b[j]-b[k]
                if not slope:
                    continue
                lo = min(a[j]-a[k], a[j]+b[j]-a[k]-b[k])
                hi = max(a[j]-a[k], a[j]+b[j]-a[k]-b[k])
                for m in range(lo//period-1, hi//period+2):
                    t = F(m*period-a[j]+a[k], slope)
                    if 0 < t < 1:
                        all_knots.add(t)
    knots = sorted(all_knots)
    for left, right in zip(knots, knots[1:]):
        t = (left+right)/2
        duration = right-left
        for r in range(cycles):
            ids = [(r+j*g) % n for j in range(T)]
            values = [F(v[i]+j*g)+t*d[i] for j, i in enumerate(ids)]
            residues = sorted((value % period, j) for j, value in enumerate(values))
            assert len({a for a, j in residues}) == T
            charge = (sum(values)-sum(a for a, j in residues))/period
            assert charge.denominator == 1
            c, h = divmod(int(charge), T)
            ordered = residues[h:]+residues[:h]
            for j, (value, source) in enumerate(ordered):
                matrix[ids[j]][ids[source]] += duration
    out = ordinary_sort(x, g)
    e = spacing(out, q)
    assert all(sum(row) == 1 for row in matrix)
    assert all(sum(row[j] for row in matrix) == 1 for j in range(n))
    assert [sum(row[j]*d[j] for j in range(n)) for row in matrix] == e
    entropy = sum(z*log(z/q) for z in d)/q
    entropy_out = sum(z*log(z/q) for z in e)/q
    production = sum(float(matrix[i][j])*d[j]*log(d[j]/e[i])
                     for i in range(n) for j in range(n))/q
    defect = sum(matrix[i][j]*abs(d[j]-e[i])
                 for i in range(n) for j in range(n))/q
    reverse_entropy = sum(log(q/z) for z in d)
    reverse_entropy_out = sum(log(q/z) for z in e)
    reverse_production = sum(float(matrix[i][j])*log(e[i]/d[j])
                             for i in range(n) for j in range(n))
    reverse_defect = sum(matrix[i][j]*abs(1-F(d[j], e[i]))
                         for i in range(n) for j in range(n))
    assert abs(production-(entropy-entropy_out)) < 1e-8
    assert float(defect) <= sqrt(2*n*max(0, production))+1e-7
    assert -1e-8 <= reverse_entropy <= n*log(q)+1e-8
    assert abs(reverse_production-(reverse_entropy-reverse_entropy_out)) < 1e-8
    assert float(reverse_defect) <= sqrt(2*n*max(0, reverse_production))+1e-7
    return dict(matrix=matrix, before=d, after=e, knots=knots,
                entropy=entropy, entropy_out=entropy_out,
                production=production, defect=defect,
                reverse_entropy=reverse_entropy,
                reverse_production=reverse_production,
                reverse_defect=reverse_defect)


def wholeword_transport(x, q, word, theta=F(2)):
    """Exact Feynman--Kac moment under the same ordinary history.

    theta is the exponential base. The output is a moment, not an asserted
    small upper bound. Entire paths are accounted without enumerating them.
    """
    x = tuple(x)
    n = len(x)
    current = list(x)
    d0 = spacing(current, q)
    uniform_fk = [F(1) for i in range(n)]
    biased_fk = [F(1) for i in range(n)]
    expected_action = [F(0) for i in range(n)]
    W = 0
    records = []
    for g in word:
        record = interpolation_transport(current, q, g)
        P = record['matrix']
        d, e = record['before'], record['after']
        m = marked_moves(current, g)
        W += sum(m)
        uniform_fk = [sum(P[i][j]*theta**m[j]*uniform_fk[j]
                          for j in range(n)) for i in range(n)]
        biased_fk = [sum(P[i][j]*F(d[j], e[i])*theta**m[j]*biased_fk[j]
                         for j in range(n)) for i in range(n)]
        expected_action = [sum(P[i][j]*(m[j]+expected_action[j])
                               for j in range(n)) for i in range(n)]
        current = ordinary_sort(current, g)
        records.append(record)
    assert sum(expected_action) == W
    # Both P and its Doob transform have row sums one; the final site is
    # uniform. Thus the moment below is exactly the full reverse-time law.
    initial_entropy = sum(log(q/z) for z in d0)
    dlast = spacing(current, q)
    last_entropy = sum(log(q/z) for z in dlast)
    moment_u = sum(uniform_fk)/n
    moment_v = sum(biased_fk)/n
    if theta > 1:
        assert W <= ((initial_entropy-last_entropy)
                     + n*log(float(moment_v)))/log(float(theta))+1e-7
    return dict(output=tuple(current), moves=W, expected_path_action=F(W,n),
                moment_uniform=moment_u, moment_biased=moment_v,
                entropy_budget=initial_entropy-last_entropy,
                records=records)


if __name__ == '__main__':
    from itertools import permutations
    checked = 0
    for n in range(3, 8):
        for q in range(2, min(n, 5)):
            for x in permutations(range(n)):
                if any(x[i] >= x[i+q] for i in range(n-q)):
                    continue
                for g in range(1, n):
                    interpolation_transport(x, q, g)
                    checked += 1
        print(dict(n=n, checked=checked), flush=True)
    print(dict(status='PASS', checked=checked,
               scope='exact matrix checks; logarithms only in illustrative KL test'))
