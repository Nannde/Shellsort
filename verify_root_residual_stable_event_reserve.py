"""Independent actual-tail recompilation, reserve clocks and refund ledgers."""
from itertools import permutations,product
from pathlib import Path
from random import Random
import json
from scratch_root_multilevel_chain_fiber_repair import build
from scratch_root_stable_progress_event_cut import compile_stable,exact_stable,isolated_guard_family
from scratch_root_residual_stable_event_reserve import (
    levels_mask,future_cost,current_arrays,exact_residual,residual_cut,plan_certificate,event_history)


def literal(x,g):
    a=list(x);W=C=B=0
    for i in range(g,len(a)):
        v=a[i];j=i;B+=1
        while j>=g:
            C+=1
            if a[j-g]<v:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=v
    return tuple(a),W,C,B


def held(x,S):return all(x[i]<x[i+s] for s in S for i in range(len(x)-s))


def d(x,y):
    return sum((x[i]-x[j])*(y[i]-y[j])<0 for i in range(len(x)) for j in range(i+1,len(x)))


def source_events(x,g):
    a=list(x);events=[];q=min(g,len(x));levels=[0]*q
    for i in range(g,len(a)):
        j=i
        while j>=g and a[j-g]>a[j]:
            r=j%g;a[j-g],a[j]=a[j],a[j-g];j-=g;levels[r]+=1
            events.append((tuple(levels),tuple(a)))
    return events


