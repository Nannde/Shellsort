"""Independent exact uniform-input fiber/cost audit; no frozen imports.

Run before registration only: writes the associated new audit JSON.
Local comparator layers, inversions, chain allocation and literal
insertion are separate references. No numerical extrapolation is used.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product
from math import factorial
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
PATTERNS = ((0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3),
            (1, 0, 2, 3), (1, 0, 3, 2))
EXPECTED = ((6, 4, 8, 4, 2), (4, 4, 4, 4, 8))
LOCAL = tuple(permutations(range(4)))


def insertion(x, word):
    a = list(x)
    W = C = 0
    for g in word:
        assert 0 < g < len(a)
        for i in range(g, len(a)):
            key = a[i]
            j = i
            while j >= g:
                C += 1
                if a[j-g] < key:
                    break
                a[j] = a[j-g]
                j -= g
                W += 1
            a[j] = key
    return tuple(a), W, C


def local_network(x, which):
    a = list(x)
    swaps = 0
    gates = (((0, 3), (0, 2), (1, 3)),
             ((0, 2), (1, 3), (0, 3)))[which]
    for i, j in gates:
        if a[i] > a[j]:
            a[i], a[j] = a[j], a[i]
            swaps += 1
    return tuple(a), swaps


def suffix_cost(x):
    depths = [sum(x[j] > x[i] for j in range(i))
              for i in range(1, len(x))]
    return sum(depths), sum(v + (v < i)
                            for i, v in enumerate(depths, 1))


def relative(x):
    ranks = {v: i for i, v in enumerate(sorted(x))}
    return tuple(ranks[v] for v in x)


def main():
    audit = dict(scope="Paid O(N) same-support prefixes have exponential uniform-INPUT image bias",
                 leanVerified=False, localOriginalInputs=0,
                 completeGlobalOriginalInputs=0, globalPrefixExecutions=0,
                 actualUniformOutputFiberChecks=0,
                 originalToTensorFiberChecks=0, completedBarrierStates=0,
                 completeLocalProductInputs=0, independentCostChecks=0,
                 densityParameterChecks=0)
    tables = []
    local_cost = []
    for which, word in enumerate(((3, 2), (2, 3))):
        table = Counter()
        totalW = totalC = tailW = tailC = 0
        completed_cost = Counter()
        per_input = {}
        for x in LOCAL:
            y, w, c = insertion(x, word)
            yn, wn = local_network(x, which)
            assert (y, w) == (yn, wn) and c == 3
            assert y[0] < y[2] and y[1] < y[3] and y[0] < y[3]
            inv, cmp = suffix_cost(y)
            z, wi, ci = insertion(y, (1,))
            assert z == (0, 1, 2, 3) and (wi, ci) == (inv, cmp)
            table[y] += 1
            totalW += w; totalC += c; tailW += inv; tailC += cmp
            completed_cost[w + inv, c + cmp] += 1
            per_input[x] = (y, w, c, w + inv, c + cmp)
            audit['localOriginalInputs'] += 1
        assert tuple(table[y] for y in PATTERNS) == EXPECTED[which]
        assert Fraction(totalW, 24) == Fraction(7, 6)
        assert totalC == 72
        assert Fraction(tailW, 24) == (Fraction(5, 6), Fraction(7, 6))[which]
        assert Fraction(tailC, 24) == (Fraction(43, 12), Fraction(11, 3))[which]
        tables.append(table); local_cost.append(per_input)
        audit[f'localHistory{which}'] = dict(
            word=list(word), fibers=[table[y] for y in PATTERNS],
            prefixMeanW=str(Fraction(totalW, 24)),
            continuationMeanW=str(Fraction(tailW, 24)),
            continuationMeanC=str(Fraction(tailC, 24)),
            totalMeanW=str(Fraction(totalW + tailW, 24)),
            totalMeanC=str(Fraction(totalC + tailC, 24)),
            completedJointCostLaw=[dict(W=k[0], C=k[1], count=v)
                                   for k, v in sorted(completed_cost.items())])

    held = {x for x in LOCAL if x[0] < x[2] and x[1] < x[3] and x[0] < x[3]}
    assert held == set(PATTERNS)
    assert sum(suffix_cost(y)[0] for y in PATTERNS) == 5
    assert sum(suffix_cost(y)[1] for y in PATTERNS) == 18

    # ALL original permutations, not samples from the retained image.
    for d in (1, 2):
        N = 4*d
        prefix_fibers = (Counter(), Counter())
        barriers = (Counter(), Counter())
        barrier_costs = (defaultdict(Counter), defaultdict(Counter))
        totals = [[0, 0] for _ in range(2)]
        full_totals = [[0, 0] for _ in range(2)]
        for x in permutations(range(N)):
            audit['completeGlobalOriginalInputs'] += 1
            for which, word in enumerate(((3*d, 2*d), (2*d, 3*d))):
                y, w, c = insertion(x, word)
                assert c == 3*d
                prefix_fibers[which][y] += 1
                predicted = [None]*N
                pw = 0
                for r in range(d):
                    original = tuple(x[r + k*d] for k in range(4))
                    local, fee = local_network(original, which)
                    for k in range(4): predicted[r + k*d] = local[k]
                    pw += fee
                assert y == tuple(predicted) and w == pw
                z, tw, tc = insertion(y, (d,))
                barriers[which][z] += 1
                barrier_costs[which][z][w+tw, c+tc] += 1
                totals[which][0] += w+tw; totals[which][1] += c+tc
                final, sw, sc = insertion(z, (1,))
                assert final == tuple(range(N))
                full_totals[which][0] += w+tw+sw
                full_totals[which][1] += c+tc+sc
                audit['globalPrefixExecutions'] += 1
        expected_image = factorial(N)//(24**d) * 5**d
        for which in range(2):
            assert len(prefix_fibers[which]) == expected_image
            for y, count in prefix_fibers[which].items():
                expected_count = 1
                for r in range(d):
                    pat = relative(tuple(y[r + k*d] for k in range(4)))
                    expected_count *= tables[which][pat]
                assert count == expected_count
                audit['originalToTensorFiberChecks'] += 1
                density = Fraction(count * expected_image, factorial(N))
                product_density = Fraction(1)
                for r in range(d):
                    pat = relative(tuple(y[r + k*d] for k in range(4)))
                    product_density *= Fraction(5*tables[which][pat], 24)
                assert density == product_density
                audit['actualUniformOutputFiberChecks'] += 1
            assert len(barriers[which]) == factorial(N)//24**d
            assert set(barriers[which].values()) == {24**d}
            laws = list(barrier_costs[which].values())
            assert all(law == laws[0] for law in laws)
            audit['completedBarrierStates'] += len(laws)
            assert Fraction(totals[which][0], factorial(N)) == (2*d, Fraction(7*d, 3))[which]
            assert Fraction(totals[which][1], factorial(N)) == (Fraction(79*d, 12), Fraction(20*d, 3))[which]
        assert barriers[0] == barriers[1]
        assert Fraction(full_totals[1][0]-full_totals[0][0], factorial(N)) == Fraction(d, 3)
        assert Fraction(full_totals[1][1]-full_totals[0][1], factorial(N)) == Fraction(d, 12)

    # Complete 24^3 local products at N=12, with one interleaved rank
    # allocation; the global proof handles every allocation by relabeling.
    d = 3
    for local_inputs in product(LOCAL, repeat=d):
        x = [None]*(4*d)
        for r in range(d):
            for k in range(4): x[r+k*d] = d*local_inputs[r][k]+r
        for which, word in enumerate(((3*d, 2*d, d), (2*d, 3*d, d))):
            y, w, c = insertion(x, word)
            expectedW = sum(local_cost[which][a][3] for a in local_inputs)
            expectedC = sum(local_cost[which][a][4] for a in local_inputs)
            assert w == expectedW and c == expectedC
            assert y == tuple(range(4*d))
            audit['independentCostChecks'] += 1
        audit['completeLocalProductInputs'] += 1

    for d in range(1, 129):
        assert Fraction(5*max(EXPECTED[0]), 24)**d == Fraction(5, 3)**d
        assert Fraction(5*min(EXPECTED[0]), 24)**d == Fraction(5, 12)**d
        assert Fraction(max(EXPECTED[0]), min(EXPECTED[0]))**d == 4**d
        assert Fraction(5*min(EXPECTED[1]), 24)**d == Fraction(5, 6)**d
        assert Fraction(EXPECTED[1][-1], EXPECTED[0][-1])**d == 4**d
        assert Fraction(2*d) - Fraction(7*d, 6) == Fraction(5*d, 6)
        assert Fraction(20*d, 3) - Fraction(79*d, 12) == Fraction(d, 12)
        audit['densityParameterChecks'] += 1
    audit['totalVariationProof'] = 'Exact product affinity; strict Cauchy-Schwarz, no floating point claims'
    path = ROOT/'scratch-root-paid-prefix-uniform-input-fiber-tilt-audit.json'
    path.write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(audit, ensure_ascii=False))


if __name__ == '__main__':
    main()
