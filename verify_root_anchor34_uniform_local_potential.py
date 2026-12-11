"""Independent exact all-edge checks and uniform-source audit.

No LP library and no discovery-script imports. Registered bytes freeze on
registration; do not rerun after that, because the audit is overwritten.
"""
from itertools import permutations
from pathlib import Path
import json


def normalize(x):
    ranks = {a: i for i, a in enumerate(sorted(x))}
    return tuple(ranks[a] for a in x)


def insertion(x, q):
    a = list(x)
    w = c = 0
    for i in range(q, len(a)):
        key, j = a[i], i
        while j >= q:
            c += 1
            if a[j-q] < key:
                break
            a[j] = a[j-q]
            j -= q
            w += 1
        a[j] = key
    return tuple(a), w, c


def fixed(x):
    return all(x[i] < x[i+q] for q in [3, 4] for i in range(len(x)-q))


def local_output(x):
    a = list(x)
    edges = [(i, i+2) for i in range(len(x)-2) if x[i] > x[i+2]]
    assert len({j for edge in edges for j in edge}) == 2*len(edges)
    for i, j in edges:
        a[i], a[j] = x[j], x[i]
    return tuple(a)


def initial_fee(x):
    y = local_output(x)
    return sum(x[i] > x[i+2] for i in range(len(x)-2))+sum(
        y[i] > y[i+1] for i in range(len(x)-3))


def terminal_fee(x):
    y = local_output(x)
    n = len(x)
    return int(y[n-3] > y[n-2])+int(y[n-2] > y[n-1])


def record_correction(x):
    y = local_output(x)
    return int(x[0] > x[2])+int(x[1] > x[3])+int(y[0] > y[1])


def extension_states(n):
    pred = [sum(1 << (i-q) for q in [3, 4] if i >= q) for i in range(n)]
    out = [0]*n
    def visit(mask, rank):
        if rank == n:
            yield tuple(out)
            return
        for i in range(n):
            if not mask >> i & 1 and pred[i] & mask == pred[i]:
                out[i] = rank
                yield from visit(mask | (1 << i), rank+1)
    yield from visit(0, 0)


def source(n):
    phase = [2, 1, 3, 3][n % 4]
    return normalize(tuple(i+[-3, -1, 1, 3][(i+phase) % 4] for i in range(n)))


def move_bound(n):
    return n-1-int(n % 4 == 1)


def fee_decomposition(x):
    total = initial_fee(x[:5])+terminal_fee(x[-5:])
    for j in range(5, len(x)):
        window = x[j-5:j+1]
        y = local_output(window)
        total += int(window[3] > window[5])+int(y[2] > y[3])
    return total