def main():
    rng=Random(51520261016)
    count=dict(actualTailStateIdentities=0,remainingEventPriceIdentities=0,
               exactResidualFreshMinima=0,residualCutFreshMinima=0,
               exactReserveClockTransitions=0,halfCutClockTransitions=0,
               feasibleResidualReferenceReplays=0,prepaidActualHistories=0,
               independentHistoryLedgerSteps=0,positiveReoptimizationRefunds=0,
               strictFreshPurchaseOvercounts=0,unknownExactBoundaries=0,
               restartedComparisonBoundaryChecks=0)
    for n in range(2,9):
        P=tuple(permutations(range(n)))
        sets=[(),(2,),(n-1,),tuple(sorted({2,n-1})),tuple(sorted({3,n-2}))]
        sets=[tuple(s for s in S if 1<=s<n) for S in sets]
        for S in dict.fromkeys(sets):
            valid=[x for x in P if held(x,S)]
            for g in range(1,n+2):
                for _ in range(3):
                    x=rng.choice(valid);z=literal(rng.choice(valid),g)[0]
                    for a,b,lam in ((1,0,1),(0,1,1),(1,1,2)):
                        p=build(x,z,g,S,a,b,lam);s=compile_stable(p)
                        alllevels=tuple(product(*(range(w+1) for w in s['lengths'])))
                        checkpoints=alllevels if n<=5 else rng.sample(alllevels,min(5,len(alllevels)))
                        for k in checkpoints:
                            X,Y=current_arrays(s,k);fresh=build(X,z,g,S,a,b,lam)
                            assert fresh['canonical']==Y
                            for r,chain in enumerate(fresh['chains']):
                                assert len(chain)==len(p['chains'][r])-k[r]
                                for j,state in enumerate(chain):
                                    original=p['chains'][r][k[r]+j]
                                    assert state['source']==original['source'] and state['reference']==original['reference']
                                    assert state['cost']==original['cost']-p['chains'][r][k[r]]['cost']
                                    count['actualTailStateIdentities']+=1
                                for j in range(1,len(chain)):
                                    assert chain[j]['cost']-chain[j-1]['cost']==p['chains'][r][k[r]+j]['cost']-p['chains'][r][k[r]+j-1]['cost']
                                    count['remainingEventPriceIdentities']+=1
                            compiled=compile_stable(fresh)
                            exact=exact_residual(s,k);fresh_exact=exact_stable(compiled)
                            assert exact['value']==fresh_exact['value'];count['exactResidualFreshMinima']+=1
                            cut=residual_cut(s,k);fresh_cut=residual_cut(compiled,(0,)*len(k))
                            assert cut['cut_value']==fresh_cut['cut_value'];count['residualCutFreshMinima']+=1
                            M=exact['value'];D=cut['cut_value'];U=cut['remaining_full_stock']
                            assert D<=2*M and M<=cut['remaining_weight']<=D and 0<=M<=U
                            assert 0<=D<=2*U
                            out,w,c,B=literal(cut['reference'],g);u,wx,cx,_=literal(X,g)
                            assert out==z and held(cut['reference'],S)
                            assert cut['candidate_value']==a*w+b*c+lam*d(X,cut['reference'])
                            assert cut['baseline']==a*wx+b*cx+lam*d(u,z)
                            count['feasibleResidualReferenceReplays']+=1
                            for r in range(len(k)):
                                if k[r]==s['lengths'][r]:continue
                                nxt=list(k);nxt[r]+=1;nxt=tuple(nxt)
                                e=s['index'][r,nxt[r]];delta=s['weights'][e]
                                Mnext=exact_residual(s,nxt)['value'];Dnext=residual_cut(s,nxt)['cut_value']
                                assert 0<=M-Mnext<=delta
                                assert 0<=D-Dnext<=2*delta
                                # Exact and half-cut reservation each split the
                                # SAME actual unused stock into two clocks.
                                Unext=U-delta
                                assert 0<=Unext-Mnext<=U-M
                                assert 0<=2*Unext-Dnext<=2*U-D
                                count['exactReserveClockTransitions']+=1;count['halfCutClockTransitions']+=1
                        for reopt in (False,True):
                            h=event_history(s,reopt);events=source_events(x,g)
                            assert len(h['rows'])==len(events)+1
                            assert (h['actual_source_moves'],h['actual_source_comparisons'],h['actual_source_scans'])==literal(x,g)[1:]
                            plans=[h['initial_plan_mask']];reserve=h['initial_reserve'];charged=refunded=0
                            for row,(levels,X) in zip(h['rows'][1:],events):
                                assert row['levels']==levels and current_arrays(s,levels)[0]==X
                                past=levels_mask(s,levels);carried=min(future_cost(s,plan,past) for plan in plans)
                                physical=reserve-carried
                                assert physical==row['physical_depletion'] and 0<=physical<=row['event_weight']
                                if reopt:plans.append(row['new_plan_mask'])
                                now=min(future_cost(s,plan,past) for plan in plans)
                                assert carried-now==row['reoptimization_refund']
                                assert plan_certificate(s,levels,row['selected_plan_mask'])['remaining_weight']==now
                                charged+=physical;refunded+=carried-now;reserve=now
                                assert h['initial_reserve']==charged+refunded+reserve
                                count['independentHistoryLedgerSteps']+=1
                            assert reserve==0 and charged==h['physical_depletion'] and refunded==h['reoptimization_refunds']
                            count['positiveReoptimizationRefunds']+=refunded>0
                            count['prepaidActualHistories']+=1
    # A real nonzero release fixture: an improved feasible plan returns
    # previously reserved weight without an upward reprice.
    x=(2,1,0,6,3,4,5,7);z=(0,1,3,2,5,4,6,7);g=2;S=(5,)
    s=compile_stable(build(x,z,g,S));h=event_history(s,True)
    assert h['reoptimization_refunds']==2
    count['positiveReoptimizationRefunds']+=1
    # Prefix comparison counts cannot be substituted by a restarted pass.
    x=(3,2,1,0);g=1;events=source_events(x,g)
    restartedC=literal(events[0][1],g)[2];actualC=literal(x,g)[2]
    assert actualC==6 and restartedC==6 and actualC-1!=restartedC
    count['restartedComparisonBoundaryChecks']+=1
    fixtures=[]
    for q in (2,3,4,8,16,32,64,128):
        x,z=isolated_guard_family(q);s=compile_stable(build(x,z,2*q,(3*q,)))
        h=event_history(s,True)
        assert h['initial_reserve']==h['physical_depletion']==2
        assert h['reoptimization_refunds']==h['terminal_reserve']==0
        assert len(h['rows'])==2*q and h['actual_source_moves']==2*q-1
        assert all(row['reserve']==(2 if j<q else 0) for j,row in enumerate(h['rows']))
        assert all(row['cut_value']==(4 if j<q else 0) for j,row in enumerate(h['rows']))
        # Re-buying the unchanged reserve at each REAL success checkpoint
        # overcounts q-fold; no repeated inert checkpoints were inserted.
        naive=sum(row['reserve'] for row in h['rows'])
        assert naive==2*q
        fixtures.append(dict(n=4*q,q=q,actualSourceMoves=h['actual_source_moves'],
                             oneTimeReserve=2,chargedRepairWeight=2,
                             freshCheckpointPurchases=naive,physicalEventsBeforeRepair=q-1))
        count['strictFreshPurchaseOvercounts']+=1
    unknown=exact_residual(s,(0,)*len(s['lengths']),combination_limit=1)
    assert unknown['status']=='UNKNOWN' and unknown['value'] is None and unknown['reference'] is None
    count['unknownExactBoundaries']+=1
    data=dict(status='passed',**count,actualGuardReserveHistories=fixtures,
              strictRefundFixture=dict(n=8,held=[5],g=2,refund=2),
              scope='same-pass tail exactness, reserve clocks and one-time payment; cross-pass asymptotic budget open')
    Path('scratch-root-residual-stable-event-reserve-audit.json').write_text(
        json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(data,ensure_ascii=False))


if __name__=='__main__':main()
