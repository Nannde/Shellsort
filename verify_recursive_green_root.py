"""Independent semigroup-DP audit of recursive actual Green inputs."""
from collections import defaultdict
from pathlib import Path
import json,math


def word(B):
    out=set();a=1
    while a<B:
        b=a
        while b<B:out.add(b);b*=3
        a*=2
    return sorted(out,reverse=True)


def births(B):
    dp=[False]*B;dp[0]=True;H=[0]*B
    for q in word(B):
        for t in range(q,B):
            if dp[t-q] and not dp[t]:dp[t]=True;H[t]=q
    assert all(dp)
    return H


def build(T,cut,H):
    assert 0 in T
    assert all(H[t]>cut for t in T if t)
    groups=defaultdict(set)
    for t in T:
        if t:groups[H[t]].add(t)
    order=[0];cost=len(T)-1;nodes=1;length={0:0}
    for g in sorted(groups,reverse=True):
        assert g in groups[g]
        U={t-g for t in groups[g]}
        assert all(t>=0 for t in U)
        child,c,n,l=build(U,g,H)
        order += [t+g for t in child]
        cost+=c;nodes+=n
        length.update({t+g:k+1 for t,k in l.items()})
    assert set(order)==T and len(order)==len(T)
    assert cost==sum(length.values())
    return order,cost,nodes,length


def actual(K,x,Q):
    total=0
    for q in Q:
        groups=defaultdict(list)
        for p in K:groups[p%q].append(p)
        y=dict(x)
        for c in groups.values():
            vals=[x[p] for p in c]
            total+=sum(a>b for i,a in enumerate(vals) for b in vals[i+1:])
            for p,a in zip(c,sorted(vals)):y[p]=a
        x=y
    return total


def main():
    results=[];nodes=0
    for h in sorted(word(145)):
        S=round(math.log(h)/math.log(2)) # conservative bound, no affine import
        B=int(h*(1+4*S))+2
        H=births(B);K=[t for t in range(B) if H[t]==h]
        assert len(K)==h
        M=max(K);T={M-p for p in K}
        assert T=={p-h for p in K}
        O,C,n,L=build(T,h,H);nodes+=n
        x={M-t:i for i,t in enumerate(O)}
        paid=actual(K,x,[q for q in word(B) if q>h])
        assert paid>=C
        results.append(dict(h=h,certificate=C,actual=paid,nodes=n))
    globalcases=[]
    for B in (128,512,2048):
        H=births(B);Q=word(B);bands=defaultdict(list)
        for u in range(1,B):bands[H[u]].append(u)
        denom=2*(1+4*(B.bit_length()-1));X=B//denom
        selected=set();two=1
        while two<=X:
            three=1
            while two*three*3<=X:three*=3
            selected.add(two*three);two*=2
        x=[None]*B;x[B-1]=0;offset=1;C=0
        for h in Q:
            K=bands[h];m=len(K)
            if h in selected and h>1:
                assert m==h
                M=max(K);O,cert,_,_=build({M-u for u in K},h,H)
                ranks={M-t:i for i,t in enumerate(O)};C+=cert
            else:ranks={u:i for i,u in enumerate(K)}
            for u in K:x[B-1-u]=offset+m-1-ranks[u]
            offset+=m
        assert sorted(x)==list(range(B))
        paid=protected=G=0
        for q in Q:
            for h in Q:
                if h>=q:continue
                P=sorted(B-1-u for u in bands[h]);chains=defaultdict(list)
                for i in P:chains[i%q].append(i)
                for c in chains.values():
                    vals=[x[i] for i in c]
                    protected+=sum(a>b for i,a in enumerate(vals) for b in vals[i+1:])
            G+=sum(H[v]==q and (H[u]==0 or H[u]>q)
                   for u in range(B) for v in range(u+q,B,q))
            chains=defaultdict(list)
            for i in range(B):chains[i%q].append(i)
            for c in chains.values():
                vals=[x[i] for i in c]
                paid+=sum(a>b for i,a in enumerate(vals) for b in vals[i+1:])
                for i,a in zip(c,sorted(vals)):x[i]=a
        assert x==list(range(B))
        assert protected>=C and paid>=G+C
        globalcases.append(dict(B=B,selected_bands=len(selected),certificate=C,
                                actual_protected=protected,actual_total=paid,Green=G))
    out=dict(bands=len(results),recursive_nodes=nodes,globalcases=globalcases,passed=True,results=results)
    Path('scratch-recursive-green-root-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(out))


if __name__=='__main__':main()
