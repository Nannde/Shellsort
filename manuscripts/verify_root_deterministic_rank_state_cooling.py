"""New 521: arithmetic maps, greedy common states, ALL-N graph dual and fees.

Calibrated small A is labelled and checked literally; it does not stand in
for the production uniform round proof. No old verifier/audit is run.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from random import Random
from math import gcd
import json
from collections import Counter
from scratch_root_deterministic_rank_state_cooling import (
    moment, held_profile, binary_retraction, stage_parameters,
    construct_entropy_suffix, AMPLITUDE,
)
from scratch_root_anchored_rank_transfer import (
    build_anchored_rank_transfer, certify_cycle_price, comparison_transfer,
)
from scratch_root_uniform_annealed_word_constructor import ordinary_word


def literal_map(a, g):
    q = len(a); B = {r+q*j for r,c in enumerate(a) for j in range(c)}
    counts = Counter(i % g for i in B)
    after = {r+g*j for r,c in counts.items() for j in range(c)}
    b = tuple(sum(i % q == r for i in after) for r in range(q))
    expected = {r+q*j for r,c in enumerate(b) for j in range(c)}
    assert after == expected
    offset = min(b)
    return tuple(v-offset for v in b), offset


def direct_counts(a, g):
    """Second arithmetic calculation: CRT start index, no height expansion."""
    q = len(a); e = gcd(q,g); period = g//e; result = [0]*g
    for s in range(g):
        for r, length in enumerate(a):
            if (s-r) % e:
                continue
            j = 0 if period == 1 else ((s-r)//e * pow(q//e, -1, period)) % period
            result[s] += max(0, (length-1-j)//period+1)
    return tuple(result)


def sparse_path_max(graph, n):
    values = [None]*len(graph['states']); values[graph['start']] = 0
    for _ in range(n):
        new = [None]*len(values)
        for u,v,r,w in graph['edges']:
            if values[u] is None:
                continue
            fee = values[u]+w
            if new[v] is None or fee > new[v]:
                new[v] = fee
        values = new
    q = graph['q']
    if 'offsetCap' in graph:
        cap = min(n//q, graph['offsetCap'])
        terminal = graph['terminalByCappedMinimumAndResidue'][cap][n % q]
    else:
        terminal = graph['terminalByLengthResidue'][n % q]
    return values[terminal]


def replay_greedy(gens, certificate):
    base = build_anchored_rank_transfer(gens, (), max_states=3000, max_edge_work=10000000)
    states = set(base['states']); checks = 0; strict = 0
    for stage in certificate['stages']:
        assert len(states) == stage['states_before']
        h = stage['h']; p = stage['power']; weights = Counter({a:1 for a in states})
        assert max(map(moment, states)) == stage['initial_max_moment']
        for chosen in stage['stage_word']:
            values = {}
            maps = {}
            for g in range(h | 1, 2*h, 2):
                images = {a:literal_map(a,g)[0] for a in weights}
                value = sum(weight*moment(images[a])**p for a,weight in weights.items())
                values[g] = value; maps[g] = images
                checks += 1
            assert chosen == min(values, key=lambda g:(values[g],g))
            before = sum(weight*moment(a)**p for a,weight in weights.items())
            assert values[chosen] < before
            strict += 1
            out = Counter()
            for a,weight in weights.items():
                out[maps[chosen][a]] += weight
            assert set(out) == {a for a in weights if held_profile(a,(chosen,))}
            weights = out
        states = set(weights)
        assert len(states) == stage['states_after']
        assert max(map(moment,states)) == stage['final_max_moment']
        assert stage['final_max_moment'] <= certificate['amplitude']*h*h
    return checks, strict


def main():
    rng = Random(521)
    audit = dict(status='passed', scope='finite checks; all-size theorem is note521')

    maps = translations = 0
    for q in range(1, 9):
        for _ in range(30):
            raw = [rng.randrange(16) for _ in range(q)]; least = min(raw)
            a = tuple(v-least for v in raw)
            for g in range(1, 25):
                got = binary_retraction(a,g)
                state, offset = literal_map(a,g)
                assert (got['state'], got['common_offset']) == (state,offset)
                assert got['gap_counts'] == direct_counts(a,g)
                maps += 1
                shift = rng.randrange(20)
                shifted = binary_retraction(tuple(v+shift for v in a),g)
                assert shifted['state'] == state and shifted['common_offset'] == offset+shift
                assert moment(tuple(v+shift for v in a)) == moment(a)
                translations += 1
    audit['independentLiteralRetractionMaps'] = maps
    audit['exactCommonPrefixTranslations'] = translations

    huge = 0
    for q in (2,3,5,8):
        for _ in range(12):
            a = tuple(rng.randrange(1 << 100) for _ in range(q))
            for g in (3,7,12,25,64):
                result = binary_retraction(a,g)
                assert result['gap_counts'] == direct_counts(a,g)
                assert result['moment'] == moment(result['state']) <= moment(a)
                huge += 1
    audit['independentHugeHeightCRTCounts'] = huge

    # All-size scalar proof constants, exact rational block decay and moment
    # split at T0; no production round claim is inferred from small examples.
    assert F(2047,2048)**2048 < F(1,2)
    stages = 0
    for count in list(range(1, 1001))+[1 << 100, 1 << 1000]:
        p = stage_parameters(count)['power']
        assert F(1, 1 << (p+1))+F(1, 1 << (2*p+1)) <= F(3,8)
        assert count <= 1 << (p-1)
        stages += 1
    splits = 0; T0 = 1 << 61; delta = F(1,1024); B0 = 1 << 50
    for p in range(1, 17):
        for z in (0,1,T0-1,T0,T0+1,2*T0):
            assert B0*z**(p-1) <= delta*z**p/2+B0*T0**(p-1)
            splits += 1
    audit['exactJointStageDecayCases'] = stages
    audit['exactMomentThresholdSplits'] = splits

    genslist = ((1,), (2,3), (3,4), (4,5), (5,6), (6,7), (3,5), (6,10,15))
    certificates = []; greedy = reductions = 0; entropy_drop = 0
    for gens in genslist:
        for amplitude in (1,2,AMPLITUDE):
            result = construct_entropy_suffix(gens, amplitude=amplitude, max_states=3000, max_work=10000000)
            assert result['word'] is not None
            if amplitude == AMPLITUDE or gens == (1,):
                assert result['status'] == 'PROVED_DETERMINISTIC_ENTROPY_SUFFIX'
            else:
                assert result['status'] == 'CALIBRATION_STAGE_CERTIFICATE'
                assert result['production_entropy_upper'] is None
            if result['stages']:
                checks, strict = replay_greedy(gens,result)
                greedy += checks; reductions += strict
                entropy_drop += any(s['states_after'] < s['states_before'] for s in result['stages'])
            if amplitude == AMPLITUDE:
                assert len(result['word']) <= 1+8192*result['entropy_sum']
                assert result['worst_total_per_size_upper'] <= (1 << 50)*(1+result['entropy_sum'])
            certificates.append((gens,result))
    audit['completeRetainedClassConstructors'] = len(certificates)
    audit['independentGreedyCandidatePotentials'] = greedy
    audit['strictActualGreedyPasses'] = reductions
    audit['constructorsWithStateEntropyReduction'] = entropy_drop

    # Exact graph cycle upper and literal small ALL-input class enumeration.
    cycles = finite = ordinary = prefixes = 0
    rows = []
    for gens, result in certificates:
        word = result['word']; q = result['old_modulus']
        if gens in ((1,), (6,10,15)):
            continue
        graph = build_anchored_rank_transfer(gens, word, max_states=3000, max_edge_work=30000000)
        cycle = certify_cycle_price(graph, max_cycle_work=10000000, max_cells=1000000)
        assert cycle['status'] == 'exact'
        rho = F(cycle['mean'])
        assert rho <= result['worst_total_per_size_upper']
        cycles += 1
        cmp = comparison_transfer(graph, max_states=10000, max_edge_work=30000000)
        assert cmp['status'] == 'exact'
        combined = dict(cmp)
        combined['edges'] = [(u,v,r,c+graph['edges'][j % len(graph['edges'])][3])
                             for j,(u,v,r,c) in enumerate(cmp['edges'])]
        for n in (1,2,3,4,7,8,9,13,20,33,64):
            value = sparse_path_max(combined,n)+sum(max(0,n-g) for g in word)
            assert value <= result['worst_total_per_size_upper']*n
            finite += 1
        if gens == (4,5) and result['amplitude'] == 1:
            rows.append(dict(generators=gens, word=word, states=result['initial_states'],
                             stageEntropy=result['entropy_sum'], wholeMoveCyclePrice=str(rho),
                             wholeComparisonLeading=str(rho+len(word)),
                             activeStages=[s for s in result['stages'] if s['actual_rounds']]))
        for n in range(1,9):
            for x in permutations(range(n)):
                if not all(x[i] < x[i+g] for g in gens for i in range(n-g)):
                    continue
                legal = tuple(g for g in word if g < n)
                out = ordinary_word(x,legal)
                assert out[0] == tuple(range(n))
                assert sum(out[1:]) <= result['worst_total_per_size_upper']*n
                ordinary += 1
        for n in (5,8,13,32,65):
            raw = tuple(rng.sample(range(n),n))
            P = tuple(g for g in sorted(gens,reverse=True) if g < n)
            x, PW, PC, PB = ordinary_word(raw,P)
            assert all(x[i] < x[i+g] for g in gens for i in range(n-g))
            suffix = tuple(g for g in word if g < n)
            out,W,C,B = ordinary_word(x,suffix)
            together = ordinary_word(raw,P+suffix)
            assert together == (out,PW+W,PC+C,PB+B)
            assert out == tuple(range(n))
            assert W+C+B <= result['worst_total_per_size_upper']*n
            prefixes += 1
    audit.update(exactIndependentCycleDuals=cycles, exactFiniteAllEntryGraphMaxima=finite,
                 exhaustiveOrdinaryRetainedInputs=ordinary, actualPaidPrefixCompositions=prefixes,
                 nonemptyGreedyCalibrationRows=rows)

    unknown = 0
    result = binary_retraction((0,10**100),1000000,work_limit=1)
    assert result['status'] == 'UNKNOWN' and result['state'] is None; unknown += 1
    result = construct_entropy_suffix((6,7),max_states=1)
    assert result['status'] == 'UNKNOWN' and result['word'] is None; unknown += 1
    result = construct_entropy_suffix((4,5),amplitude=1,max_work=1)
    assert result['status'] == 'UNKNOWN' and result['word'] is None; unknown += 1
    result = construct_entropy_suffix((4,5),amplitude=1,max_passes=0)
    assert result['status'] == 'UNKNOWN' and result['word'] is None; unknown += 1
    audit['actualResourceUnknownBranches'] = unknown

    Path('scratch-root-deterministic-rank-state-cooling-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__ == '__main__':
    main()
