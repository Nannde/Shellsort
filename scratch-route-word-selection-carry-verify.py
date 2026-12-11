"""Independent literal numeric verification of the NEW unregistered route.

Writes ONLY scratch-route-word-selection-carry-audit.json. Does not run any
old verifier or registration, and never loads a frozen audit as evidence.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
from random import Random
import importlib.util
import json

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('new_carry_route', ROOT/'scratch-route-word-selection-carry.py')
route = importlib.util.module_from_spec(spec)
spec.loader.exec_module(route)
from scratch_root_anchored_rank_transfer import certify_cycle_price


def insertion(x, word, marker=None):
    a = list(x)
    W = C = wm = 0
    for g in word:
        for i in range(g, len(a)):
            key, j = a[i], i
            while j >= g:
                C += 1
                if a[j-g] < key:
                    break
                a[j] = a[j-g]
                j -= g
                W += 1
                wm += key == marker
            a[j] = key
    B = sum(max(0, len(a)-g) for g in word)
    return tuple(a), W, C, B, wm


def numeric_edge(a, r, word):
    q = len(a)
    low = sorted(s+q*k for s in range(q) for k in range(a[s]))
    marker = len(low)
    z = r+q*a[r]
    n = q*(max(a)+1)
    x = [None]*n
    for key, site in enumerate(low):
        x[site] = key
    x[z] = marker
    key = marker+1
    for i in range(n):
        if x[i] is None:
            x[i] = key
            key += 1
    return insertion(x, word, marker)[4]


def held(x, gens):
    return all(x[i] < x[i+g] for g in gens for i in range(len(x)-g))


def random_held(n, gens, rng):
    remaining = set(range(n))
    x = [None]*n
    for rank in range(n):
        choices = [i for i in remaining if all(i-g not in remaining for g in gens if i-g >= 0)]
        site = rng.choice(choices)
        remaining.remove(site)
        x[site] = rank
    assert held(x, gens)
    return tuple(x)


def literal_closed_replica(graph, x, word, fields, carry):
    q = graph['q']
    big = tuple(value+b*len(x) for b in range(q) for value in x)
    pos = [0]*len(big)
    for site, rank in enumerate(big):
        pos[rank] = site
    idx = {a: i for i, a in enumerate(graph['states'])}
    edges = {(u, r): (j, v) for j, (u, v, r, _) in enumerate(graph['edges'])}
    counts = [0]*q
    u = 0
    fee = F(0)
    carries = 0
    for site in pos:
        r = site % q
        assert site == r+q*counts[r]
        j, v = edges[u, r]
        fee += fields[j]
        carries += carry[j]
        counts[r] += 1
        least = min(counts)
        state = tuple(c-least for c in counts)
        assert v == idx[state]
        u = v
    assert u == 0 and carries == len(x)
    assert insertion(big, word)[1] == q*insertion(x, word)[1]
    return fee, carries


def main():
    count = Counter()
    rng = Random(20261016)
    rows = []
    cases = [((2,3), 2, ((1,), (3,1), (5,3,1), (3,2,1))),
             ((3,4), 3, ((1,), (2,1), (5,2,1), (5,1))),
             ((4,5), 4, ((1,), (3,1), (6,3,1), (3,2,1))),
             ((3,4), 6, ((1,), (2,1), (5,2,1), (5,1)))]
    for gens, q, words in cases:
        graph = route.graph_at_modulus(gens, modulus=q, max_states=4000, max_work=20000000)
        assert graph['status'] == 'exact'
        geo = route.carry_geometry(graph)
        for j, (u, v, r, _) in enumerate(graph['edges']):
            raw = tuple(a+int(i == r) for i, a in enumerate(graph['states'][u]))
            c = min(raw)
            assert c in (0,1) and c == geo['carry'][j]
            assert tuple(a-c for a in raw) == graph['states'][v]
            assert sum(graph['states'][v])-sum(graph['states'][u]) == 1-q*c
            count['literalRankCarryEdges'] += 1
        cs = route.shellsort_candidates(graph, words)
        for c in cs:
            for j, (u, v, r, _) in enumerate(graph['edges']):
                assert c['fields'][j] == numeric_edge(graph['states'][u], r, c['word'])
                count['literalWholeWordMarkerFees'] += 1
            # Ordinary exact cycle dual -> carry dual -> original dual, with
            # arbitrary baseline including negative carry ceilings.
            g = dict(graph, edges=[(u,v,r,int(c['fields'][j])) for j,(u,v,r,_) in enumerate(graph['edges'])])
            exact = certify_cycle_price(g, max_cycle_work=30000000, max_cells=5000000)
            assert exact['status'] == 'exact'
            H = tuple(F(v, exact['denominator']) for v in exact['potentialScaled'])
            rho = F(exact['mean'])
            for b in (F(-1), F(0), rho, rho+1):
                converted = route.ordinary_to_carry(graph, c['fields'], H, rho, b)
                assert converted['status'] == 'PROVED_ALL_LENGTH_CARRY_DUAL'
                assert converted['ordinary_potential'] == H
                assert converted['density'] == rho
                count['losslessOrdinaryCarryConversions'] += 1
        # A signed field need not be a positive move bill. The conversion
        # remains valid without dropping negative refunds.
        for trial in range(3):
            signed = tuple(rng.randrange(-4,8) for _ in graph['edges'])
            sg = dict(graph, edges=[(u,v,r,signed[j]) for j,(u,v,r,_) in enumerate(graph['edges'])])
            exact = certify_cycle_price(sg, max_cycle_work=30000000, max_cells=5000000)
            H = tuple(F(v, exact['denominator']) for v in exact['potentialScaled'])
            conv = route.ordinary_to_carry(graph, signed, H, F(exact['mean']), F(1,3))
            assert conv['status'] == 'PROVED_ALL_LENGTH_CARRY_DUAL'
            count['signedLosslessConversions'] += 1
        for mode in ('moves', 'total_all_n', 'total_target_n'):
            a, b = (1,0) if mode == 'moves' else (2,2)
            target = 7 if mode == 'total_target_n' else None
            candidates = route.shellsort_candidates(graph, words, probabilities=(F(1,10),F(2,10),F(3,10),F(4,10)),
                                                    move_multiplier=a, scan_multiplier=b, target_n=target)
            selected = route.select_common_word(graph, candidates, base=16)
            assert selected['status'] == 'EXACT_COMMON_FIXED_WORD_SELECTED'
            assert selected['selected_mass'] <= selected['expected_mass']
            previous = selected['expected_mass']
            for t in selected['trace']:
                assert t['conditional_mass'] <= previous
                previous = t['conditional_mass']
                count['commonPrefixConditionalExpectations'] += 1
            d = selected['density']
            H = selected['ordinary_potential']
            assert all(selected['fields'][j] <= d+H[v]-H[u]
                       for j,(u,v,r,_) in enumerate(graph['edges']))
            assert selected['density'] <= selected['expected_density']
            count['selectedFullAllEdgeDuals'] += 1
            sizes = (7,) if target else range(1,8)
            for n in sizes:
                for x in permutations(range(n)):
                    if not held(x, gens):
                        continue
                    result = insertion(x, selected['word'])
                    cost = result[1] if mode == 'moves' else sum(result[1:4])
                    assert cost <= n*d
                    assert result[0] == tuple(range(n))
                    count['allOrdinaryHeldInputCostBounds'] += 1
                    if count['allOrdinaryHeldInputCostBounds'] % 37 == 0:
                        fee, carries = literal_closed_replica(graph, x, selected['word'], selected['fields'], geo['carry'])
                        expected = a*q*result[1] + b*q*n*(F(result[3],n) if target else len(selected['word']))
                        assert fee == expected and fee <= q*n*d
                        count['literalClosedReplicaBounds'] += 1
            if target is None:
                for n in (11,22,47,82):
                    x = random_held(n, gens, rng)
                    result = insertion(x, selected['word'])
                    cost = result[1] if mode == 'moves' else sum(result[1:4])
                    assert cost <= n*d
                    fee, carries = literal_closed_replica(graph, x, selected['word'], selected['fields'], geo['carry'])
                    assert fee <= q*n*d
                    count['largerLiteralClosedReplicaBounds'] += 1
            rows.append(dict(generators=gens, q=q, states=len(graph['states']), edges=len(graph['edges']),
                             carry_edges=geo['count'], mode=mode, selected_word=selected['word'],
                             density=str(d), expected_density=str(selected['expected_density'])))
        # Pay a physical ORIGINAL prefix imposing this actual retained class.
        n = 13
        total_candidates = route.shellsort_candidates(graph, words, move_multiplier=2, scan_multiplier=2, target_n=n)
        selected = route.select_common_word(graph, total_candidates, base=16)
        for trial in range(10):
            x = tuple(rng.sample(range(n), n))
            prefix = insertion(x, gens)
            assert held(prefix[0], gens)
            suffix = insertion(prefix[0], selected['word'])
            whole = insertion(x, gens+selected['word'])
            assert whole[1:4] == tuple(prefix[i]+suffix[i] for i in range(1,4))
            assert sum(whole[1:4]) <= sum(prefix[1:4])+n*selected['density']
            count['paidSameOriginalPrefixBounds'] += 1
    # Resource gates expose no incomplete claimed upper.
    graph = route.graph_at_modulus((3,4))
    cs = route.shellsort_candidates(graph, ((1,), (2,1)))
    for kwargs in (dict(max_work=0), dict(max_exponent=0)):
        r = route.select_common_word(graph, cs, **kwargs)
        assert r['status'] == 'UNKNOWN' and r['word'] is None and r['density'] is None
        count['unknownLimits'] += 1
    r = route.select_common_word(dict(status='UNKNOWN'), cs)
    assert r['status'] == 'UNKNOWN' and r['density'] is None
    count['unknownLimits'] += 1
    bad = route.noncarry_potential(graph, cs[0]['fields'])
    h = tuple(0 for _ in graph['states'])
    rejected = route.check_carry_certificate(graph, cs[0]['fields'], h, -100, -100)
    assert rejected['status'] == 'REJECTED'
    count['invalidDualRejected'] += 1
    audit = dict(status='passed', counts=dict(count), cases=rows,
                 scope='finite literal verification; all-N conclusions follow the analytic carry proof')
    path = ROOT/'scratch-route-word-selection-carry-audit.json'
    path.write_text(json.dumps(audit, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(audit, ensure_ascii=False))


if __name__ == '__main__':
    main()
