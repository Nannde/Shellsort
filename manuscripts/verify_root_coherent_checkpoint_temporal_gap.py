"""Independent exact audit. No solver, floats, or search-module imports.

Run before registration only: the audit JSON becomes frozen on registration.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent


def insertion(x, q):
    y = list(x)
    w = c = 0
    for i in range(q, len(y)):
        a, j = y[i], i
        while j >= q:
            c += 1
            if y[j-q] < a:
                break
            y[j] = y[j-q]
            j -= q
            w += 1
        y[j] = a
    return tuple(y), w, c


def independent_cost(x, q):
    chains = [x[r::q] for r in range(min(q, len(x)))]
    w = sum(a > b for chain in chains for i, a in enumerate(chain)
            for b in chain[i+1:])
    nonroots = sum(max(0, len(chain)-1) for chain in chains)
    records = sum(all(a < b for b in chain[:i])
                  for chain in chains for i, a in enumerate(chain) if i)
    return w, w + nonroots - records


def tail(x, lag, u, v):
    return sum(a >= v and b < u for a, b in zip(x, x[lag:]))


def marginal(law, ranks, q=None):
    out = Counter()
    for x, weight in law.items():
        pos = tuple(x.index(a) for a in ranks)
        if q is not None:
            pos = tuple(p % q for p in pos)
        out[pos] += weight
    return +out


def expectation(law, func):
    return sum((weight * func(x) for x, weight in law.items()), F(0))


def pushed(law, q):
    out = Counter()
    for x, weight in law.items():
        out[insertion(x, q)[0]] += weight
    return +out


def difference(left, right):
    return [dict(pattern=list(p), before=str(left.get(p, 0)),
                 after=str(right.get(p, 0))) for p in sorted(set(left) | set(right))
            if left.get(p, 0) != right.get(p, 0)]


def verify_witness():
    data = json.loads((ROOT/'scratch-root-coherent-checkpoint-temporal-witness.json').read_text())
    n, word = data['n'], data['word']
    assert n == 6 and word == [5, 3, 2, 1]
    laws = [{tuple(item['permutation']): F(item['weight']) for item in stage}
            for stage in data['laws']]
    assert len(laws) == len(word) + 1
    cost_checks = tail_checks = unary_checks = 0
    for j, law in enumerate(laws):
        assert sum(law.values()) == 1 and all(w > 0 for w in law.values())
        for x in law:
            assert sorted(x) == list(range(n))
            assert all(x[i] < x[i+q] for q in word[:j] for i in range(n-q))
    stage_w, stage_c, transitions = [], [], []
    for j, q in enumerate(word):
        pre, post = laws[j:j+2]
        for a in range(n):
            assert marginal(pre, (a,), q) == marginal(post, (a,), q)
            unary_checks += 1
        for lag in range(1, n):
            for u in range(1, n):
                for v in range(u, n):
                    before = expectation(pre, lambda x: tail(x, lag, u, v))
                    after = expectation(post, lambda x: tail(x, lag, u, v))
                    assert after <= before
                    tail_checks += 1
        for x in pre:
            assert insertion(x, q)[1:] == independent_cost(x, q)
            cost_checks += 1
        stage_w.append(expectation(pre, lambda x: independent_cost(x, q)[0]))
        stage_c.append(expectation(pre, lambda x: independent_cost(x, q)[1]))
        push = pushed(pre, q)
        # Full rank-chain allocation law is exactly equivalent to pushforward.
        full_equal = marginal(pre, tuple(range(n)), q) == marginal(post, tuple(range(n)), q)
        assert full_equal == (push == post)
        pair_failures = []
        for a, b in combinations(range(n), 2):
            old, new = marginal(pre, (a, b), q), marginal(post, (a, b), q)
            if old != new:
                pair_failures.append(dict(ranks=[a, b], differences=difference(old, new)))
        transitions.append(dict(q=q, genuinePushforward=push == post,
                                fullAllocationConserved=full_equal,
                                pairFailureCount=len(pair_failures),
                                firstPairFailure=pair_failures[:1],
                                pushforwardDifferences=difference(push, post)))
    assert sum(stage_w) == F(91, 11)
    histogram = Counter()
    worst_inputs = []
    original_mix_cost = F(0)
    for original in permutations(range(n)):
        x, total = original, 0
        for q in word:
            y, w, c = insertion(x, q)
            assert (w, c) == independent_cost(x, q)
            cost_checks += 1
            total += w
            x = y
        assert x == tuple(range(n))
        histogram[total] += 1
        if total == 8:
            worst_inputs.append(original)
        original_mix_cost += laws[0].get(original, F(0)) * total
    assert sum(histogram.values()) == 720 and max(histogram) == 8
    # Independently test allocation-to-output uniqueness on all actual states.
    allocation_checks = 0
    for q in range(1, n+2):
        outputs = {}
        for x in permutations(range(n)):
            allocation = tuple(x.index(a) % q for a in range(n))
            y = insertion(x, q)[0]
            assert all(y[i] < y[i+q] for i in range(max(0, n-q)))
            assert tuple(y.index(a) % q for a in range(n)) == allocation
            if allocation in outputs:
                assert outputs[allocation] == y
            outputs[allocation] = y
            allocation_checks += 1
    return dict(n=n, word=word, supportSizes=list(map(len, laws)),
                relaxedMoves=str(sum(stage_w)), stageMoves=list(map(str, stage_w)),
                relaxedComparisons=str(sum(stage_c)), stageComparisons=list(map(str, stage_c)),
                trueWorstMoves=8, trueOriginalMixtureMoves=str(original_mix_cost),
                histogram={str(k): histogram[k] for k in sorted(histogram)},
                firstWorstInput=list(worst_inputs[0]), worstInputCount=len(worst_inputs),
                unaryChecks=unary_checks, tailChecks=tail_checks,
                independentCostChecks=cost_checks, allocationUniquenessChecks=allocation_checks,
                transitions=transitions)


def parity_law(t, parity):
    law = {}
    for bits in product(range(2), repeat=t):
        if sum(bits) % 2 != parity:
            continue
        x = tuple(a for i, bit in enumerate(bits)
                  for a in ((2*i+1, 2*i) if bit else (2*i, 2*i+1)))
        law[x] = F(1, 2**(t-1))
    return law


def verify_parity_family():
    rows = []
    for k in range(1, 7):
        t = max(k+1, 3)
        n = 2*t
        even, odd = parity_law(t, 0), parity_law(t, 1)
        assert set(even).isdisjoint(odd) and sum(even.values()) == sum(odd.values()) == 1
        for law in (even, odd):
            for x in law:
                for q in range(2, n+1):
                    assert insertion(x, q)[0] == x
                    assert insertion(x, q)[1:] == independent_cost(x, q)
        position_checks = 0
        for size in range(1, k+1):
            for selected in combinations(range(n), size):
                assert marginal(even, selected) == marginal(odd, selected)
                position_checks += 1
        tails = 0
        for lag in range(1, n):
            for u in range(1, n):
                for v in range(u, n):
                    assert expectation(even, lambda x: tail(x, lag, u, v)) == expectation(odd, lambda x: tail(x, lag, u, v))
                    tails += 1
        pair_checks = 0
        for a, b in combinations(range(n), 2):
            assert marginal(even, (a, b)) == marginal(odd, (a, b))
            pair_checks += 1
        # Postlaw is impossible even though all the preceding observables agree.
        assert pushed(even, 2) == even != odd
        assert expectation(even, lambda x: independent_cost(x, 1)[0]) == F(t, 2)
        assert expectation(odd, lambda x: independent_cost(x, 1)[0]) == F(t, 2)
        rows.append(dict(order=k, t=t, n=n, statesPerLaw=len(even),
                         fullPositionMarginalChecks=position_checks,
                         orderedTailChecks=tails, fullPairPositionChecks=pair_checks,
                         totalVariationDistance='1', sameExpectedUnitMoves=str(F(t, 2))))
    return rows


def verify_sparse_dual():
    data = json.loads((ROOT/'scratch-root-coherent-checkpoint-pair-dual-certificate.json').read_text())
    assert data['n'] == 6 and data['word'] == [5, 3, 2, 1]
    assert data['order'] == 2 and data['exactBound'] == '8'
    assert not data['inequality']
    def indicator(x, item):
        return int(tuple(x.index(a) % item['q'] for a in item['ranks']) == tuple(item['pattern']))
    checks = 0
    minimum_slacks, equality_counts, sizes = [], [], []
    allstates = list(permutations(range(6)))
    word = data['word']
    for t in range(len(word)+1):
        states = [x for x in allstates if all(x[i] < x[i+q]
                  for q in word[:t] for i in range(6-q))]
        slacks = []
        for x in states:
            lhs = F(0)
            for term in data['equality']:
                price = F(term['price'])
                if term['kind'] == 'normalization':
                    if term['t'] == t:
                        lhs += price
                elif term['kind'] == 'residue':
                    if term['t'] == t:
                        lhs += price*indicator(x, term)
                    if term['t']+1 == t:
                        lhs -= price*indicator(x, term)
                else:
                    raise AssertionError('unknown dual row')
            fee = independent_cost(x, word[t])[0] if t < len(word) else 0
            assert lhs >= fee
            slacks.append(lhs-fee)
            checks += 1
        sizes.append(len(states))
        minimum_slacks.append(str(min(slacks)))
        equality_counts.append(sum(s == 0 for s in slacks))
    bound = sum((F(item['price']) for item in data['equality']
                 if item['kind'] == 'normalization'), F(0))
    assert bound == 8
    # Independently verify the readable four-indicator telescoping potential.
    def a3(x):
        p = tuple(x.index(a) for a in range(6))
        return int(p[5] % 3 == 0) + int((p[0] % 3, p[1] % 3) == (2, 0)) + int((p[2] % 3, p[3] % 3) == (2, 0))
    def b2(x):
        return int(x.index(0) % 2 == 1 and x.index(2) % 2 == 1)
    def potential(t, x):
        return [lambda: 8, lambda: 7, lambda: 4+a3(x),
                lambda: 2+b2(x), lambda: 0][t]()
    edge_checks = 0
    for t, q in enumerate(word):
        for x in allstates:
            if not all(x[i] < x[i+g] for g in word[:t] for i in range(6-g)):
                continue
            y, fee, _ = insertion(x, q)
            assert fee + potential(t+1, y) <= potential(t, x)
            if q == 3:
                assert a3(y) == a3(x)
            if q == 2:
                assert b2(y) == b2(x)
            edge_checks += 1
    return dict(exactBound=str(bound), equalityTerms=len(data['equality']),
                inequalityTerms=0, stateColumns=checks, groupSizes=sizes,
                minimumSlacks=minimum_slacks, equalityColumns=equality_counts,
                readablePotentialEdgeChecks=edge_checks,
                scope='Explicit finite potential, no asymptotic upper claim.')


def main():
    result = dict(scope='Exact temporal incompatibility, not a new asymptotic Shellsort bound.',
                  witness=verify_witness(), parityFamily=verify_parity_family(),
                  sparseDual=verify_sparse_dual())
    (ROOT/'scratch-root-coherent-checkpoint-temporal-gap-audit.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    compact = dict(result)
    compact['witness'] = {k: v for k, v in result['witness'].items() if k != 'transitions'}
    compact['firstPairFailure'] = result['witness']['transitions'][0]['firstPairFailure']
    print(json.dumps(compact, ensure_ascii=False))


if __name__ == '__main__':
    main()
