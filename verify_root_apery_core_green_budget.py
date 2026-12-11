"""New522 independent arithmetic, phase quotient, real slack and core covers.

Writes ONLY the new522 audit. No registered mutating driver is run.
"""
from pathlib import Path
from fractions import Fraction as F
from random import Random
from itertools import permutations,combinations
from math import gcd
import json
from scratch_root_apery_core_green_budget import (
    apery_history,green_envelope,binary_slack,canonical_core,core_phases,
    construct_core_cover_suffix,certify_schedule,CORE_THRESHOLD,exact_bad_core_cover,
)
from scratch_root_anchored_rank_transfer import build_anchored_rank_transfer
from scratch_root_deterministic_rank_state_cooling import moment,binary_retraction
from scratch_root_uniform_annealed_word_constructor import ordinary_word
from scratch_root_periodic_odd_gap_annealing import pratt_below


def membership(gens,limit):
    flags = [True]+[False]*limit
    for value in range(1,limit+1):
        flags[value] = any(g <= value and flags[value-g] for g in gens)
    return flags


def independent_apery(gens,q):
    # Finite ordinary integer DP, independently of the residue shortest path.
    bound = max(gens)*q+q
    flags = membership(gens,bound)
    out = [None]*q
    for i,yes in enumerate(flags):
        if yes and out[i % q] is None:
            out[i % q] = i
    assert all(v is not None for v in out)
    return tuple(out)


def beta(a):
    q = len(a)
    return frozenset(r+q*j for r,c in enumerate(a) for j in range(c))


def core_beta(B):
    d = 0
    while d in B:
        d += 1
    return frozenset(v-d for v in B if v >= d)


def held(B,g):
    return all(v < g or v-g in B for v in B)


def literal_pass(B,g):
    counts = {}
    for v in B:
        counts[v % g] = counts.get(v % g,0)+1
    return frozenset(r+g*j for r,c in counts.items() for j in range(c))


def independent_cores(gens,w):
    q = len(w); c = max(w)-q+1
    flags = membership(gens,max(0,c))
    holes = [k for k in range(1,c) if not flags[k]]
    assert len(holes) <= 16
    answer = set()
    for mask in range(1 << len(holes)):
        B = frozenset(h for j,h in enumerate(holes) if mask >> j & 1)
        if all(held(B,g) for g in gens):
            answer.add(B)
    return answer


def qcounts(x,tau,q):
    return tuple(sum(value < tau for value in x[r::q]) for r in range(q))


