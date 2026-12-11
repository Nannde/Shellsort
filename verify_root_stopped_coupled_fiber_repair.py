"""Independent stopped actual-exchange repair / exact-kernel interval audit."""
from itertools import permutations
from pathlib import Path
from random import Random
import json
from scratch_root_stopped_coupled_fiber_repair import repair,payload_family
from scratch_root_retained_fiber_excess_transport import retained_fiber
from scratch_root_chain_fiber_grammar_envelope import canonical_lift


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


def excess(x,g):
    return sum(x[i]-x[j]-1 for i in range(len(x)) for j in range(i+g,len(x),g) if x[i]>x[j])


def independent_source_events(x,g):
    """Insertion by full conceptual swaps, independent from production repair."""
    a=list(x);events=[]
    for i in range(g,len(a)):
        j=i
        while j>=g and a[j-g]>a[j]:
            L=j-g;H=a[L];B=a[j]
            a[L],a[j]=a[j],a[L]
            events.append((L,j,H,B,tuple(a)))
            j-=g
    return events


def check(x,z,g,S,a,b,lam,counts,with_optimum=True):
    r=repair(x,z,g,S,a,b,lam)
    assert r['status']=='PROVED_STOPPED_REPAIR_UPPER'
    u,w,c,B=literal(x,g);D=d(u,z)
    X=tuple(x);Y=canonical_lift(x,z,g);events=independent_source_events(x,g)
    assert len(events)==w
    H=excess(X,g);R=w+B-c;E=rho=0
    assert H==r['initial_rank_excess'] and R==r['initial_nonroot_records']
    # Every earlier event must have a real old-order violation in reference;
    # no complete checkpoint is falsely assumed after a single conceptual swap.
    assert (not held(Y,S))==(r['selected_moves']>0)
    previous_bound=-1
    for k,(L,j,A,low,Xnew) in enumerate(events[:r['selected_moves']],1):
        assert not held(Y,S)
        y=list(Y);y[L],y[j]=y[j],y[L];Y=tuple(y)
        oldC=literal(X,g)[2];newC=literal(Xnew,g)[2]
        record_drop=newC-oldC+1
        assert record_drop==(L<g)
        E+=A-low-1;rho+=record_drop;X=Xnew
        xu,wx,cx,bx=literal(X,g);yz,wy,cy,by=literal(Y,g)
        assert xu==u and yz==z and wx==wy==w-k and cx==cy==c-k+rho
        assert d(X,Y)==D
        assert excess(X,g)==H-E
        assert literal(X,g)[1]+B-literal(X,g)[2]==R-rho
        bound=2*lam*E+(lam-a-b)*k+b*rho
        assert bound>=previous_bound;previous_bound=bound
        trace=r['trace'][k-1]
        assert trace['rank_excess']==A-low-1 and trace['root_reach']==bool(record_drop)
        counts['independentStoppedCheckpoints']+=1
    assert Y==r['reference'] and X==r['source_partial'] and held(Y,S)
    target,wy,cy,bb=literal(Y,g)
    assert target==z and wy==r['reference_moves'] and cy==r['reference_comparisons']
    candidate=a*wy+b*cy+lam*d(x,Y)
    baseline=a*w+b*c+lam*D
    assert candidate==r['candidate_value'] and baseline==r['baseline']
    selected=2*lam*E+(lam-a-b)*r['selected_moves']+b*rho
    assert 0<=candidate-baseline<=selected==r['selective_upper']
    coarse=2*lam*H+(lam-a-b)*w+b*R
    assert coarse==r['coarse_510_upper']
    assert coarse-selected==r['unused_stock_refund']>=0
    if with_optimum:
        exact=retained_fiber(x,z,g,S,a,b,lam)
        assert exact['status']=='EXACT_RETAINED_FIBER_OPTIMUM'
        assert baseline<=exact['value']<=candidate
        counts['exactKernelIntervals']+=1
        counts['nonoptimalFeasibleUppers']+=candidate>exact['value']
    counts['feasibleReferenceReplays']+=1
    counts['zeroMoveStops']+=r['selected_moves']==0
    counts['strictUnusedStockRefunds']+=r['unused_stock_refund']>0
    counts['nonzeroCanonicalConflicts']+=r['initial_violations']>0
    return r


