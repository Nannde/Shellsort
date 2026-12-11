"""Independent canonical-completion gauge and protected-prefix rank stars.

Exact physical per-rank insertion credits give gauge node values; a separate
binary two-marker first-collision kernel computes activated stars. No frozen
verifier imports.
"""
from itertools import permutations,product
from functools import lru_cache
from pathlib import Path
import random
import json


def credits(x,word,weights):
    y=list(x);n=len(x)
    paid=[0]*n;W=C=T=0
    for q,(alpha,beta) in zip(word,weights):
        for i in range(q,n):
            value=y[i];j=i
            w=c=0
            while j>=q:
                c+=1
                if y[j-q]<value:break
                upper=y[j-q]
                T+=sum(value<y[h]<upper for h in range(j-q+1,j))
                y[j]=upper;j-=q;w+=1
            y[j]=value
            paid[value]+=alpha*w+beta*c
            W+=w;C+=c
    return tuple(y),tuple(paid),W,C,T


def costedge(low,v,word,weights,n):
    B=set(low);p=v;total=0
    for q,(alpha,beta) in zip(word,weights):
        earlier=sum(i in B for i in range(p%q,p,q))
        w=p//q-earlier
        total+=alpha*w+beta*(w+int(earlier>0))
        counts={}
        for i in B:counts[i%q]=counts.get(i%q,0)+1
        p=p%q+q*counts.get(p%q,0)
        B={r+q*j for r,c in counts.items() for j in range(c)}
    return total


def first(low,u,v,word,weights,n):
    B=set(low);a=u;b=v
    for q,(alpha,beta) in zip(word,weights):
        if a%q==b%q:
            sign=1 if a<b else -1
            chi=int(any(i<max(a,b) and i%q==a%q for i in B))
            return sign*(alpha+beta*chi),sign,chi,q
        counts={}
        for i in B:counts[i%q]=counts.get(i%q,0)+1
        a=a%q+q*counts.get(a%q,0)
        b=b%q+q*counts.get(b%q,0)
        B={r+q*j for r,c in counts.items() for j in range(c)}
    return 0,0,0,None


def canonical(low,word,weights,n):
    order=sorted(low)+[i for i in range(n) if i not in low]
    x=[None]*n
    for rank,p in enumerate(order):x[p]=rank
    _,paid,_,_,_=credits(x,word,weights)
    return sum(paid[len(low):])


def stars(low,v,word,weights,n):
    out=[]
    for u in range(v):
        if u in low:continue
        saturated=set(low)|set(range(u))
        value,sign,chi,q=first(saturated,u,v,word,weights,n)
        # Prefix shield: tail-restricted q-passes track exactly these markers.
        local_low={i-u for i in saturated if i>=u}
        local=first(local_low,0,v-u,word,[(1,0)]*len(word),n-u)
        assert local[1]==sign and local[3]==q
        if q is not None and u>=q:
            assert chi==1
        out.append((u,value,sign))
    return out