def main():
    rng = Random(522)
    audit = dict(status='passed',scope='finite checks; all-size proof is note522')
    updates = direct_minima = 0
    for _ in range(400):
        q = rng.randrange(2,20)
        gens = (q,q*rng.randrange(1,7)+1,q*rng.randrange(1,5)+rng.randrange(1,q))
        word = tuple(rng.randrange(1,50) for _ in range(8))
        history = apery_history(gens,word)['history']; current = list(gens)
        assert history[0]['apery'] == independent_apery(current,q)
        for j,g in enumerate(word):
            old = history[j]['apery']; current.append(g)
            w = history[j+1]['apery']
            assert w == independent_apery(current,q)
            period = q//gcd(q,g)
            brute = tuple(min(k*g+old[(r-k*g) % q] for k in range(period)) for r in range(q))
            assert w == brute
            assert history[j+1]['green'] <= history[j]['green']
            updates += 1; direct_minima += q
    audit['independentIntegerDPAperyUpdates'] = updates
    audit['independentMinPlusResidues'] = direct_minima

    huge = 0
    for q in range(2,17):
        r = q*(1 << 100)+1
        result = apery_history((q,r),(r+q+1,1 << 110,3,1))
        assert result['history'][0]['green'] == F((q*q-1)*(r*r-1),24)
        assert result['history'][-1]['green'] == 0
        for j,g in enumerate((r+q+1,1 << 110,3,1)):
            old = result['history'][j]['apery']; w = result['history'][j+1]['apery']
            period = q//gcd(q,g)
            assert w == tuple(min(k*g+old[(r-k*g) % q] for k in range(period)) for r in range(q))
            huge += 1
    audit['hugeHeightNoEnumerationUpdates'] = huge

    genslist = ((1,),(2,3),(3,4),(4,5),(5,6),(6,7),(3,5),(6,10,15),(4,6,9))
    data = {}; products = phases = retractions = 0; pairmax = 0
    for gens in genslist:
        graph = build_anchored_rank_transfer(gens,(),max_states=3000,max_edge_work=10000000)
        q = graph['q']; w = tuple(graph['apery']); C = independent_cores(gens,w)
        states = set(map(tuple,graph['states']))
        keys = {canonical_core(a) for a in states}
        assert set(map(beta,keys)) == C and len(states) == q*len(C)
        for a in states:
            R = binary_slack(a,w)
            assert R['moment'] == moment(a)
            assert R['moment']+R['slack'] == green_envelope(w)
            assert canonical_core(a) in keys
            assert a in core_phases(canonical_core(a))
            phases += 1; products += q*q
        for a in keys:
            expected = core_beta(beta(a))
            assert beta(a) == expected
            for g in (1,2,3,5,8,11):
                target = core_beta(literal_pass(beta(a),g))
                for phase in core_phases(a):
                    got = binary_retraction(phase,g)['state']
                    assert beta(canonical_core(got)) == target
                    retractions += 1
        if len(gens) == 2:
            p,r = gens
            exact = F((p*p-1)*(r*r-1),24)
            assert max(map(moment,states)) == exact == green_envelope(w)
            attainer = tuple((w[s]-s)//q for s in range(q))
            assert attainer in states and moment(attainer) == exact
            pairmax += 1
        data[gens] = (graph,w,C)
    audit.update(nonnegativeDirectedSlackProducts=products,exactQPhaseStates=phases,
                 actualPhaseQuotientRetractions=retractions,independentPairMaxima=pairmax)

    histories = cuts = transports = decreases = 0
    for gens in genslist[1:]:
        q = min(gens)
        for n in (5,8,13,32,65):
            raw = tuple(rng.sample(range(n),n))
            prefix = tuple(g for g in sorted(gens,reverse=True) if g < n)
            x = ordinary_word(raw,prefix)[0]
            word = tuple(rng.randrange(1,n) for _ in range(6))+(1,)
            history = apery_history(gens,word)['history']
            for j,g in enumerate(word):
                w = history[j]['apery']; G = history[j]['green']
                old_Q = sum((i-v)**2 for i,v in enumerate(x))
                old_R = sum(binary_slack(qcounts(x,t,q),w)['slack'] for t in range(1,n))
                assert old_Q == 2*sum(moment(qcounts(x,t,q)) for t in range(1,n))
                y = ordinary_word(x,(g,))[0]
                new_w = history[j+1]['apery']; new_G = history[j+1]['green']
                new_Q = sum((i-v)**2 for i,v in enumerate(y))
                new_R = sum(binary_slack(qcounts(y,t,q),new_w)['slack'] for t in range(1,n))
                assert F(old_Q-new_Q,2) == (n-1)*(G-new_G)+new_R-old_R
                if new_R < old_R:
                    decreases += 1
                cuts += 2*(n-1); transports += 1; x = y
            assert x == tuple(range(n)); histories += 1
    audit.update(actualPaidPrefixHistories=histories,actualAllRankSlackCuts=cuts,
                 exactSameHistoryGreenTransports=transports,actualSlackDecreases=decreases)

    greedy = order_checks = covered = 0; covercerts = []; active_rows = []
    exactcovers = necessity = 0; minimum_rows = []
    for gens in genslist:
        initial_C = data[gens][2]
        for threshold in (1,2,CORE_THRESHOLD):
            result = construct_core_cover_suffix(gens,threshold=threshold,max_states=3000,max_work=10000000)
            assert result['word'] is not None
            assert all(a>b for a,b in zip(result['word'],result['word'][1:]))
            C = set(initial_C)
            for stage in result['stages']:
                h = stage['h']; limit = threshold*h*h
                size = lambda B:sum(B)-len(B)*(len(B)-1)//2
                bad = {B for B in C if size(B) > limit}
                assert len(bad) == stage['bad_cores']
                profiles = [tuple(sum(v % min(gens) == r for v in B) for r in range(min(gens))) for B in C]
                optimal = exact_bad_core_cover(profiles,h,threshold=threshold)
                assert optimal['status'] == 'EXACT_PROVIDED_CORE_COVER'
                assert optimal['size'] <= stage['actual_rounds']
                assert all(any(not held(B,g) for g in optimal['support']) for B in bad)
                for k in range(optimal['size']):
                    for support in combinations(range(h | 1,2*h,2),k):
                        witness = next(B for B in bad if all(held(B,g) for g in support))
                        out = witness
                        for g in support:
                            out = literal_pass(out,g)
                        assert out == witness and size(out)>limit
                        necessity += 1
                if optimal['size']>1:
                    minimum_rows.append(dict(generators=gens,h=h,threshold=threshold,
                                             bad=optimal['bad_cores'],minimum=optimal['size'],support=optimal['support']))
                exactcovers += 1
                for chosen in stage['selected_in_greedy_order']:
                    counts = {g:sum(not held(B,g) for B in bad) for g in range(h | 1,2*h,2)}
                    assert chosen == min(counts,key=lambda g:(-counts[g],g))
                    assert counts[chosen] > 0
                    bad = {B for B in bad if held(B,chosen)}; greedy += len(counts)
                assert not bad
                target = {B for B in C if all(held(B,g) for g in stage['stage_word'])}
                assert len(target) == stage['cores_after']
                for order in permutations(stage['stage_word']):
                    images = set()
                    for B in C:
                        out = B
                        for g in order:
                            out = core_beta(literal_pass(out,g))
                        images.add(out)
                    assert images == target
                    order_checks += 1
                assert all(size(B) <= limit for B in target)
                covered += stage['bad_cores']; C = target
            if any(s['actual_rounds'] > 1 for s in result['stages']):
                active_rows.append(dict(generators=gens,threshold=threshold,word=result['word'],
                                        initialCores=result['initial_cores'],entropy=result['core_entropy']))
            covercerts.append((gens,result))
    audit.update(completeCoreCoverConstructors=len(covercerts),independentGreedyHitCandidates=greedy,
                 independentWithinStageOrders=order_checks,completeCoveredBadCores=covered,
                 multipleGapStageExamples=active_rows)
    audit.update(exactIntegerProvidedCoreCovers=exactcovers,
                 independentSmallerSupportFixedPointWitnesses=necessity,
                 nontrivialExactMinimumCovers=minimum_rows)

    ordinary = pass_checks = fullword = 0
    for n in range(1,9):
        words = [tuple(pratt_below(n)),(1,) if n>1 else ()]
        if n>2:
            words.append(tuple(rng.randrange(1,n) for _ in range(3))+(1,))
        certs = [(w,certify_schedule(n,w)) for w in words]
        for x in permutations(range(n)):
            for word,cert in certs:
                current = x
                for row in cert['rows']:
                    out,W,C,B = ordinary_word(current,(row['gap'],))
                    assert W <= row['move_upper'] and C <= row['comparison_upper'] and B == row['scans']
                    current = out; pass_checks += 1
                assert current == tuple(range(n)); ordinary += 1
        # Vacuous all-old retained class, no acquisition prefix, full INPUT.
        if n>1:
            result = construct_core_cover_suffix(tuple(range(n,2*n)),threshold=1,
                        max_chains=10,max_states=3000,max_work=10000000)
            assert result['word'] is not None
            legal = tuple(g for g in result['word'] if g < n)
            for x in permutations(range(n)):
                out = ordinary_word(x,legal)
                assert out[0] == tuple(range(n))
                assert sum(out[1:]) <= result['worst_total_per_size_upper']*n
                fullword += 1
    audit.update(exhaustiveOriginalInputWordCertificates=ordinary,
                 exhaustiveSameHistoryPassBounds=pass_checks,
                 exhaustiveVacuousEntryFullDescendingWords=fullword)

    retained_inputs = 0
    for gens,result in covercerts:
        for n in (5,6,7):
            for x in permutations(range(n)):
                if not all(x[i] < x[i+g] for g in gens for i in range(n-g)):
                    continue
                word = tuple(g for g in result['word'] if g<n)
                out = ordinary_word(x,word)
                assert out[0] == tuple(range(n))
                assert sum(out[1:]) <= result['worst_total_per_size_upper']*n
                retained_inputs += 1
    audit['exhaustiveRetainedCoreCoverInputs'] = retained_inputs

    baseline = 0
    for n in (2,3,4,7,16,31,64,129,1000,10000):
        w = tuple(pratt_below(n)); cert = certify_schedule(n,w,max_work=10000000)
        assert cert['status'] == 'PROVED_ALL_INPUT_TOTAL'
        assert all(row['green'] <= 1 for row in cert['rows'])
        assert cert['total_upper'] <= 3*n*len(w)
        baseline += 1
    audit['AllNPrattBaselineCalibrationSizes'] = baseline
    assert F(2047,2048)**2048 < F(1,2)
    assert CORE_THRESHOLD == 2*(1 << 50)*1024
    assert decreases > 0 and active_rows
    unknown = 0
    for result in (apery_history((6,7),max_modulus=2),apery_history((6,7),(3,),max_work=1),
                   construct_core_cover_suffix((6,7),max_states=1),
                   construct_core_cover_suffix((4,5),threshold=1,max_work=1),
                   construct_core_cover_suffix((4,5),threshold=1,max_passes=0),
                   certify_schedule(100,(1,),max_size=10),certify_schedule(10,(1,),max_work=1)):
        assert result['status'] == 'UNKNOWN'; unknown += 1
    full = [canonical_core(a) for a in data[(6,10,15)][0]['states']]
    for result in (exact_bad_core_cover(full,3,threshold=1,max_subsets=0),
                   exact_bad_core_cover(full,3,threshold=1,max_work=1)):
        assert result['status'] == 'UNKNOWN' and result['support'] is None and result['size'] is None
        unknown += 1
    graph = build_anchored_rank_transfer((5,7),(),max_states=3000,max_edge_work=10000000)
    full = [canonical_core(a) for a in graph['states']]
    un = exact_bad_core_cover(full,4,threshold=1)
    assert un['status'] == 'UNCOVERABLE_PROVIDED_BAD_CORES' and un['support'] is None
    audit['uncoverableSmallThresholdCalibrationCases'] = 1
    audit['actualUnknownBudgetBranches'] = unknown
    try:
        binary_slack((0,100),(0,3))
        raise AssertionError('invalid held state accepted')
    except ValueError:
        pass
    Path('scratch-root-apery-core-green-budget-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__ == '__main__':
    main()
