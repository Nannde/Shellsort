"""Independent checks for new section528; writes only its own new audit."""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from random import Random
import json
import sympy as sy

from scratch_root_bounded_queue_actual_insertion import (
    insertion_sandwich, insertion_dual, checked_insertion_edge,
    packed_insertion_cycle, finite_insertion_source, divisor_insertion_bound,
)
from scratch_root_rank_block_cycle_envelope import (
    graph_at_modulus, intrinsic_cycle_certificate,
)


def held(x, gaps):
    return all(x[i] < x[i+h] for h in gaps for i in range(len(x)-h))


def ordinary(x, word):
    x = list(x)
    W = C = B = 0
    for h in word:
        for i in range(h, len(x)):
            B += 1
            v = x[i]
            j = i
            while j >= h:
                C += 1
                if x[j-h] <= v:
                    break
                x[j] = x[j-h]
                W += 1
                j -= h
            x[j] = v
    return tuple(x), W, C, B


def inv(x):
    return sum(x[i] > x[j] for i in range(len(x)) for j in range(i+1, len(x)))


def literal_final1_rankspan(x):
    x = list(x)
    span = 0
    moves = 0
    for i in range(1, len(x)):
        v = x[i]
        j = i
        while j and x[j-1] > v:
            span += x[j-1]-v
            moves += 1
            x[j] = x[j-1]
            j -= 1
        x[j] = v
    return moves, span


def independent_low_fee(state, j):
    q = len(state)
    B = {s+q*k for s in range(q) for k in range(state[s])}
    position = j+q*state[j]
    return sum(i not in B for i in range(position))


def direct_psi(state, H):
    q = len(state)
    beta = [s+q*state[s] for s in range(q)]
    m = F(sum(beta), q)
    c = [v-m for v in beta]
    var = sum(v*v for v in c)/q
    M = var/2-F(q*q-1, 24)
    return (F(1, 2)-F(q-2, 2*H))*M+sum(v**3 for v in c)/(6*q*H)


def polygon_quantities(beta, v):
    q = len(beta)
    m = F(sum(beta), q)
    var = sum((x-m)**2 for x in beta)/q
    A = 0
    ds = [beta[(s+1) % q]-beta[s] for s in range(q)]
    for s in range(q):
        x, y = beta[s]-v, beta[(s+1) % q]-v
        if x*y >= 0:
            A += F(abs(x)+abs(y), 2)
        else:
            A += F(x*x+y*y, 2*abs(y-x))
    return m, var, A/q, var-F(sum(d*d for d in ds), 6*q), ds


def symbolic_checks():
    h, v, B = sy.symbols('h v B')
    m = h*h/2+B*h
    second = h**3/3+B*h*h
    absmean = (v*v+(h-v)**2)/2+(1-h-B)*v+B*(h-v)
    objective = (absmean+second-2*m*m+2*v*m-v*v)/2
    star = (h*h*(1-2*h)+h*(2*v+1)-2*v)/(4*h*h)
    square = h*h*(B-star)**2+(1-h)**2*(4*h**3+5*h*h+12*v*(h-v))/(48*h*h)
    assert sy.cancel(sy.Rational(1, 6)-objective-square) == 0
    q, c, V, H = sy.symbols('q c V H', nonzero=True)
    dM = c+(q-1)/2
    dC = 3*q*(c*c-V)+3*q*(q-2)*c+q*(q-1)*(q-2)
    dPsi = (sy.Rational(1, 2)-(q-2)/(2*H))*dM+dC/(6*q*H)
    expect = c/2+(c*c-V)/(2*H)+(q-1)/4-(q-1)*(q-2)/(12*H)
    assert sy.expand(dPsi-expect) == 0
    return 2