def main():
    root = Path(__file__).resolve().parent
    cert = json.loads((root/'scratch-root-anchor34-small-uniform-potential.json').read_text())
    assert cert['stateLength'] == 5 and cert['penalties'] == [1, 2, 1, 1]
    supplied = {tuple(row['permutation']): row for row in cert['states']}
    states = {x for x in permutations(range(5)) if fixed(x)}
    assert states == set(supplied) and len(states) == 25
    h = {x: tuple(int(z) for z in row['movePotentials']) for x, row in supplied.items()}
    hc = {x: int(row['comparisonPotential']) for x, row in supplied.items()}
    edges = [x for x in permutations(range(6)) if fixed(x)]
    assert len(edges) == 61
    checks = 0
    for x in edges:
        a, b = normalize(x[:5]), normalize(x[1:])
        y = local_output(x)
        fee = int(x[3] > x[5])+int(y[2] > y[3])
        for phase in range(4):
            assert fee <= 1+h[a][phase]-h[b][(phase+1) % 4]
            checks += 1
        assert fee <= 1+hc[a]-hc[b]
        checks += 1
    boundary_checks = 0
    for x in states:
        start, end, records = initial_fee(x), terminal_fee(x), record_correction(x)
        assert start+h[x][1] <= 0  # Initial length5 has phase1.
        for phase, penalty in enumerate(cert['penalties']):
            assert end-h[x][phase] <= 5-penalty
            boundary_checks += 1
        assert start-records+hc[x] <= 0
        assert end-hc[x] <= 2
        boundary_checks += 3
    enumerations = []
    decomposition_checks = literal_checks = 0
    for n in range(4, 15):
        count = worst_w = worst_c = 0
        for x in extension_states(n):
            count += 1
            y, w2, c2 = insertion(x, 2)
            z, w1, c1 = insertion(y, 1)
            assert y == local_output(x) and z == tuple(range(n))
            assert w2+w1 <= move_bound(n)
            assert c2+c1 <= 3*n-6
            assert c2+c1 == w2+w1+2*n-3-record_correction(x)
            if n >= 5:
                assert fee_decomposition(x) == w2+w1
                decomposition_checks += 1
            worst_w = max(worst_w, w2+w1)
            worst_c = max(worst_c, c2+c1)
            literal_checks += 2
        assert worst_w == move_bound(n) and worst_c == 3*n-6
        enumerations.append(dict(n=n, states=count, worstMoves=worst_w, worstComparisons=worst_c))
    family = []
    for n in list(range(4, 97))+[127, 128, 129, 255, 256, 257, 1024, 4096]:
        x = source(n)
        assert fixed(x)
        y, w2, c2 = insertion(x, 2)
        z, w1, c1 = insertion(y, 1)
        assert z == tuple(range(n))
        assert w2+w1 == move_bound(n) and c2+c1 == 3*n-6
        if n % 4 == 0:
            assert (w2, w1) == (n//2, n//2-1)
        elif n % 4 == 1:
            assert (w2, w1) == ((n-1)//2, (n-3)//2)
        elif n % 4 == 2:
            assert (w2, w1) == ((n-2)//2, n//2)
        else:
            assert (w2, w1) == ((n-1)//2, (n-1)//2)
        if n >= 5:
            assert fee_decomposition(x) == w2+w1
            decomposition_checks += 1
        literal_checks += 2
        if n in [4, 5, 6, 7, 8, 16, 64, 127, 128, 1024, 4096]:
            family.append(dict(n=n, w2=w2, w1=w1, moves=w2+w1, comparisons=c2+c1))
    scaled = []
    for d in range(1, 17):
        for n in [4*d, 4*d+1, 5*d-1, 5*d, 6*d+1, 8*d+3, 11*d+2]:
            sizes = [len(range(r, n, d)) for r in range(d)]
            x = [0]*n
            offset = 0
            for r, length in enumerate(sizes):
                local = source(length)
                for i, rank in enumerate(local):
                    x[r+d*i] = offset+rank
                offset += length
            assert sorted(x) == list(range(n))
            assert all(x[i] < x[i+q] for q in [3*d, 4*d] for i in range(max(0, n-q)))
            y, w2, c2 = insertion(x, 2*d)
            z, w1, c1 = insertion(y, d)
            assert all(z[i] < z[i+d] for i in range(n-d))
            holes = sum(length % 4 == 1 for length in sizes)
            assert w2+w1 == n-d-holes
            assert c2+c1 == 3*n-6*d
            literal_checks += 2
            scaled.append(dict(n=n, d=d, classLengths=sizes,
                               exceptionalClasses=holes, moves=w2+w1, comparisons=c2+c1))
    result = dict(scope='Exact conditional suffix for allN, not a global sorting complexity theorem.',
                  stateLength=5, states=25, sixPositionPatterns=61,
                  localEdgeInequalities=checks, boundaryInequalities=boundary_checks,
                  exactEnumeratedStates=sum(row['states'] for row in enumerations),
                  decompositionChecks=decomposition_checks, literalPassChecks=literal_checks,
                  enumerations=enumerations, family=family, scaledInstances=scaled)
    (root/'scratch-root-anchor34-uniform-local-potential-audit.json').write_text(
        json.dumps(result, indent=2), encoding='utf-8')
    print(json.dumps({k: v for k, v in result.items() if k not in ['enumerations', 'scaledInstances']}))


if __name__ == '__main__':
    main()
