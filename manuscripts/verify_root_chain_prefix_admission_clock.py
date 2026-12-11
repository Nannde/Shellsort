"""Independent actual chain-prefix record admissions and temporary visits.
No frozen verifier imports. Full-pass endpoint joint energy is compared,
not assumed to hold for individual physical cuts.
"""
from itertools import permutations
from pathlib import Path
import random
import json


def chain_pass(values):
    n=len(values);y=list(values)
    ranks={v:r for r,v in enumerate(sorted(values))}
    admitted=[[] for _ in range(n)]
    clocks=[[] for _ in range(n)]
    membership=[{a:[] for a in values} for _ in range(n)]
    for ell in range(1,n):
        for a in values:membership[ell][a].append(a in y[:ell])
    W=0
    for j in range(1,n):
        key=y[j];i=j
        while i and y[i-1]>key:
            A=y[i-1];B=key
            if i>=1:
                ell=i
                admitted[ell].append((j,ranks[B],ranks[A]))
            y[i]=A;i-=1;W+=1
        y[i]=key
        for ell in range(1,n):
            clocks[ell].append((j,key in y[:ell]))
            for a in values:membership[ell][a].append(a in y[:ell])
    assert y==sorted(values)
    total_temporary=total_final=0
    for ell in range(1,n):
        predicted=[]
        for j in range(ell,n):
            before=sorted(values[:j])
            if values[j]<before[ell-1]:
                predicted.append((j,ranks[values[j]],ranks[before[ell-1]]))
        assert admitted[ell]==predicted
        before_set=set(values[:ell]);after_set=set(y[:ell])
        persistent=len(after_set-before_set)
        temporary=0
        for a in values:
            seq=membership[ell][a]
            # A key's complete occupancy is one time interval; no reentry.
            changes=sum(seq[j]!=seq[j-1] for j in range(1,len(seq)))
            assert changes<=2
            if seq[0] and seq[-1]:assert changes==0
            if not seq[0] and not seq[-1] and any(seq):temporary+=1
        assert len(admitted[ell])==persistent+temporary
        assert len(admitted[ell])<=n-ell
        total_temporary+=temporary;total_final+=persistent
    local=[ranks[v] for v in values]
    inv=sum(local[i]>local[j] for i in range(n) for j in range(i+1,n))
    F=sum(abs(i-r) for i,r in enumerate(local))
    bends=0
    for i,r in enumerate(local):
        p=sum(local[j]<r for j in range(i))
        A=i-p;B=r-p
        assert A>=0 and B>=0
        bends+=min(A,B)
    assert W==inv==total_final+total_temporary
    assert 2*total_final==F
    assert total_temporary==bends and total_temporary<=total_final
    return W,F,total_temporary,admitted


def gapped(x,q):
    y=list(x);W=F=temporary=0
    for r in range(min(q,len(x))):
        slots=list(range(r,len(x),q))
        values=[x[i] for i in slots]
        w,f,t,_=chain_pass(values)
        W+=w;F+=f;temporary+=t
        for i,v in zip(slots,sorted(values)):y[i]=v
    assert W==F//2+temporary
    return y,W,F,temporary


def main():
    small=0
    for n in range(1,8):
        for x in permutations(range(n)):
            chain_pass(x);small+=1
        print(f'length={n}: all record-admission clocks and temporary-prefix visits passed',flush=True)
    rng=random.Random(326);whole=passes=0
    for _ in range(200):
        n=rng.randrange(8,45);x=rng.sample(range(n),n)
        word=tuple(rng.randrange(1,n+4) for _ in range(rng.randrange(1,10)))+(1,)
        for q in word:
            x,W,F,t=gapped(x,q)
            assert W<=F<=2*W
            passes+=1
        assert x==list(range(n));whole+=1
    rows=[]
    for ell in (1,2,4,8):
        for m in (2,3,8,32,64):
            n=ell+m
            slow=list(range(ell-1))+[n-1]+list(range(n-2,ell-2,-1))
            fast=list(range(ell-1))+[n-1]+list(range(ell-1,n-1))
            assert set(slow[:ell])==set(fast[:ell])
            Ws,Fs,Ts,cs=chain_pass(slow)
            Wf,Ff,Tf,cf=chain_pass(fast)
            assert cs[ell] and len(cs[ell])==m and len(cf[ell])==1
            assert Ws==m*(m+1)//2 and Wf==m
            assert Ts==m*(m+1)//2-((m+1)*(m+1))//4 and Tf==0
            # Same retained larger-gap prefix, same selected-cut endpoints.
            for q in range(m+1,n+3):
                for x in (slow,fast):
                    y,W,_,_=gapped(x,q)
                    assert y==x and W==0
            slowout=sorted(slow);fastout=sorted(fast)
            ds=[int(t in slowout[:ell])-int(t in slow[:ell]) for t in range(n)]
            df=[int(t in fastout[:ell])-int(t in fast[:ell]) for t in range(n)]
            assert ds==df and sum(abs(d) for d in ds)==2
            rows.append(dict(N=n,cut=ell,selected_cut_net_derivative_TV=2,
                             slow_cut_admissions=m,fast_cut_admissions=1,
                             slow_actual_moves=Ws,fast_actual_moves=Wf))
    result=dict(exhaustive_chain_permutations=small,
                same_input_arbitrary_word_histories=whole,
                actual_gapped_pass_admission_ledgers=passes,
                selected_cut_equal_endpoint_families=rows,passed=True,
                scope='Every complete chain-prefix occupancy has one interval per rank: crossing count =persistent entrants+temporary visitors, exactly record admissions of the smallest-prefix order statistic. Aggregate all-chain-cut turnover equals Inv-Footrule/2; single-cut endpoint data can lose a chain-length factor despite retained larger gaps. No global cross-pass bound.')
    Path('scratch-root-chain-prefix-admission-clock-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='selected_cut_equal_endpoint_families'},ensure_ascii=False))


if __name__=='__main__':main()
