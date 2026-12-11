"""New523: independent adjacent-rank, ALL-input energy and whole-word checks.

Writes ONLY the new audit. Cycle certificates are cached per graph.
Literal cuts select by key value and assign residues by physical POSITION.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from random import Random
import json
from scratch_root_energy_cycle_green import (
    energy_graph,energy_cycle_certificate,finite_energy_maximum,dual_energy_bound,
    compatible_energy_ceiling,legal_rank_edge_slack,actual_rank_energy_ledger,
    actual_word_abel_ledger,
)
from scratch_root_apery_core_green_budget import apery_history
from scratch_root_deterministic_rank_state_cooling import moment
from scratch_root_uniform_annealed_word_constructor import ordinary_word


def direct_energy(x,q):
    total=0
    for tau in range(1,len(x)):
        a=tuple(sum(value<tau for value in x[r::q]) for r in range(q))
        total+=moment(a)
    assert 2*total==sum((i-v)**2 for i,v in enumerate(x))
    return total


def independent_genus(gens,w):
    limit=max(w);flags=[True]+[False]*limit
    for i in range(1,limit+1):flags[i]=any(g<=i and flags[i-g] for g in gens)
    return sum(not yes for yes in flags)


def main():
    rng=Random(523);audit=dict(status='passed',scope='finite checks; all-size theorem is note523')
    graphs=[];rows=[];edgechecks=phasechecks=0;cycles=dpchecks=0
    genslist=((2,3),(3,4),(3,5),(4,5),(5,6),(6,7),(3,7),(4,6,9),(6,10,15),(4,7))
    for gens in genslist:
        graph=energy_graph(gens,max_states=2200,max_edge_work=20000000)
        assert graph['status']=='exact'
        q=graph['q'];w=tuple(graph['apery']);info=compatible_energy_ceiling(w)
        assert info['genus']==independent_genus(gens,w)
        for u,v,r,_ in graph['edges']:
            a=tuple(graph['states'][u]);result=legal_rank_edge_slack(a,r,w)
            assert result['after_moment']==moment(graph['states'][v])
            assert result['slack']==info['ceiling']-moment(a)-moment(graph['states'][v])>=0
            edgechecks+=1
            if edgechecks%11==0:
                big=legal_rank_edge_slack(tuple(c+(1<<100) for c in a),r,w)
                assert big==result;phasechecks+=1
        cert=energy_cycle_certificate(graph,max_cycle_work=30000000,max_cells=5000000)
        assert cert['status']=='exact';cycles+=1
        H=cert['potentialScaled'];den=cert['denominator'];num=cert['numerator']
        assert all(den*cost<=num+H[v]-H[u] for u,v,r,cost in graph['edges'])
        assert sum(graph['edges'][j][3] for j in cert['cycleEdges'])*den==num*cert['cycleLength']
        for n in (1,2,3,4,5,7,8,11,16,23,32,47):
            exact=finite_energy_maximum(graph,n,max_operations=10000000)
            assert exact['status']=='exact'
            assert exact['value']<=dual_energy_bound(graph,n,cert)['bound']
            assert 2*exact['value']<=n*info['ceiling'];dpchecks+=1
        rows.append(dict(generators=gens,states=len(graph['states']),green=str(info['green']),
                         compatibleCeiling=str(info['ceiling']),energyDensity=cert['mean'],
                         cycleSlack=cert['cycle_slack'],cycleLength=cert['cycleLength']))
        graphs.append((gens,graph,cert))
    audit.update(nonnegativeAdjacentRankEdgeProducts=edgechecks,
                 hugeCommonPrefixTranslationChecks=phasechecks,exactEnergyGraphs=len(graphs),
                 exactEnergyCycleDuals=cycles,exactFiniteEnergyDPs=dpchecks,cycleRows=rows)

    ordinary=finite=ledgerchecks=0
    for gens,graph,cert in graphs[:7]:
        q=graph['q'];w=tuple(graph['apery']);E=compatible_energy_ceiling(w)['ceiling']
        for n in range(1,9):
            best=-1;bound=dual_energy_bound(graph,n,cert)['bound']
            for x in permutations(range(n)):
                if not all(x[i]<x[i+g] for g in gens for i in range(n-g)):continue
                value=direct_energy(x,q);Q=2*value
                assert value<=bound and Q<=n*E
                best=max(best,value);ordinary+=1
                if ordinary%29==0:
                    ledger=actual_rank_energy_ledger(x,w)
                    assert ledger['Q']==Q and ledger['Q']+ledger['total_slack']==n*E
                    ledgerchecks+=1
            assert best==finite_energy_maximum(graph,n)['value'];finite+=1
    audit.update(exhaustiveLiteralRetainedEnergyInputs=ordinary,
                 independentFullFiniteMaximumChecks=finite,literalActualRankSlackLedgers=ledgerchecks)

    histories=transports=decreasing=0;rankref=priceref=reorderref=0;sample=None
    for gens,graph,cert in graphs:
        for n in (5,8,13,21,32):
            raw=tuple(rng.sample(range(n),n));prefix=tuple(g for g in sorted(gens,reverse=True) if g<n)
            x=ordinary_word(raw,prefix)[0]
            for _ in range(4):
                chosen=tuple(rng.randrange(1,n) for _ in range(5))
                if histories%2:
                    chosen=tuple(sorted(set(chosen),reverse=True));decreasing+=1
                word=chosen+(1,);ledger=actual_word_abel_ledger(x,gens,word)
                actual=ordinary_word(x,word)
                assert actual==(ledger['output'],ledger['moves'],ledger['comparisons'],ledger['scans'])
                assert ledger['reconstructed_moves']==actual[1] and ledger['terminal_slack']==0
                if ledger['initial_slack_refund']>0:rankref+=1
                if ledger['price_release_refund']>0:priceref+=1
                if ledger['reordering_refund']>0:reorderref+=1
                H=apery_history(gens,word)['history'];cur=x
                for j,g in enumerate(word):
                    before=actual_rank_energy_ledger(cur,H[j]['apery'])
                    out=ordinary_word(cur,(g,))[0]
                    after=actual_rank_energy_ledger(out,H[j+1]['apery'])
                    assert before['Q']-after['Q']==n*(before['ceiling']-after['ceiling'])+after['total_slack']-before['total_slack']
                    cur=out;transports+=1
                if sample is None and ledger['initial_slack_refund']>0 and ledger['price_release_refund']>0:
                    sample=dict(generators=gens,input=x,word=word,moves=ledger['moves'],
                                structural=str(ledger['structural_purchase']),initialRefund=str(ledger['initial_slack_refund']),
                                releaseRefund=str(ledger['price_release_refund']),reorderRefund=str(ledger['reordering_refund']),
                                excessRefund=str(ledger['rank_excess_refund']))
                histories+=1
    audit.update(actualPaidPrefixWholeWordLedgers=histories,sameInputAllRankTransportIdentities=transports,
                 decreasingSuffixHistories=decreasing,positiveInitialRankCompatibilityRefunds=rankref,
                 positivePriceReleaseRefunds=priceref,positiveReorderingRefunds=reorderref,
                 actualWholeWordRefundExample=sample)

    incomplete=nonzero=0
    for gens,graph,cert in graphs:
        for n in (9,16,25):
            raw=tuple(rng.sample(range(n),n));P=tuple(g for g in sorted(gens,reverse=True) if g<n)
            x=ordinary_word(raw,P)[0]
            word=(n-1,n-2,2)
            ledger=actual_word_abel_ledger(x,gens,word)
            actual=ordinary_word(x,word)
            assert actual[1]==ledger['reconstructed_moves']
            assert ledger['structural_purchase']+ledger['terminal_slack']-ledger['initial_slack_refund']-ledger['price_release_refund']-ledger['reordering_refund']-ledger['rank_excess_refund']==ledger['moves']
            incomplete+=1
            if ledger['terminal_slack']>0:nonzero+=1
    assert nonzero
    audit.update(incompleteActualWordBoundaryChecks=incomplete,
                 positiveTerminalSlackBoundaries=nonzero)

    vacuous=excesspositive=0
    for n in range(2,26):
        gens=tuple(range(n,2*n))
        for _ in range(4):
            x=tuple(rng.sample(range(n),n))
            word=tuple(rng.randrange(1,n) for _ in range(5))+(1,)
            ledger=actual_word_abel_ledger(x,gens,word)
            actual=ordinary_word(x,word)
            assert actual[1]==ledger['reconstructed_moves']
            assert actual[0]==tuple(range(n))
            if ledger['rank_excess_refund']>0:excesspositive+=1
            vacuous+=1
    assert excesspositive
    audit.update(vacuousEntryAllOriginalInputWordLedgers=vacuous,
                 positiveActualRankExcessRefunds=excesspositive)

    monotone=huge=0
    for _ in range(1000):
        q=rng.randrange(2,25);gens=(q,q*rng.randrange(1,8)+1)
        gaps=tuple(rng.randrange(1,100) for _ in range(7));hist=apery_history(gens,gaps)['history']
        es=[compatible_energy_ceiling(row['apery'])['ceiling'] for row in hist]
        assert all(a>=b for a,b in zip(es,es[1:]));monotone+=len(gaps)
    for q in range(2,15):
        r=q*(1<<100)+1;hist=apery_history((q,r),(r+q+1,3,1))['history']
        es=[compatible_energy_ceiling(row['apery'])['ceiling'] for row in hist]
        assert all(a>=b for a,b in zip(es,es[1:])) and es[-1]==0;huge+=1
    audit.update(exactCompatibleCeilingMonotonicityUpdates=monotone,
                 hugeHeightCompatibleCeilingHistories=huge)
    sharp=0
    for k in range(1,31):
        assert compatible_energy_ceiling((0,2*k+1))['ceiling']==k*k
        for n in (4*k,6*k+1,10*k+6):
            raw=tuple(i+(k if i%2==0 else -k) for i in range(n))
            rank={v:r for r,v in enumerate(sorted(raw))};x=tuple(rank[v] for v in raw)
            assert all(x[i]<x[i+2] for i in range(n-2))
            assert all(x[i]<x[i+2*k+1] for i in range(n-2*k-1))
            Q=sum((i-v)**2 for i,v in enumerate(x))
            assert (n-4*k)*k*k<=Q<=n*k*k
            assert all(abs(i-x[i])==k for i in range(2*k,n-2*k));sharp+=1
    audit['AllParameterOddPairSharpLeadingFamilyChecks']=sharp
    assert sample and rankref and priceref and reorderref
    unknown=0
    for result in (energy_graph((4,5),max_states=1),
                   finite_energy_maximum(graphs[0][1],10000,max_operations=1),
                   energy_cycle_certificate(energy_graph((4,5),max_states=1)),
                   actual_word_abel_ledger((2,0,3,1),(4,5),(2,1),max_modulus=1)):
        assert result['status']=='UNKNOWN';unknown+=1
    audit['actualUnknownBudgetBranches']=unknown
    Path('scratch-root-energy-cycle-green-audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