def main():
    gauge_edges=physical_paths=selected_stars=triple_traffic_checks=0
    gauge_risk_checks=0
    rng=random.Random(323)
    for n in range(2,8):
        words=[(),(1,),(2,1),(3,2,1),(2,3,1),(n+2,2,1,1)]
        words+=[tuple(rng.randrange(1,n+3) for _ in range(4)) for _ in range(4)]
        for word in words:
            weights=tuple((rng.randrange(3),rng.randrange(3)) for _ in word)
            @lru_cache(None)
            def baseline(mask):
                return canonical({i for i in range(n) if mask>>i&1},word,weights,n)
            for mask in range(1<<n):
                low={i for i in range(n) if mask>>i&1}
                for v in range(n):
                    if v in low:continue
                    omega=costedge(low,v,word,weights,n)
                    activated=stars(low,v,word,weights,n)
                    r=sum(value for _,value,_ in activated)
                    assert r==omega+baseline(mask|1<<v)-baseline(mask)
                    selected_stars+=len(activated)
                    gauge_edges+=1
            for x in permutations(range(n)):
                out,paid,W,C,T=credits(x,word,weights)
                sites=sorted(range(n),key=lambda v:x[v])
                low=set();mask=0;residual=0;negative=positive=0
                for rank,v in enumerate(sites):
                    omega=costedge(low,v,word,weights,n)
                    assert omega==paid[rank]
                    activated=stars(low,v,word,weights,n)
                    residual+=sum(value for _,value,_ in activated)
                    positive+=sum(sign==1 for _,_,sign in activated)
                    negative+=sum(sign==-1 for _,_,sign in activated)
                    low.add(v);mask|=1<<v
                identity_fee=sum(credits(tuple(range(n)),word,weights)[1])
                assert sum(paid)==identity_fee+residual
                physical_paths+=1
                if out==tuple(range(n)) and 1 in word:
                    inversions=sum(x[i]>x[j] for i in range(n) for j in range(i+1,n))
                    assert positive+negative==inversions
                    assert positive-negative==W
                    assert negative==T
                    triple_traffic_checks+=1
            # Exact conjugation of risk transfers: coefficient law check by
            # first-rank recurrence, no invoking the exponential identity.
            @lru_cache(None)
            def original_law(mask):
                if mask==(1<<n)-1:return {0:1}
                low={i for i in range(n) if mask>>i&1}
                law={}
                for v in range(n):
                    if v in low:continue
                    shift=costedge(low,v,word,weights,n)
                    for e,c in original_law(mask|1<<v).items():
                        law[e+shift]=law.get(e+shift,0)+c
                return law
            @lru_cache(None)
            def residual_law(mask):
                if mask==(1<<n)-1:return {0:1}
                low={i for i in range(n) if mask>>i&1}
                law={}
                for v in range(n):
                    if v in low:continue
                    shift=sum(value for _,value,_ in stars(low,v,word,weights,n))
                    for e,c in residual_law(mask|1<<v).items():
                        law[e+shift]=law.get(e+shift,0)+c
                return law
            for mask in range(1<<n):
                assert original_law(mask)=={e+baseline(mask):c for e,c in residual_law(mask).items()}
                gauge_risk_checks+=1
        print(f'N={n}: exact activated star gauge, physical credits and tail shields passed',flush=True)
    rotation_rows=[]
    for k in (2,3,5,8,16,32,64):
        n=2*k;word=(k,1);weights=((1,0),(1,0))
        x=tuple(range(k,2*k))+tuple(range(k))
        _,_,W,C,T=credits(x,word,weights)
        assert W==k and T==k*(k-1)//2
        low=set();pos=neg=0
        for j in range(k):
            v=k+j
            parts=stars(low,v,word,weights,n)
            assert sum(value for _,value,_ in parts)==k-2*j
            assert canonical(low,word,weights,n)==j*(k-j)
            pos+=sum(sign==1 for _,_,sign in parts)
            neg+=sum(sign==-1 for _,_,sign in parts)
            low.add(v)
        assert pos==k*(k+1)//2 and neg==k*(k-1)//2
        assert canonical(low,word,weights,n)==0
        rotation_rows.append(dict(N=n,actual_moves=W,positive_activated_pairs=pos,
                                  negative_activated_pairs=neg,
                                  canonical_baseline_peak=(k*k)//4))
    result=dict(exact_gauge_rank_edges=gauge_edges,
                explicit_activated_star_pair_checks=selected_stars,
                actual_original_rank_paths=physical_paths,
                actual_triple_traffic_partition_checks=triple_traffic_checks,
                conditional_coefficient_gauge_conjugation_checks=gauge_risk_checks,
                half_rotation_signed_cancellation_examples=rotation_rows,passed=True,
                scope='Explicit canonical-completion node gauge leaves only next-rank activated signed stars, protected-prefix tail reduction and exact risk conjugation. Positive/unsigned activated volume still quadratically exceeds actual moves on one cheap input; no final uniform signed occupation budget.')
    Path('scratch-root-activated-star-gauge-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='half_rotation_signed_cancellation_examples'},ensure_ascii=False))


if __name__=='__main__':main()