def main():
    rng=Random(51120261016)
    count=dict(independentStoppedCheckpoints=0,exactKernelIntervals=0,
               nonoptimalFeasibleUppers=0,feasibleReferenceReplays=0,
               zeroMoveStops=0,strictUnusedStockRefunds=0,
               nonzeroCanonicalConflicts=0,actualPaidPrefixHistories=0,
               stoppedHistoryBounds=0,payloadFamilyCertificates=0,
               workLimitUnknowns=0,invalidTargetRejections=0)
    for n in range(2,8):
        P=tuple(permutations(range(n)))
        sets=[(),(1,),(2,),(n-1,),tuple(sorted({2,n-1})),tuple(sorted({3,n-2}))]
        sets=[tuple(s for s in S if 1<=s<n) for S in sets]
        for S in dict.fromkeys(sets):
            valid=[x for x in P if held(x,S)]
            sources=valid if n<=4 else rng.sample(valid,min(7,len(valid)))
            for g in range(1,n+2):
                targets=sorted({literal(x,g)[0] for x in valid})
                if n>=5:targets=rng.sample(targets,min(7,len(targets)))
                for x in sources:
                    for z in targets:
                        for a,b,lam in ((1,0,1),(0,1,1),(1,1,2),(2,3,7)):
                            check(x,z,g,S,a,b,lam,count)
    # Actual held sets arise in one complete source history; every target is
    # itself obtained from a literal old-prefix plus the current pass.
    for n in range(8,21):
        for _ in range(5):
            x=tuple(rng.sample(range(n),n));S=();Q=tuple(rng.randrange(1,n) for _ in range(5))+(1,)
            used=selected=coarse=0
            for g in Q:
                z=tuple(rng.sample(range(n),n))
                for s in S:z=literal(z,s)[0]
                z=literal(z,g)[0]
                r=check(x,z,g,S,1,0,1,count,with_optimum=n<=15)
                used+=r['candidate_correction'];selected+=r['selective_upper'];coarse+=r['coarse_510_upper']
                x=literal(x,g)[0];S=tuple(dict.fromkeys(S+(g,)))
                assert held(x,S)
            assert used<=selected<=coarse
            count['actualPaidPrefixHistories']+=1;count['stoppedHistoryBounds']+=1
    fixtures=[]
    for m in (1,2,4,8,16,32,64,128,256):
        x,z=payload_family(m)
        assert held(x,(3,)) and held(z,(2,3))
        for a,b,lam in ((1,0,1),(0,1,1),(1,1,2),(2,3,7)):
            # Large literal inversions are paid in the source pass; they are
            # never relabeled as cheap moves merely because repair stops early.
            r=repair(x,z,2,(3,),a,b,lam)
            assert r['initial_violations']==1
            assert r['selected_moves']==r['selected_rank_excess']==r['selected_record_drop']==1
            assert r['candidate_correction']==r['selective_upper']==3*lam-a
            assert literal(r['reference'],2)[0]==z and held(r['reference'],(3,))
            assert r['reference_moves']==literal(x,2)[1]-1
            if m<=32:
                exact=retained_fiber(x,z,2,(3,),a,b,lam)
                assert exact['correction']<=r['candidate_correction']
            if m>=8:
                assert m%8==0 and 64*(r['initial_rank_excess']-1)>=m**3
            count['payloadFamilyCertificates']+=1
        moves=repair(x,z,2,(3,))
        fixtures.append(dict(payloadRows=m,n=len(x),actualSourceMoves=literal(x,2)[1],
                             initialRankExcess=moves['initial_rank_excess'],
                             selectiveMoveCorrection=moves['selective_upper'],
                             coarseMoveCorrection=moves['coarse_510_upper'],
                             unusedExcessRefund=moves['unused_stock_refund']))
    # Stops after the first real reference repair, never reports a guessed
    # feasible optimum when the allowed insertion prefix is too short.
    found=False
    for _ in range(500):
        n=10;S=(3,);g=2
        x=literal(tuple(rng.sample(range(n),n)),3)[0]
        z=literal(literal(tuple(rng.sample(range(n),n)),3)[0],g)[0]
        full=repair(x,z,g,S)
        if full['comparisons_processed']>1:
            short=repair(x,z,g,S,work_limit=1)
            assert short['status']=='UNKNOWN' and short['candidate_value'] is None and short['reference'] is None
            found=True;break
    assert found;count['workLimitUnknowns']+=1
    rejected=False
    try:repair((0,3,2,1),(1,3,2,0),2,(3,))
    except ValueError:rejected=True
    assert rejected;count['invalidTargetRejections']+=1
    assert count['nonzeroCanonicalConflicts'] and count['strictUnusedStockRefunds']
    data=dict(status='passed',**count,irrelevantPayloadFamily=fixtures,
              scope='polynomial feasible stopped-repair upper with actual unused-stock refund; global budget open')
    Path('scratch-root-stopped-coupled-fiber-repair-audit.json').write_text(
        json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
    print(json.dumps(data,ensure_ascii=False))


if __name__=='__main__':main()
