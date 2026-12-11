"""Exact pool ledger, far-comb mean, and constructive tagged-reuse prefix audit."""
import json,random
from pathlib import Path
from verify_agent_fixed_lag_weighted_contraction_61 import sort_gap

def n_power_four(q):
    n=16
    while n<q*q:n*=4
    return n

def prefix_reuse(q,full=False):
    d=8;p,h=q+24,q+18;n=n_power_four(q);c=n-24;T=q//24
    assert q%24==9 and q>=33 and p%3==h%3==0
    assert p%d==q%d==1 and h%d==3 and 3*q-h>=2*(p-q)
    assert n%3==1 and c%d==0 and c%3==1 and T*q<c-q
    for t in range(1,T+1):
        assert t<q/12+2
        # Exact bounded generator enumeration for the prefix positions.
        assert not any(t*q-a*p>=0 and (t*q-a*p)%h==0 for a in range(t+1))
    A=(3,0);chain=[A]+[(2,j*q) for j in range(1,T+1)];events=[];poolslots=set();shifts=0
    for j in range(1,len(chain)):
        key=chain[j];i=j;before_A=j-1
        while i and chain[i-1]>key:
            assert chain[i-1]==A
            chain[i]=chain[i-1];i-=1;shifts+=1
        chain[i]=key
        assert i==j-1 and chain[j]==A
        before_pos,after_pos=before_A*q,j*q
        assert before_pos<c and after_pos<c
        if before_pos%d==0:
            assert j%8==1 and after_pos%d!=0
            initial_slot=(j-1)*q;assert initial_slot not in poolslots;poolslots.add(initial_slot)
            events.append(dict(step=j,tagged_loss=True,initial_pool_slot=initial_slot,
                transfer='A to newly inserted raw2 token',initial_witness_exists=True))
        if after_pos%d==0:
            assert j%8==0 and before_pos%d!=0
    losses=(T-1)//8+1;births=T//8
    assert len(events)==losses and shifts==T
    assert 2*(n-1)//3>=n//2 and (n-25)//3<n//2
    assert (n+23)//3>(n-1)//3
    result=dict(q=q,p=p,h=h,d=d,N=n,T=T,tagged_losses=losses,tagged_births=births,
        distinct_initial_pool_slots=len(poolslots),prefix_actual_shifts=shifts,
        fixed_exterior_position=c,exterior_rank=(n-25)//3,
        all_swaps_in_root_right=True,initial_span_lower_bound=(n+23)//3,
        replacement_credit_upper_bound=(n-1)//3,
        full_array_materialized=full,loss_events=events)
    if full:
        semigroup=[False]*n;semigroup[0]=True
        for i in range(1,n):semigroup[i]=(i>=p and semigroup[i-p]) or (i>=h and semigroup[i-h])
        raw=[0 if i%3==1 else 1 if i%3==2 else 2+int(semigroup[i]) for i in range(n)]
        x=[0]*n;rank=0
        for color in range(4):
            for i,value in enumerate(raw):
                if value==color:x[i]=rank;rank+=1
        assert all(x[i]<x[i+g] for g in (p,h) for i in range(n-g))
        y=sort_gap(x,q)
        assert [v>=n//2 for v in x]==[v>=n//2 for v in y]
        assert y[c]==x[c]==(n-25)//3
        assert all(x[j*q]>=2*(n-1)//3 for j in range(T+1))
        numeric_prefix=[x[j*q] for j in range(T+1)];A_rank=x[0]
        for j in range(1,T+1):
            key=numeric_prefix[j];i=j;local_shifts=0
            while i and numeric_prefix[i-1]>key:
                assert numeric_prefix[i-1]==A_rank
                numeric_prefix[i]=numeric_prefix[i-1];i-=1;local_shifts+=1
            numeric_prefix[i]=key
            assert local_shifts==1 and numeric_prefix[j]==A_rank
        for event in events:
            j=event['step'];slot=event['initial_pool_slot']
            assert x[slot]>x[c] and slot<c and (slot-c)%d==0
            assert x[slot]-x[c]>=A_rank-x[j*q]>0
        result['full_array_retained_and_root_mask_checked']=True
    return result

def pool_ledger(rng,n,q,d):
    x=list(range(1,n));rng.shuffle(x);x.append(0);cpos=n-1
    eligible=lambda i:i<cpos and (i-cpos)%d==0
    labels={i:i for i in range(cpos) if eligible(i)}
    initial={label:x[i] for i,label in labels.items()};down={i:0 for i in initial};up={i:0 for i in initial}
    H=lambda:sum(x[i] for i in range(cpos) if eligible(i))
    oldH=H();swaps=0
    # Actual insertion-prefix window; exterior rank0 at cpos is not processed.
    for j in range(q,cpos):
        i=j
        while i>=q and x[i-q]>x[i]:
            u,v=i-q,i;a,b=x[u],x[v];eu,ev=eligible(u),eligible(v)
            if eu and ev:labels[u],labels[v]=labels[v],labels[u]
            elif eu or ev:
                active=u if eu else v;label=labels[active]
                oldrank,newrank=(a,b) if eu else (b,a)
                if oldrank>newrank:down[label]+=oldrank-newrank
                else:up[label]+=newrank-oldrank
            before=H();x[u],x[v]=x[v],x[u]
            assert before-H()==(a-b)*(int(eu)-int(ev))
            swaps+=1;i-=q
    final={label:x[i] for i,label in labels.items()}
    assert set(initial)==set(final) and sum(down.values())-sum(up.values())==oldH-H()
    for label in initial:assert down[label]-up[label]==initial[label]-final[label]
    assert sum(down.values())<=oldH+sum(up.values())
    return swaps

def main():
    rng=random.Random(61009);pool_checks=pool_swaps=0
    for n in (16,32,64):
        for _ in range(100):
            q=rng.randrange(1,n//2);d=rng.randrange(2,9)
            pool_swaps+=pool_ledger(rng,n,q,d);pool_checks+=1
    comb_checks=0
    for d in (2,4,8,16):
        for q in (1,5,25,33,777,d,2*d):
            F=lambda z:int(z>0 and z%d==0)
            base=((q//d)+3)*d
            values=[2*F(base+r)-F(base+r-q)-F(base+r+q) for r in range(d)]
            assert sum(values)==0
            if q%d==0:assert values==[0]*d
            comb_checks+=1
    rows=[prefix_reuse(249,full=True),prefix_reuse(777),prefix_reuse(32721)]
    M,r=32768,128;fit=rows[-1]
    assert M-fit['q']==47 and M<=8*r*47<=3*M and M>=16*r*8
    assert (fit['p']-fit['q'])*r<=2*M
    fit['central_high_fit']=dict(M=M,r=r,loss=47)
    audit=dict(all_checks_passed=True,pool_windows=pool_checks,actual_pool_swaps=pool_swaps,
        far_comb_zero_mean_checks=comb_checks,rows=rows,
        scope='Exact fixed-pool ledger and tagged-reuse example; the example admits multiplicity-one initial-pool allocation. No general injection, temporal packing, or full-prefix claim.')
    Path('scratch-agent-mixed-channel-witness-transport-and-reuse-audit-61.json').write_text(json.dumps(audit,indent=2))
    print(dict(all_checks_passed=True,pool_windows=pool_checks,actual_pool_swaps=pool_swaps,
        far_comb_checks=comb_checks,rows=[{k:v for k,v in row.items() if k!='loss_events'} for row in rows]))

if __name__=='__main__':main()