def main():
    out = dict(status='passed', symbolicAllParameterIdentities=symbolic_checks())
    models = edges = polygon_checks = low_checks = prices = 0
    configs = [(2, 1), (2, 2), (3, 2), (2, 4)]
    for q in range(2, 7):
        for a, b in configs:
            data = insertion_sandwich(q, a, b)
            gr = graph_at_modulus(data['generators'], (1,), max_states=800,
                                  max_work=10000000)
            if gr['status'] != 'exact':
                continue
            models += 1
            H, r, g = data['height'], data['generators'][1], data['generators'][2]
            for u, w, j, fee in gr['edges']:
                state, after = gr['states'][u], gr['states'][w]
                cert = checked_insertion_edge(state, j, a, b)
                assert fee == cert['fee'] == independent_low_fee(state, j)
                low_checks += 1
                assert insertion_dual(state, a, b) == direct_psi(state, H)
                assert insertion_dual(after, a, b) == direct_psi(after, H)
                assert fee <= data['move_density_upper']+direct_psi(after, H)-direct_psi(state, H)
                beta = [s+q*state[s] for s in range(q)]
                v = beta[j]
                mean, var, meanabs, varcont, ds = polygon_quantities(beta, v)
                assert all(-r <= d <= g for d in ds)
                assert max(beta)-min(beta) <= H
                assert sum(ds) == 0
                assert F(sum(d*d for d in ds), q) <= r*g
                assert F(sum(abs(d) for d in ds), q) <= 2*H/q
                discabs = F(sum(abs(x-v) for x in beta), q)
                assert 0 <= discabs-meanabs <= F(sum(abs(d) for d in ds), 4*q)
                assert meanabs/2+(varcont-(v-mean)**2)/(2*H) <= H/6
                assert discabs/2+(var-(v-mean)**2)/(2*H) <= H/6+H/(4*q)+F(a+b, 12)
                c = v-mean
                eps = F(fee)-(c+discabs)/2
                assert 0 <= eps <= q-1
                polygon_checks += 1
                edges += 1
            ce = intrinsic_cycle_certificate(gr, max_cycle_work=6000000)
            if ce['status'] == 'exact':
                cycle = packed_insertion_cycle(q, a, b)
                assert data['move_density_lower'] <= cycle['density'] <= F(ce['mean']) <= data['move_density_upper']
                prices += 1
    out.update(completeActualModels=models, independentActualLowFees=low_checks,
               allModelEdges=edges, exactPolygonEdgeChecks=polygon_checks,
               exactGlobalMovePriceSandwiches=prices)

    cycles = huge = 0
    for q in range(2, 46):
        for a, b in [(2, 1), (2, 2), (3, 5), (8, 1)]:
            cycle = packed_insertion_cycle(q, a, b)
            assert cycle['status'] == 'EXACT_ACTUAL_INSERTION_PACKED_CYCLE'
            independent = sum(independent_low_fee(s, j)
                              for s, j, t, e in cycle['cycle']['cycle'])
            assert F(independent, q) == cycle['density']
            cycles += 1
    for q, a, b in [(3, 2**100, 2**99), (7, 10**35, 1), (4, 2, 10**30)]:
        # Compact formula states are huge, so use no expanded LOW-set here.
        cycle = packed_insertion_cycle(q, a, b)
        assert cycle['status'] == 'EXACT_ACTUAL_INSERTION_PACKED_CYCLE'
        huge += 1
    out.update(actualPackedMoveCycles=cycles, hugeHeightCompactMoveCycles=huge)

    all_inputs = all_held = nonmultiple = 0
    for n in range(1, 9):
        cases = [(q, a, b, insertion_sandwich(q, a, b))
                 for q, a, b in [(2, 2, 1), (3, 2, 1), (3, 2, 2), (4, 2, 1)]]
        for x in permutations(range(n)):
            all_inputs += 1
            for q, a, b, data in cases:
                if not held(x, data['generators']):
                    continue
                y, W, C, B = ordinary(x, (1,))
                assert y == tuple(range(n)) and W == inv(x)
                assert W <= n*data['move_density_upper'] and W <= C <= W+B
                positions = [0]*n
                for i, v in enumerate(x):
                    positions[v] = i
                state = [0]*q
                pathfee = 0
                assert direct_psi(state, data['height']) == 0
                for p in positions:
                    j = p % q
                    assert p == j+q*state[j]
                    pathfee += independent_low_fee(state, j)
                    state[j] += 1
                assert pathfee == W and direct_psi(state, data['height']) == 0
                all_held += 1
                nonmultiple += n % q != 0
    out.update(exhaustiveOrdinaryPermutations=all_inputs,
               exhaustiveHeldInputs=all_held, nonmultipleHeldInputs=nonmultiple)

    sources = source_nonmultiple = active = prefix_checks = 0
    for q in range(2, 13):
        for a, b in [(2, 1), (2, 2), (3, 2)]:
            cycle = packed_insertion_cycle(q, a, b)
            bridge = q*cycle['height']
            for n in sorted({1, q-1, q+1, max(1, bridge-1), bridge+1,
                             bridge+5*q+3, bridge+11*q+1}):
                src = finite_insertion_source(n, q, a, b)
                x = src['input']
                data = cycle['scalar']
                assert tuple(sorted(x)) == tuple(range(n)) and held(x, data['generators'])
                assert src['moves'] == inv(x)
                y, W, C, B = ordinary(x, (1,))
                assert y == tuple(range(n)) and W == src['moves']
                assert src['lower'] <= W <= src['upper']
                assert src['actual_rankspan_sum'] == F(sum((i-v)**2 for i, v in enumerate(x)), 2)
                actual_moves, actual_span = literal_final1_rankspan(x)
                assert actual_moves == W and actual_span == src['actual_rankspan_sum']
                assert src['excess_refund'] == src['actual_rankspan_sum']-W >= 0
                prefix = tuple(g for g in data['generators'] if g < n)
                middle, pW, pC, pB = ordinary(x, prefix)
                assert middle == x and pW == 0 and pC == pB == sum(n-g for g in prefix)
                z, tW, tC, tB = ordinary(x, prefix+(1,))
                assert z == y and tW == W and tC == pC+C and tB == pB+B
                prefix_checks += 1
                sources += 1
                source_nonmultiple += n % q != 0
                active += src['repeated_cycles'] > 0
    out.update(finiteOrdinaryMoveSources=sources, nonmultipleFiniteSources=source_nonmultiple,
               nonemptyActualCycleSources=active, paidFixedPointPrefixHistories=prefix_checks,
               literalSameSourceExchangeRankspanHistories=sources)

    rng = Random(528)
    scaled = arbitrary_paid = 0
    for d in (1, 2, 3, 5):
        for q, a, b in [(2, 2, 1), (3, 2, 2), (4, 3, 2)]:
            n = d*(9*q*q+7)+2
            gens = insertion_sandwich(q, a, b)['generators']
            x = [None]*n
            offset = 0
            for s in range(min(d, n)):
                sites = list(range(s, n, d))
                local = finite_insertion_source(len(sites), q, a, b)['input']
                for i, v in zip(sites, local):
                    x[i] = offset+v
                offset += len(sites)
            assert tuple(sorted(x)) == tuple(range(n))
            assert held(x, tuple(d*g for g in gens))
            bound = divisor_insertion_bound(n, d, q, a, b)
            y, W, C, B = ordinary(x, (d,))
            assert W <= bound['moves_upper'] and C <= bound['comparisons_upper'] and B == bound['scans']
            assert W+C+B <= bound['total_upper']
            scaled += 1
            for _ in range(3):
                raw = list(range(n)); rng.shuffle(raw)
                prefix = tuple(d*g for g in gens if d*g < n)
                y, pW, pC, pB = ordinary(raw, prefix)
                assert held(y, tuple(d*g for g in gens))
                z, sW, sC, sB = ordinary(y, (d,))
                final, W, C, B = ordinary(raw, prefix+(d,))
                assert final == z and (W, C, B) == (pW+sW, pC+sC, pB+sB)
                assert W+C+B <= pW+pC+pB+bound['total_upper']
                arbitrary_paid += 1
    out.update(actualDivisorScaledSources=scaled, actualPaidArbitraryAcquisitionHistories=arbitrary_paid)

    continuum_cases = 0
    for hden in (2, 3, 7, 17):
        for hnum in range(1, hden+1):
            h = F(hnum, hden)
            for Bpart in range(5):
                B = (1-h)*Bpart/4
                for vpart in range(9):
                    v = h*vpart/8
                    m = h*h/2+B*h
                    ex2 = h**3/3+B*h*h
                    exabs = (v*v+(h-v)**2)/2+(1-h-B)*v+B*(h-v)
                    assert (exabs+ex2-2*m*m+2*v*m-v*v)/2 <= F(1, 6)
                    continuum_cases += 1
    out['exactContinuumEndpointCases'] = continuum_cases
    for exponent in (100, 1000, 10000):
        data = insertion_sandwich(2**exponent)
        assert data['move_density_lower'] < data['move_density_upper']
    out['hugeScalarNoGraphCases'] = 3
    unknown = packed_insertion_cycle(100, max_work=2)
    assert unknown['status'] == 'UNKNOWN' and unknown['cycle'] is None and unknown['density'] is None
    unknown2 = finite_insertion_source(100, 3, max_size=4)
    assert unknown2['status'] == 'UNKNOWN' and unknown2['input'] is None and unknown2['moves'] is None
    out['unknownNoPartialClaims'] = 2
    rejects = 0
    for args in [(1, 2, 2), (2, 1, 2), (3, 2, 0), (True, 2, 2)]:
        try:
            insertion_sandwich(*args)
        except ValueError:
            rejects += 1
    assert rejects == 4
    out['invalidParametersRejected'] = rejects
    Path('scratch-root-bounded-queue-actual-insertion-audit.json').write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding='utf8')
    print(json.dumps(out, ensure_ascii=False))


if __name__ == '__main__':
    main()
