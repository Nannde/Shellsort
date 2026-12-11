"""Independent new530 tensorization, real cycle, and paid-history audit."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product, permutations
from math import isqrt, prod
from random import Random
import json
import sympy as sy
from scratch_root_crt_tensor_rank_budget import (
    tensor_rank_budget, expanded_apery_cycle, checked_tensor_edge,
    finite_tensor_source, prefix_atom_profiles, paid_sorting_word_bound,
)
from scratch_root_rank_block_cycle_envelope import graph_at_modulus, intrinsic_cycle_certificate


def ordinary(x, word, span=False):
    x = list(x); W = C = B = A = 0
    for g in word:
        for i in range(g, len(x)):
            B += 1
            v = x[i]; j = i
            while j >= g:
                C += 1
                if x[j-g] < v:
                    break
                A += x[j-g]-v
                x[j] = x[j-g]; j -= g; W += 1
            x[j] = v
    return tuple(x), W, C, B, A


def held(x, gens):
    return all(x[i] < x[i+g] for g in gens for i in range(len(x)-g))


def moment(a):
    q = len(a)
    low = [s+q*j for s in range(q) for j in range(a[s])]
    return sum(low)-len(low)*(len(low)-1)//2


def low_fee(a, r):
    q = len(a)
    low = {s+q*j for s in range(q) for j in range(a[s])}
    site = r+q*a[r]
    return site-sum(v < site for v in low)


def variance(values):
    mean = F(sum(values), len(values))
    return sum((v-mean)**2 for v in values)/len(values)


def inv(x):
    return sum(x[i] > x[j] for i in range(len(x)) for j in range(i+1, len(x)))


def compressed(x):
    order = {v:i for i, v in enumerate(sorted(x))}
    return tuple(order[v] for v in x)


def coin_apery(gens, q, maximum):
    flags = [True]+[False]*(maximum+q)
    for n in range(1, len(flags)):
        flags[n] = any(g <= n and flags[n-g] for g in gens)
    ws = [None]*q
    for n, yes in enumerate(flags):
        if yes and ws[n % q] is None:
            ws[n % q] = n
    return tuple(ws)


def grid(radices):
    q = prod(radices)
    out = []
    for coord in product(*(range(m) for m in radices)):
        s = sum(c*(q//m) for c, m in zip(coord, radices)) % q
        out.append((coord, s))
    assert len({s for c, s in out}) == q
    return out


def tensor_check(beta, radices):
    V = variance(beta)
    table = grid(radices)
    conditional = F(0)
    q = len(beta)
    for i, m in enumerate(radices):
        groups = {}
        for c, s in table:
            key = c[:i]+c[i+1:]
            groups.setdefault(key, []).append(beta[s])
        term = sum(variance(v) for v in groups.values())/len(groups)
        h = q+q//m
        assert term <= F(h*h*(m*m-1), 12)
        conditional += term
    assert V <= conditional
    return V, conditional


def main():
    rng = Random(530)
    out = dict(status='passed')
    t, H = sy.symbols('t H', nonzero=True)
    assert sy.expand(H/8-(t/2-t*t/(2*H))-(2*t-H)**2/(8*H)) == 0
    out['allParameterJensenSquareIdentities'] = 1
    fourth = 0
    for m in range(2, 202):
        mu = F(m-1, 2)
        v = sum((F(c)-mu)**2 for c in range(m))/m
        m4 = sum((F(c)-mu)**4 for c in range(m))/m
        assert v == F(m*m-1, 12)
        assert m4 == F((m*m-1)*(3*m*m-7), 240)
        assert m4 <= 3*v*v
        assert 2*m4+6*v*v <= 3*(2*v)**2
        fourth += 1
    out['exactUniformFourthMomentCases'] = fourth
    circle = 0
    for m in range(2, 17):
        for h in (F(1), F(3, 2), F(7)):
            for j in range(m):
                z = [F(0)]*m; z[j] = m*h
                values = [F(0)]
                for u in range(m-1):
                    values.append(values[-1]+h-z[u])
                assert variance(values) == h*h*F(m*m-1, 12)
                circle += 1
            for _ in range(8):
                masses = [rng.randrange(1, 20) for _ in range(m)]
                z = [m*h*F(v, sum(masses)) for v in masses]
                values = [F(0)]
                for u in range(m-1):
                    values.append(values[-1]+h-z[u])
                assert variance(values) <= h*h*F(m*m-1, 12)
                circle += 1
    out['exactCircleSimplexVarianceCases'] = circle

    models = states = edges = nonprime = 0
    for ms in [(2,), (3,), (4,), (5,), (6,), (2,3)]:
        data = tensor_rank_budget(ms)
        q = data['q']
        gr = graph_at_modulus(data['generators'], (1,), max_states=1500,
                              max_work=15000000)
        assert gr['status'] == 'exact'
        maxima = F(0)
        for a in gr['states']:
            beta = [s+q*v for s, v in enumerate(a)]
            V, cond = tensor_check(beta, ms)
            assert V <= data['maximum_rank_variance']
            assert moment(a) == (V-F(q*q-1, 12))/2
            maxima = max(maxima, V)
            states += 1
        assert maxima == data['maximum_rank_variance']
        for u, v, j, fee in gr['edges']:
            cert = checked_tensor_edge(ms, gr['states'][u], j)
            assert cert['fee'] == fee == low_fee(gr['states'][u], j)
            edges += 1
        models += 1
        nonprime += ms in [(4,), (6,)]
    out.update(completeActualModels=models, completeCompositeRadixModels=nonprime,
               allRankStatesTensorized=states, allActualEdges=edges)

    families = [(2,), (3,), (4,), (5,), (7,), (2,3), (2,5), (2,9),
                (3,4), (4,9), (5,7), (7,8), (2,3,5), (2,3,7),
                (3,4,5), (2,3,5,7), (2,3,5,11)]
    cycles = actual_edges = crt_values = fourth_sums = 0
    for ms in families:
        cycle = expanded_apery_cycle(ms, max_modulus=1000)
        assert cycle['status'] == 'EXACT_CRT_APERY_REAL_CYCLE'
        data = cycle['scalar']; q = data['q']; ws = cycle['apery']
        assert ws == coin_apery(data['generators'], q, data['apery_span'])
        crt_values += q
        state = list(cycle['initial_state'])
        initial = tuple(state)
        for j, s in enumerate(cycle['colors']):
            assert low_fee(state, s) == cycle['fees'][j]
            state[s] += 1
            assert all(state[(r+g) % q] <= state[r]+(r+g)//q
                       for r in range(q) for g in data['generators'])
            assert moment(state) == cycle['moments'][j]
            actual_edges += 1
        assert tuple(v-1 for v in state) == initial
        P = sum(abs(ws[i]-ws[j]) for i in range(q) for j in range(i+1,q))
        assert P == cycle['pair_distance']
        mean = F(sum(ws), q)
        V = variance(ws)
        m4 = sum((F(w)-mean)**4 for w in ws)/q
        diff4 = 2*m4+6*V*V
        assert diff4 <= 3*(2*V)**2
        pair_abs = F(2*P, q*q)
        assert pair_abs*pair_abs >= 2*V/3
        assert pair_abs*pair_abs <= 2*V
        assert F(P, q*q)-F(q-1, 2) <= cycle['move_density'] <= F(P, q*q)
        assert cycle['energy_density'] == V+F(q*q-1, 12)-F(P, q)
        assert (V+F(q*q-1,12)-cycle['energy_density'])**2 <= q*q*V/2
        fourth_sums += 1
        cycles += 1
    out.update(realAperyCycles=cycles, literalCycleEdges=actual_edges,
               independentCoinAperyValues=crt_values, exactSumFourthMomentCases=fourth_sums)
    calibrated = 0
    for objective, word, expect in [('energy', (), F(125, 6)),
                                    ('moves', (1,), F(11, 3))]:
        data = tensor_rank_budget((2,3))
        gr = graph_at_modulus(data['generators'], word, objective=objective,
                             max_states=1500, max_work=10000000)
        ce = intrinsic_cycle_certificate(gr, max_cycle_work=6000000)
        assert ce['status'] == 'exact' and F(ce['mean']) == expect
        cycle = expanded_apery_cycle((2,3))
        assert ((2*expect > cycle['energy_density']) if objective == 'energy'
                else expect > cycle['move_density'])
        calibrated += 1
    out['exactAperyCycleNotOptimalCalibrations'] = calibrated

    source_count = nonmultiple = active = paid_sources = 0
    for ms in families[:15]:
        cycle = expanded_apery_cycle(ms)
        q = cycle['scalar']['q']; bridge = q*cycle['height']
        for n in sorted({1, q+1, max(1, bridge-1), bridge+1,
                         bridge+3*q+1, bridge+7*q+3}):
            src = finite_tensor_source(n, ms)
            x = src['input']
            data = src['scalar']
            assert tuple(sorted(x)) == tuple(range(n)) and held(x, data['generators'])
            y, W, C, B, A = ordinary(x, (1,))
            Q = sum((i-v)**2 for i, v in enumerate(x))
            assert y == tuple(range(n))
            assert src['moves_lower'] <= W <= src['moves_upper']
            assert src['energy_lower'] <= Q <= src['energy_upper']
            assert Q == 2*A
            positions = [0]*n
            for i, v in enumerate(x):
                positions[v] = i
            counts = [0]*q; moment_sum = 0
            for p in positions:
                s = p % q
                assert p == s+q*counts[s]
                counts[s] += 1
                beta = [r+q*c for r, c in enumerate(counts)]
                M = (variance(beta)-F(q*q-1,12))/2
                moment_sum += M
            assert Q == 2*moment_sum
            bound = paid_sorting_word_bound(n, ms)
            z, pW, pC, pB, pA = ordinary(x, bound['prefix'])
            assert z == x and pW == 0 and pC == pB
            z, tW, tC, tB, tA = ordinary(x, bound['word'])
            assert z == y and tW == W and tC == C+pC and tB == B+pB
            assert tW+tC+tB <= bound['total_upper']
            paid_sources += 1
            source_count += 1
            active += src['repeated_cycles'] > 0
            nonmultiple += n % q != 0
    out.update(finiteOrdinarySameSourceWitnesses=source_count,
               nonmultipleFiniteSources=nonmultiple, nonemptyCycleSources=active,
               paidFixedPointSourcePrefixes=paid_sources,
               literalSameSourceRankspanAndCoarea=source_count)

    all_perms = complete_words = 0
    for n in range(1, 9):
        for x in permutations(range(n)):
            all_perms += 1
            for ms in [(2,), (3,), (2,3)]:
                bound = paid_sorting_word_bound(n, ms)
                y, W, C, B, A = ordinary(x, bound['word'])
                assert y == tuple(range(n)) and B == bound['scans']
                assert W <= bound['moves_upper'] and C <= bound['comparisons_upper']
                assert W+C+B <= bound['total_upper']
                complete_words += 1
    out.update(exhaustiveOriginalPermutations=all_perms,
               actualFullyPaidCompleteWords=complete_words)

    prefix_histories = atom_states = 0
    for ms in [(2,3), (3,4), (2,3,5), (4,5,9)]:
        profiles = prefix_atom_profiles(ms)
        data = tensor_rank_budget(ms)
        for n in (29, 71, 137):
            for _ in range(4):
                x = list(range(n)); rng.shuffle(x)
                cur, pW, pC, pB, pA = ordinary(x, (data['q'],))
                actual_prefix = [data['q']]
                for profile, h in zip(profiles, data['generators'][1:]):
                    cur, W, C, B, A = ordinary(cur, (h,))
                    actual_prefix.append(h)
                    d = profile['divisor']; local = profile['quotient']
                    totalInv = totalQ = 0
                    for s in range(min(d, n)):
                        chain = compressed(cur[s::d])
                        assert held(chain, local['generators'])
                        totalInv += inv(chain)
                        totalQ += sum((i-v)**2 for i, v in enumerate(chain))
                        atom_states += 1
                    assert totalInv <= n*local['move_density_upper']
                    assert totalQ <= n*local['energy_density_upper']
                    independent, w, c, b, a = ordinary(x, actual_prefix)
                    assert independent == cur
                bound = paid_sorting_word_bound(n, ms)
                final, W, C, B, A = ordinary(x, bound['word'])
                assert final == tuple(range(n)) and W+C+B <= bound['total_upper']
                prefix_histories += 1
    out.update(actualOriginalPrefixAtomHistories=prefix_histories,
               actualLocalAtomStates=atom_states)

    primes = []; p = 2
    while len(primes) < 100:
        if all(p % d for d in range(2, isqrt(p)+1)):
            primes.append(p)
        p += 1
    huge = 0
    for k in (1, 2, 5, 10, 30, 100):
        data = tensor_rank_budget(primes[:k])
        assert data['q'] == prod(primes[:k])
        assert data['energy_density_lower'] <= data['energy_density_upper']
        assert data['move_density_lower'] <= data['move_density_upper']
        huge += 1
    short = finite_tensor_source(100, primes, max_modulus=1, max_work=1)
    assert short['status'] == 'EXACT_FINITE_CRT_TENSOR_SOURCE'
    assert short['input'] == tuple(range(100)) and short['repeated_cycles'] == 0
    out.update(analyticNoQArrayScalarCases=huge,
               largestScalarModulusBitLength=prod(primes).bit_length(),
               honestSmallNSourceWithoutModulusExpansion=1)
    unknowns = [expanded_apery_cycle((2,3), max_modulus=3),
                expanded_apery_cycle((2,3), max_work=1),
                finite_tensor_source(100, (2,3), max_size=3),
                finite_tensor_source(100, (2,3), max_modulus=3)]
    assert all(u['status'] == 'UNKNOWN' and (u.get('cycle') is None)
               and u.get('input') is None for u in unknowns)
    out['unknownNoPartialWitnesses'] = len(unknowns)
    rejects = 0
    for thunk in [lambda: tensor_rank_budget(()), lambda: tensor_rank_budget((2,4)),
                  lambda: tensor_rank_budget((True,3)), lambda: tensor_rank_budget((1,3)),
                  lambda: finite_tensor_source(0, (2,3))]:
        try:
            thunk()
        except ValueError:
            rejects += 1
    assert rejects == 5
    out['invalidClaimsRejected'] = rejects
    Path('scratch-root-crt-tensor-rank-budget-audit.json').write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding='utf8')
    print(json.dumps(out, ensure_ascii=False))


if __name__ == '__main__':
    main()
