"""New524: literal block orbits, closed replicas and intrinsic cycle prices.

Only this NEW audit is written. Registered drivers are never run.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import permutations
from random import Random
import json
from scratch_root_rank_block_cycle_envelope import (
    graph_at_modulus,intrinsic_cycle_certificate,check_homogeneous_dual,
    rank_separated_sum,closed_replica_walk,intrinsic_energy_history,actual_intrinsic_abel,
)
from scratch_root_uniform_annealed_word_constructor import ordinary_word
from scratch_root_energy_cycle_green import finite_energy_maximum


def Q(x):return sum((i-v)**2 for i,v in enumerate(x))


def insert_events(x,g,block_ends):
    a=list(x);W=C=0;crossmoves=0;crossfail=0
    labels=[];left=0
    for block,end in enumerate(block_ends):labels.extend([block]*(end-left));left=end
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<=key:
                if labels[j-g]!=labels[j]:crossfail+=1
                break
            if labels[j-g]!=labels[j]:crossmoves+=1
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    return tuple(a),W,C,crossmoves,crossfail


def cycle_input(graph,cert,repeats):
    q=graph['q'];cyc=[graph['edges'][j] for j in cert['cycleEdges']]
    a=graph['states'][cyc[0][0]];height=max(a)
    prefix=sorted(r+q*k for r in range(q) for k in range(a[r]))
    colors=[i%q for i in prefix]+[r for _ in range(repeats) for u,v,r,w in cyc]
    n=q*(height+repeats*len(cyc)//q);x=[None]*n;used=[0]*q
    for key,r in enumerate(colors):x[r+q*used[r]]=key;used[r]+=1
    key=len(colors)
    for i in range(n):
        if x[i] is None:x[i]=key;key+=1
    assert all(x[i]<x[i+g] for g in graph['generators'] for i in range(n-g))
    return tuple(x)


def main():
    rng=Random(524);audit=dict(status='passed',scope='finite checks; all-size proof is note524')
    literalpasses=histories=crossfails=0
    for _ in range(500):
        blocks=[tuple(rng.sample(range(n),n)) for n in [rng.randrange(1,12) for _ in range(rng.randrange(2,6))]]
        big=rank_separated_sum(blocks);n=len(big);ends=[];running=0
        for block in blocks:running+=len(block);ends.append(running)
        word=tuple(rng.randrange(1,n+8) for _ in range(rng.randrange(1,8)))
        expected=list(blocks);cur=big
        for g in word:
            got=insert_events(cur,g,ends);local=[ordinary_word(block,(g,)) for block in expected]
            assert got[0]==rank_separated_sum([row[0] for row in local])
            assert got[1]==sum(row[1] for row in local) and got[3]==0
            assert got[2]>=sum(row[2] for row in local)
            assert got[2]-sum(row[2] for row in local)==got[4]
            assert Q(cur)==sum(Q(block) for block in expected)
            cur=got[0];expected=[row[0] for row in local]
            literalpasses+=1;crossfails+=got[4]
        histories+=1
    audit.update(actualHeterogeneousBlockHistories=histories,literalCompleteBlockPasses=literalpasses,
                 actualCrossBlockSuccessfulMoves=0,actualExtraCrossBlockFailedComparisons=crossfails)

    cases=[((2,3),(4,1,2,1,9)),((3,4),(2,1)),((3,5),(4,2,1)),
           ((4,5),(3,2,1)),((4,5),(2,3,1)),((4,6,9),(3,1,2,1)),
           ((5,7,18),(4,3,2,1)),((4,7,13,15),(3,2,1))]
    graphs=[];rows=[];duals=replicas=ordinary=literalmax=lowerinputs=0
    for gens,word in cases:
        for objective in ('moves','energy'):
            graph=graph_at_modulus(gens,word,objective=objective,max_work=20000000)
            assert graph['status']=='exact'
            cert=intrinsic_cycle_certificate(graph,max_cycle_work=15000000,max_cells=2000000)
            assert cert['status']=='exact';rho=F(cert['mean']);duals+=1
            for n in range(1,8):
                observed=-1
                for x in permutations(range(n)):
                    if not all(x[i]<x[i+g] for g in gens for i in range(n-g)):continue
                    exact=ordinary_word(x,word)
                    fee=exact[1] if objective=='moves' else F(Q(x),2)
                    upper=check_homogeneous_dual(graph,cert,n)
                    assert (fee if objective=='moves' else 2*fee)<=upper['bound']
                    if objective=='moves':
                        assert exact[2]<=upper['comparison_upper']
                        assert sum(exact[1:])<=upper['total_upper']
                    observed=max(observed,fee);ordinary+=1
                    if ordinary%31==0:
                        walk=closed_replica_walk(graph,x)
                        assert walk['fee']==graph['q']*fee
                        assert walk['fee']<=rho*walk['length'];replicas+=1
                if objective=='energy':
                    assert observed==finite_energy_maximum(graph,n)['value'];literalmax+=1
            for repeats in (1,3,8):
                x=cycle_input(graph,cert,repeats)
                fee=ordinary_word(x,word)[1] if objective=='moves' else F(Q(x),2)
                assert repeats*cert['cycleFee']<=fee<=rho*len(x)
                lowerinputs+=1
            rows.append(dict(generators=gens,word=word,objective=objective,states=len(graph['states']),
                             rho=cert['mean'],cycleLength=cert['cycleLength']))
            graphs.append((graph,cert))
    audit.update(exactIntrinsicCycleDuals=duals,actualClosedReplicaRankWalks=replicas,
                 exhaustiveFiniteRetainedInputBounds=ordinary,independentFiniteEnergyMaxima=literalmax,
                 literalRepeatedTightCycleSources=lowerinputs,cycleRows=rows)

    invariance=0;modulus_rows=[]
    for gens,word,moduli in [((3,4),(2,1),(3,4,6,7)),((4,5),(3,2,1),(4,5,8,9)),
                             ((3,5),(4,2,1),(3,5,6,8)),((4,6,9),(3,1,2,1),(4,6,8,9))]:
        for objective in ('moves','energy'):
            price=None;counts=[]
            for q in moduli:
                graph=graph_at_modulus(gens,word,modulus=q,objective=objective,max_work=20000000)
                assert graph['status']=='exact'
                cert=intrinsic_cycle_certificate(graph,max_cycle_work=15000000,max_cells=2000000)
                assert cert['status']=='exact'
                if price is None:price=F(cert['mean'])
                assert price==F(cert['mean'])
                counts.append((q,len(graph['states']),cert['cycleLength']))
                invariance+=1
            modulus_rows.append(dict(generators=gens,word=word,objective=objective,
                                     intrinsicPrice=str(price),modulusStateCycleRows=counts))
    audit.update(exactRetainedModulusInvarianceCertificates=invariance,modulusRows=modulus_rows)

    # Inhomogeneous q-dependent endpoint terms cannot be hidden in the result:
    # all returned finite bounds are checked to be exactly price*n.
    sizechecks=0
    for graph,cert in graphs:
        for n in (1,2,3,7,11,1000,10**100):
            bound=check_homogeneous_dual(graph,cert,n)
            mult=2 if graph['objective']=='energy' else 1
            assert bound['bound']==mult*F(cert['mean'])*n
            sizechecks+=1
    audit['exactAllLengthHomogeneousPriceChecks']=sizechecks
    intrinsic_ledgers=history_stages=0;dynamic_example=None
    for gens,word,moduli in [((4,5),(3,2,1),(8,5,3,2)),
                             ((3,5),(4,2,1),(6,5,4,3)),
                             ((3,4),(2,3,1),(7,4,3,2))]:
        changing=intrinsic_energy_history(gens,word,moduli=moduli,
            max_cycle_work=15000000,max_cells=2000000)
        fixed=intrinsic_energy_history(gens,word,moduli=(min(gens),)*(len(word)+1),
            max_cycle_work=15000000,max_cells=2000000)
        assert changing['status']==fixed['status']=='EXACT_INTRINSIC_ENERGY_HISTORY'
        assert changing['prices']==fixed['prices']
        assert all(a>=b for a,b in zip(changing['prices'],changing['prices'][1:]))
        history_stages+=len(changing['prices'])
        for n in (5,8,13,21):
            raw=tuple(rng.sample(range(n),n));P=tuple(g for g in sorted(gens,reverse=True) if g<n)
            x=ordinary_word(raw,P)[0]
            result=actual_intrinsic_abel(x,gens,word,moduli=moduli,
                max_cycle_work=15000000,max_cells=2000000)
            out=ordinary_word(x,word)
            assert (result['output'],result['moves'],result['comparisons'],result['scans'])==out
            assert result['terminal_slack']==0 and result['prices']==changing['prices']
            if dynamic_example is None:
                dynamic_example=dict(generators=gens,word=word,moduli=moduli,
                    prices=list(map(str,result['prices'])),input=x,moves=result['moves'],
                    structural=str(result['structural_purchase']),initialRefund=str(result['initial_refund']),
                    releaseRefund=str(result['release_refund']),reorderRefund=str(result['reorder_refund']),
                    excessRefund=str(result['excess_refund']))
            intrinsic_ledgers+=1
    audit.update(exactChangingModulusHistoryStages=history_stages,
                 actualChangingModulusWholeWordLedgers=intrinsic_ledgers,
                 actualChangingModulusExample=dynamic_example)
    unknown=0
    for result in (graph_at_modulus((4,5),max_states=1),graph_at_modulus((4,5),modulus=100,max_modulus=5),
                   graph_at_modulus((4,5),max_work=1),
                   intrinsic_cycle_certificate(graph_at_modulus((4,5)),max_cycle_work=1),
                   intrinsic_energy_history((4,5),(3,2,1),max_states=1)):
        assert result['status']=='UNKNOWN';unknown+=1
    graph,cert=graphs[0];bad=dict(cert);bad['mean']='0';bad['potentialScaled']=[0]*len(graph['states'])
    assert check_homogeneous_dual(graph,bad,10)['status']=='REJECTED'
    rejected=1
    try:graph_at_modulus((4,5),modulus=6)
    except ValueError:rejected+=1
    else:raise AssertionError('nonheld modulus accepted')
    audit.update(actualUnknownBudgetBranches=unknown,actualInvalidCertificateOrModulusRejections=rejected)
    assert crossfails>0
    Path('scratch-root-rank-block-cycle-envelope-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
