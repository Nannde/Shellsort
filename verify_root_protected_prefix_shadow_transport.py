"""Independent full-history prefix-forcing shadow births and numerical flux.

Finite set sorting, separately bit insertion, labelled shadow transport and
ordinary distinct-key insertion are independent. No frozen imports.
"""
from itertools import permutations,product
from pathlib import Path
import json
import random


def sortset(B,q,n):
    counts={}
    for p in B:counts[p%q]=counts.get(p%q,0)+1
    return {r+q*j for r,c in counts.items() for j in range(c)}


def bitpass(B,q,n):
    y=[0 if i in B else 1 for i in range(n)]
    W=0
    for i in range(q,n):
        key=y[i];j=i
        while j>=q and y[j-q]>key:
            y[j]=y[j-q];j-=q;W+=1
        y[j]=key
    return {i for i,v in enumerate(y) if v==0},W


def ordinary(x,q):
    y=list(x);swaps=[];W=C=0
    for i in range(q,len(y)):
        key=y[i];j=i
        while j>=q:
            C+=1
            if y[j-q]<key:break
            upper=y[j-q]
            y[j]=upper;j-=q;W+=1
            swaps.append((j,j+q,key,upper))
        y[j]=key
    return y,W,C,swaps


def history(B,word,n,h):
    P=set(range(h));H=B|P;initial=len(B&P)
    labels={};next_label=0
    total_births=total_crossings=0
    for q in word:
        D=B|P
        E=H-D
        assert set(labels)==E
        l={r:len(P&set(range(r,n,q))) for r in range(min(q,n))}
        c={r:len(B&set(range(r,n,q))) for r in range(min(q,n))}
        bp={r:len(B&P&set(range(r,n,q))) for r in range(min(q,n))}
        expected={r+q*j for r in range(min(q,n))
                  for j in range(max(c[r],l[r]),c[r]+l[r]-bp[r])}
        Bnew=sortset(B,q,n)
        Dnext=Bnew|P
        TD=sortset(D,q,n)
        Hnew=sortset(H,q,n)
        assert expected==TD-Dnext
        assert Dnext<=TD<=Hnew
        transported={}
        for r in range(min(q,n)):
            old=sorted(p for p in E if p%q==r)
            countD=len(D&set(range(r,n,q)))
            for j,p in enumerate(old):
                target=r+q*(countD+j)
                assert target not in TD
                transported[target]=labels[p]
        assert set(transported)==Hnew-TD
        imports=len(Bnew&P)-len(B&P)
        assert imports==len(expected)>=0
        for p in expected:
            assert p not in transported
            transported[p]=next_label;next_label+=1
        assert len(set(transported.values()))==len(transported)
        assert set(transported)==Hnew-Dnext
        assert len(transported)==len(Bnew&P)-initial<=h
        sorted_bits,moves=bitpass(B,q,n)
        assert sorted_bits==Bnew
        assert bitpass(H,q,n)[0]==Hnew
        # Threshold-prefix influx equals actual low arrivals at that boundary.
        _,_,_,swaps=ordinary([i+n*(i not in B) for i in range(n)],q)
        # Distinct refinement can swap same-level numerical keys only if they
        # were physically reversed, which this refinement does not introduce.
        arrivals=sum(a<h<=b and key<n<=upper for a,b,key,upper in swaps)
        assert arrivals==imports
        total_births+=imports;total_crossings+=arrivals
        B=Bnew;H=Hnew;labels=transported
    assert total_births==next_label==total_crossings==len(B&P)-initial
    return total_births


