"""New529 independent finite cuts, interpolation, and actual histories."""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from random import Random
from math import gcd, prod, isqrt
import json
from scratch_root_divisor_cut_insertion_envelope import (
    divisor_cut_capacity, semigroup_insertion_envelope, cut_insertion_dual,
    check_shared_edge, check_density_weight_optimality, prime_product_envelope,
    future_word_budget,
)
from scratch_root_rank_block_cycle_envelope import graph_at_modulus
from scratch_root_bounded_queue_actual_insertion import insertion_sandwich


def ordinary(x, word):
    x = list(x); W = C = B = 0
    for g in word:
        for i in range(g, len(x)):
            B += 1
            v = x[i]; j = i
            while j >= g:
                C += 1
                if x[j-g] < v:
                    break
                x[j] = x[j-g]; j -= g; W += 1
            x[j] = v
    return tuple(x), W, C, B


def inv(x):
    return sum(x[i] > x[j] for i in range(len(x)) for j in range(i+1, len(x)))


def held(x, gens):
    return all(x[i] < x[i+g] for g in gens for i in range(len(x)-g))


def coin_apery(gens, q, maximum):
    flags = [True]+[False]*(maximum+q)
    for n in range(1, len(flags)):
        flags[n] = any(g <= n and flags[n-g] for g in gens)
    out = [None]*q
    for n, yes in enumerate(flags):
        if yes and out[n % q] is None:
            out[n % q] = n
    return tuple(out)


def low_fee(a, r):
    q = len(a)
    low = {s+q*j for s in range(q) for j in range(a[s])}
    site = r+q*a[r]
    return site-sum(v < site for v in low)


def absolute_segment(v, x, y):
    x -= v; y -= v
    if x*y >= 0:
        return F(abs(x)+abs(y), 2)
    return F(x*x+y*y, 2*abs(y-x))


def shared_interpolation(env, state):
    q = env['q']; H = env['height']; ps = env['probabilities']
    beta = [s+q*state[s] for s in range(q)]
    mean = F(sum(beta), q)
    var = sum((v-mean)**2 for v in beta)/q
    E2 = Eabs = F(0)
    for u, p in ps.items():
        ds = [beta[(s+u) % q]-beta[s] for s in range(q)]
        assert sum(ds) == 0
        assert all(-env['apery'][-u] <= d <= env['apery'][u] for d in ds)
        E2 += p*F(sum(d*d for d in ds), q)
        Eabs += p*F(sum(abs(d) for d in ds), q)
    assert E2 <= env['A2'] and Eabs <= 2*env['A1']
    varY = var-E2/6
    levels = sorted(beta)
    assert levels[-1]-levels[0] <= H
    checks = 0
    for lo, hi in zip(levels, levels[1:]):
        v = F(lo+hi, 2)
        density = F(0)
        A = {s for s in range(q) if beta[s] < v}
        cut = F(0)
        for u, p in ps.items():
            outcount = sum((s+u) % q not in A for s in A)
            incount = sum((s+u) % q in A for s in range(q) if s not in A)
            assert outcount == incount
            cut += env['gamma'][u]*outcount
            for s in range(q):
                x, y = beta[s], beta[(s+u) % q]
                if min(x, y) < v < max(x, y):
                    density += p/F(q*abs(y-x))
        assert density >= cut/q >= env['kappa']
        checks += 1
    for v in beta:
        ay = sum(p*sum(absolute_segment(v, beta[s], beta[(s+u) % q])
                       for s in range(q))/q for u, p in ps.items())
        ax = F(sum(abs(v-b) for b in beta), q)
        assert 0 <= ax-ay <= Eabs/4
        assert ay/2+(varY-(v-mean)**2)/(2*H) <= H/6
        assert ax/2+(var-(v-mean)**2)/(2*H) <= H/6+env['A1']/4+env['A2']/(12*H)
        checks += 1
    return checks


