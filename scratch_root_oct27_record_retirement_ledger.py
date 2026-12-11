"""Actual finite comparisons/records budget for cleanup relocation."""
import json
from random import Random
from scratch_root_oct27_gray_prefix_module import execute
from scratch_root_oct27_direct_join_condensation import records
from scratch_root_oct27_retirement_ledger import hole_thresholds
from scratch_root_oct27_sparse_conditioned_oracle import SparseOracle


def exceptional_edge(S,p,g,n):
    ev=[i for i in range(n) if i%2==0 and S>>i&1]
    od=[i for i in range(n) if i%2==1 and S>>i&1]
    def mask(count,parity,hole):
        positions=[2*i+parity for i in range(count)]
        if hole and count:positions[-1]+=2
        return positions
    return int((p==g and ev==mask(g,0,True) and od==mask((g-3)//2,1,False)) or
               (p==g+1 and ev==mask((g-1)//2,0,False) and od==mask(g,1,True)))


def actual_exception(x,g):
    S=0;answer=0
    for p in sorted(range(len(x)),key=x.__getitem__):
        answer+=exceptional_edge(S,p,g,len(x));S|=1<<p
    assert answer<=1
    return answer


def edges(n):
    o=SparseOracle(n);checks=0
    for g in range(3,n,2):
        chains,left,right=o.table(g)
        def im(S,h):return sum(p[(S&m).bit_count()] for m,p in o.table(h)[0])
        pi=[im(S,2) for S in o.states];death=[];phi=[]
        for S,B in zip(o.states,pi):
            X=im(S,g);death.append(int(S!=B and X==im(X,2)))
            phi.append(sum(int(bool(S&left[u+2]))-int(bool(B&left[u]))
                           for u in range(n-2) if not(S>>u&1) and(S>>(u+2)&1)))
        for i,j,p in o.edges:
            S=o.states[i];B=pi[i];q=(pi[j]^B).bit_length()-1
            delta=int(bool(S&left[p]))-int(bool(B&left[q]))
            E=exceptional_edge(S,p,g,n)
            assert delta<=death[i]+death[j]+phi[j]-phi[i]+E
            checks+=1
    return checks


def trajectory(source,P,R):
    x=source[:];execute(x,[4,6]);A=x[:];n=len(x)
    initial_records=records(A,2);H=hole_thresholds(A)
    retired=exceptions=0;seen=set();rows=[]
    for g in P:
        Z=A[:];execute(Z,[2]);before=records(A,2)
        E=actual_exception(A,g) if g%2 and 3<=g<n else 0
        if E:assert g not in seen and 2*g<n
        if 3<=g<n and g%2:
            record_difference=records(Z,g)-records(A,g)
        else:record_difference=0
        fee=execute(A,[g]);ref=execute(Z,[g]);after=records(A,2)
        Hnew=hole_thresholds(A);assert Hnew<=H;k=len(H-Hnew);H=Hnew
        assert record_difference<=2*k+E
        B=A[:];fee2after=execute(B,[2])
        # Before-repair fee is reconstructed from the previous actual state
        # by the identity, not inferred from a hypothetical matching output.
        rows.append(dict(gap=g,retired=k,exception=E,record_difference=record_difference,
                         record2_before=before,record2_after=after))
        retired+=k;exceptions+=E;seen.add(g)
    final_records=records(A,2)
    assert exceptions<=max(0,(n-3)//4)
    delayed=x[:];early=x[:]
    cd=execute(delayed,P+[2]+R);ce=execute(early,[2]+P+R)
    dw=cd['moves']-ce['moves'];dc=cd['comparisons']-ce['comparisons']
    assert cd['scans']==ce['scans']
    assert dw<=2*retired
    assert dc<=4*retired+exceptions+initial_records-final_records
    assert dw+dc<=6*retired+exceptions+initial_records-final_records
    return dict(n=n,prefix=P,suffix=R,retired=retired,exceptions=exceptions,
                record2_boundary=initial_records-final_records,delta_moves=dw,
                delta_comparisons=dc,delta_total=dw+dc,steps=rows)


if __name__=='__main__':
    checks=sum(edges(n) for n in list(range(3,25))+[32,48,64])
    rng=Random(271051);results=[]
    for n in (8,16,31,64,127):
        for trial in range(20):
            x=list(range(n));rng.shuffle(x)
            P=[rng.randrange(2,n) for _ in range(20)]
            R=rng.sample(range(2,n),min(5,n-2))+[1]
            results.append(trajectory(x,P,R))
    witnesses=[]
    for g in range(3,22,2):
        n=2*g+1;ev=[2*i for i in range(g)];ev[-1]+=2
        S=set(ev+[2*i+1 for i in range((g-3)//2)])
        order=sorted(S)+[g]+[p for p in range(n) if p not in S and p!=g]
        x=[0]*n
        for rank,p in enumerate(order):x[p]=rank
        r=trajectory(x,[g,g],[1]);assert r['steps'][0]['retired']==0
        assert r['steps'][0]['record_difference']==r['steps'][0]['exception']==1
        assert r['steps'][1]['exception']==0
        witnesses.append(dict(input=x,**r))
    with open('scratch-root-oct27-record-retirement-ledger-audit.json','w',encoding='utf-8') as f:
        json.dump(dict(rank_edge_checks=checks,results=results,exception_witnesses=witnesses,
                       scope='paid comparison/TOTAL relocation, not sharp DJ extension or new optimal order'),f,indent=2)
    print(json.dumps(dict(rank_edge_checks=checks,histories=len(results),
                         prefix_steps=sum(len(r['steps']) for r in results),
                         exceptions=sum(r['exceptions'] for r in results),exception_witnesses=len(witnesses))))