def main():
    cases=0
    for n in range(1,9):
        words=[(),(1,),(2,1),(3,2,1),(2,3,1),(n+2,2,1,1)]
        if n<=5:words+=list(product(range(1,n+2),repeat=2))
        for mask in range(1<<n):
            B={i for i in range(n) if mask>>i&1}
            for h in range(n+1):
                for word in words:
                    history(B,word,n,h);cases+=1
        print(f'N={n}: common-history shadow conservation and labelled births passed',flush=True)
    rng=random.Random(324)
    larger=0
    for _ in range(400):
        n=rng.randrange(10,120);h=rng.randrange(n+1)
        B={i for i in range(n) if rng.randrange(2)}
        word=tuple(rng.randrange(1,n+20) for _ in range(rng.randrange(1,18)))
        history(B,word,n,h);larger+=1
    actual_flux_histories=actual_flux_checks=rank_derivative_checks=abel_checks=0
    for n in range(2,8):
        xs=list(permutations(range(n))) if n<=5 else [rng.sample(range(n),n) for _ in range(50)]
        for x in xs:
            for word in ((1,),(2,1),(3,2,1),(n+2,2,3,1)):
                y=list(x)
                allswaps=[]
                for q in word:
                    z,w,c,swaps=ordinary(y,q)
                    allswaps+=swaps
                    for h in range(n+1):
                        rankmass=sum(y[:h])-sum(z[:h])
                        thresholdimports=sum(len(sortset({i for i,v in enumerate(y) if v<t},q,n)&set(range(h)))
                                             -sum(v<t for v in y[:h]) for t in range(n+1))
                        paidflux=sum(upper-key for a,b,key,upper in swaps if a<h<=b)
                        assert rankmass==thresholdimports==paidflux
                        actual_flux_checks+=1
                        flows=[sum(v<t for v in z[:h])-sum(v<t for v in y[:h])
                               for t in range(n+1)]
                        derivative=[flows[t+1]-flows[t] for t in range(n)]
                        assert derivative==[int(t in z[:h])-int(t in y[:h]) for t in range(n)]
                        crossing=sum(a<h<=b for a,b,_,_ in swaps)
                        assert sum(abs(d) for d in derivative)<=2*crossing
                        assert sum(abs(d) for d in derivative)<=2*min(h,n-h)
                        phi=[rng.randrange(-20,21) for _ in range(n+1)]
                        assert sum(phi[t]*derivative[t] for t in range(n))==sum(
                            (phi[t-1]-phi[t])*flows[t] for t in range(1,n))
                        abel_checks+=1;rank_derivative_checks+=1
                    y=z
                for h in range(n+1):
                    flows=[sum(v<t for v in y[:h])-sum(v<t for v in x[:h])
                           for t in range(n+1)]
                    derivative=[flows[t+1]-flows[t] for t in range(n)]
                    crossing=sum(a<h<=b for a,b,_,_ in allswaps)
                    assert all(f>=0 for f in flows)
                    assert sum(abs(d) for d in derivative)<=2*crossing
                    assert sum(abs(d) for d in derivative)<=2*min(h,n-h)
                    rank_derivative_checks+=1
                actual_flux_histories+=1
    counter_rows=[]
    for q in (2,3,5,10,20,40,80,160):
        n=q+1;x=list(range(n));x[0],x[q]=x[q],x[0]
        y,w,c,_=ordinary(x,q)
        z,w1,c1,_=ordinary(y,1)
        assert z==list(range(n)) and w==1 and w1==0
        total=0
        for t in range(1,q+1):
            B={i for i,v in enumerate(x) if v<t};P={0}
            H=sortset(B|P,q,n);Bsort=sortset(B,q,n)
            assert Bsort==set(range(t)) and H==set(range(t))|{q}
            Hnext,shadow_w=bitpass(H,1,n)
            assert Hnext==set(range(t+1)) and shadow_w==q-t
            total+=shadow_w
            assert history(B,(q,1),n,1)==1
        assert total==q*(q-1)//2
        counter_rows.append(dict(N=n,first_gap=q,actual_whole_moves=w+w1,
                                 actual_whole_comparisons=c+c1,
                                 maximum_one_threshold_shadow_moves=q-1,
                                 all_threshold_shadow_moves=total,
                                 actual_threshold_births=q))
    result=dict(full_history_labelled_shadow_cases=cases,
                larger_arbitrary_word_shadow_cases=larger,
                ordinary_numerical_flux_histories=actual_flux_histories,
                ordinary_threshold_rankmass_swapflux_checks=actual_flux_checks,
                actual_paid_rank_derivative_checks=rank_derivative_checks,
                signed_rank_Abel_pairing_checks=abel_checks,
                one_actual_swap_shadow_amplification=counter_rows,passed=True,
                scope='Protected-prefix shadow exact single-pass commutator and conserved birth lineage across arbitrary full words. Binary stock <=prefix width, but its synthetic movements across all thresholds have quadratic amplification on one actual move; numerical prefix flux is rank-span weighted, not moves.')
    Path('scratch-root-protected-prefix-shadow-transport-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='one_actual_swap_shadow_amplification'},ensure_ascii=False))


if __name__=='__main__':main()