def main():
    rng = Random(529)
    out = dict(status='passed')
    cut_cases = subset_checks = nonunit = 0
    for q in range(2, 13):
        for trial in range(5):
            gamma = {u: F(rng.randrange(0, 9), rng.randrange(1, 7))
                     for u in range(1, q)}
            if trial == 0:
                gamma = {u: F(1, u+1) for u in range(1, q) if gcd(u, q) != 1}
                nonunit += 1
            predicted = divisor_cut_capacity(q, gamma)
            best = None
            for mask in range(1, 2**q-1):
                A = {s for s in range(q) if mask >> s & 1}
                value = sum((w*sum((s+u) % q not in A for s in A)
                             for u, w in gamma.items()), F(0))
                if best is None or value < best:
                    best = value
                subset_checks += 1
            assert best == q*predicted['kappa']
            for d, rate in predicted['divisor_values'].items():
                A = set(range(0, q, d))
                direct = sum((w*sum((s+u) % q not in A for s in A)
                              for u, w in gamma.items()), F(0))
                assert direct == q*rate
            cut_cases += 1
    out.update(exactWeightedCayleyCutModels=cut_cases, independentAllSubsets=subset_checks,
               nonunitOnlyCutModels=nonunit)

    configs = [((4, 7, 9), {1:F(1)}),
               ((5, 9, 11), {1:F(1, 2), 2:F(1, 2)}),
               ((6, 8, 9), {3:F(27, 59), 2:F(32, 59)}),
               ((6, 10, 15), {3:F(9, 25), 4:F(16, 25)}),
               ((6, 7, 10), {2:F(1, 2), 3:F(1, 2)}),
               ((8, 10, 15), {2:F(1, 2), 3:F(1, 2)}),
               ((8, 12, 15), {4:F(1, 2), 7:F(1, 2)})]
    models = edges = interp = apery_checks = mixed_models = 0
    envs = []
    for gens, ps in configs:
        env = semigroup_insertion_envelope(gens, ps)
        assert env['status'] == 'PROVED_SHARED_DIVISOR_INSERTION_ENVELOPE'
        assert env['apery'] == coin_apery(gens, env['q'], max(env['apery']))
        apery_checks += env['q']
        envs.append(env)
        gr = graph_at_modulus(gens, (1,), max_states=1800, max_work=12000000)
        if gr['status'] != 'exact':
            continue
        models += 1
        mixed_models += all(gcd(env['q'], u) > 1 for u in ps)
        for state in gr['states']:
            interp += shared_interpolation(env, state)
        for u, v, j, w in gr['edges']:
            a = gr['states'][u]
            cert = check_shared_edge(env, a, j)
            assert cert['fee'] == w == low_fee(a, j)
            assert w <= env['move_density_upper']+cut_insertion_dual(gr['states'][v], env['height'])-cut_insertion_dual(a, env['height'])
            edges += 1
    out.update(independentCoinAperyValues=apery_checks, completeActualModels=models,
               completeNonunitOnlyMixedModels=mixed_models, allActualEdges=edges,
               sharedDensityAndInterpolationChecks=interp)

    recovery = 0
    for q in range(3, 41):
        env = semigroup_insertion_envelope((q, 2*q-1, 2*q+1), {1:F(1)})
        old = insertion_sandwich(q)
        assert env['height'] == old['height']
        assert env['move_density_upper'] == old['move_density_upper']
        recovery += 1
    out['exactSingleCycle528Recoveries'] = recovery
    lp_env = envs[3]
    lp = check_density_weight_optimality(lp_env, {2:F(1, 25), 6:F(24, 25)})
    assert lp['status'] == 'PROVED_OPTIMAL_DENSITY_MIX' and lp['height'] == F(125, 3)
    assert check_density_weight_optimality(lp_env, {6:F(1)})['status'] == 'NOT_TIGHT'
    out['allResidueExactDensityLPCertificates'] = 1
    out['nonTightDensityLPDetected'] = 1

    ordinary_inputs = held_inputs = paths = 0
    for n in range(1, 9):
        for x in permutations(range(n)):
            ordinary_inputs += 1
            for env in (envs[0], envs[2]):
                if not held(x, env['generators']):
                    continue
                reserve = n*env['move_density_upper']
                assert inv(x) <= reserve
                word = tuple(g for g in (n-1, 2, n//2, 1, 2, 1) if 1 <= g < n)
                y, W, C, B = ordinary(x, word)
                assert W <= inv(x)-inv(y) <= reserve-inv(y)
                assert C <= reserve-inv(y)+B
                budget = future_word_budget(env, n, word)
                assert W+C+B <= budget['total_upper']
                held_inputs += 1
                paths += 1
    out.update(exhaustiveOrdinaryPermutations=ordinary_inputs,
               heldOrdinaryInputs=held_inputs, actualArbitraryFutureWordHistories=paths)

    paid = divisor_histories = 0
    for env in envs:
        for n in (29, 61, 100):
            for trial in range(3):
                x = list(range(n)); rng.shuffle(x)
                prefix = tuple(g for g in env['generators'] if g < n)
                y, pW, pC, pB = ordinary(x, prefix)
                assert held(y, env['generators'])
                word = tuple(rng.randrange(1, n) for _ in range(5))+(1,)
                z, sW, sC, sB = ordinary(y, word)
                final, W, C, B = ordinary(x, prefix+word)
                budget = future_word_budget(env, n, word)
                assert final == z and z == tuple(range(n))
                assert (W, C, B) == (pW+sW, pC+sC, pB+sB)
                assert sW <= n*env['move_density_upper']-inv(z)
                assert W+C+B <= pW+pC+pB+budget['total_upper']
                paid += 1
    for d in (2, 3, 5):
        env = envs[2]
        for n in (77, 100, 143):
            x = list(range(n)); rng.shuffle(x)
            prefix = tuple(d*g for g in env['generators'] if d*g < n)
            y, pW, pC, pB = ordinary(x, prefix)
            assert held(y, tuple(d*g for g in env['generators']))
            word = tuple(d*g for g in (5, 3, 2, 1, 2, 1) if d*g < n)
            z, W, C, B = ordinary(y, word)
            oldinv = sum(inv(y[s::d]) for s in range(d))
            newinv = sum(inv(z[s::d]) for s in range(d))
            assert W <= oldinv-newinv <= n*env['move_density_upper']-newinv
            divisor_histories += 1
    out.update(actualPaidOriginalPrefixHistories=paid,
               actualDivisorPreservingWholeWordHistories=divisor_histories)

    family_checks = explicit_divisors = unit_bounds = 0
    for primes in [(2,3), (2,5), (3,5), (2,3,5), (2,3,7)]:
        family = prime_product_envelope(primes)
        env = semigroup_insertion_envelope(family['generators'], family['probabilities'])
        assert family['height'] == env['height']
        assert family['A1'] == env['A1'] and family['A2'] == env['A2']
        assert family['move_density_upper'] == env['move_density_upper']
        q = env['q']
        for p in primes:
            u = q//p; h = q+u
            assert env['apery'][u] == h and env['apery'][-u] == (p-1)*h
        for d, cap in env['divisor_values'].items():
            J = [p for p in primes if d % p == 0]
            assert F(q, d)*len(J) >= len(primes)
            assert cap >= env['kappa']
            explicit_divisors += 1
        for u in range(1, q):
            if gcd(q, u) != 1:
                continue
            total = sum(family['generators'][1:])
            assert env['apery'][u] >= total and env['apery'][-u] >= total
            single_H = q/(F(1, env['apery'][u])+F(1, env['apery'][-u]))
            assert single_H >= family['every_single_unit_height_lower']
            assert single_H/6 >= family['every_single_unit_price_lower']
            unit_bounds += 1
        family_checks += 1
    primes = []
    candidate = 2
    while len(primes) < 100:
        if all(candidate % d for d in range(2, isqrt(candidate)+1)):
            primes.append(candidate)
        candidate += 1
    huge = 0
    for k in (2, 3, 5, 10, 20, 50, 100):
        family = prime_product_envelope(primes[:k])
        assert family['q'] == prod(primes[:k])
        assert family['move_density_upper'] <= family['simple_upper']
        assert family['every_single_unit_price_lower']/family['simple_upper'] >= F(k, 2+F(24, family['q'])+F(12, family['q']**2))
        huge += 1
    out.update(exactPrimeProductAperyFamilies=family_checks,
               explicitPrimeProductDivisorChecks=explicit_divisors,
               allSmallUnitCertificateLowerChecks=unit_bounds,
               analyticPrimeProductNoQArrayCases=huge,
               largestPrimeProductBitLength=prod(primes).bit_length())
    unknowns = [semigroup_insertion_envelope((6,10,15), {3:F(1)}),
                semigroup_insertion_envelope((6,10,15), {3:F(1,2),4:F(1,2)}, max_work=1),
                semigroup_insertion_envelope((6,10,15), {3:F(1,2),4:F(1,2)}, max_modulus=3),
                prime_product_envelope((101,103), max_prime_checks=0)]
    assert all(e['status'] == 'UNKNOWN' and e['move_bound'] is None and 'move_density_upper' not in e for e in unknowns)
    out['unknownWithoutPartialMoveBounds'] = len(unknowns)
    rejects = 0
    for thunk in [lambda: prime_product_envelope((2,2)),
                  lambda: prime_product_envelope((2,9)),
                  lambda: semigroup_insertion_envelope((6,10,15), {1:0.5,2:0.5}),
                  lambda: semigroup_insertion_envelope((6,10,15), {1:F(1,2)}),
                  lambda: semigroup_insertion_envelope((6,10,15), {1:F(1)}, modulus=4),
                  lambda: future_word_budget(envs[0], 10, (10,))]:
        try:
            thunk()
        except ValueError:
            rejects += 1
    assert rejects == 6
    out['invalidClaimsRejected'] = rejects
    Path('scratch-root-divisor-cut-insertion-envelope-audit.json').write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding='utf8')
    print(json.dumps(out, ensure_ascii=False))


if __name__ == '__main__':
    main()
