"""Independent literal audit for the collapsed-column service boundary."""
from itertools import product
from fractions import Fraction
from math import ceil, log
from collections import Counter
from pathlib import Path
import json

def params(K):
    return list(product(*(range(1 << (K-j-1)) for j in range(K))))

def raw_period(K, E):
    q=1<<K; S=sum(E)
    return tuple(r+q*((-1 if r&1 else 1)*S) for r in range(q))

def raw_array(K,E,N):
    q=1<<K; p=raw_period(K,E)
    return [p[i%q]+q*(i//q) for i in range(N)]

def rankize(raw):
    order={v:i for i,v in enumerate(sorted(raw))}
    return [order[v] for v in raw]

def complete_pass(raw,ranks,g):
    N=len(raw); W=C=0
    for root in range(g,N):
        value,rank,at=raw[root],ranks[root],root
        while at>=g:
            C+=1
            if raw[at-g]<=value: break
            raw[at],ranks[at]=raw[at-g],ranks[at-g]
            at-=g; W+=1
        raw[at],ranks[at]=value,rank
    return W,C,max(0,N-g)

def bank(arrays,couplings,N,q):
    ans=Fraction()
    for j,ell,d,pairs in couplings:
        for x,y in pairs:
            ans += Fraction(sum(abs(a-b) for a,b in zip(arrays[x],arrays[y])),N*q*d*len(pairs))
    return ans

def one(K,N):
    q=1<<K; ps=params(K); idx={E:i for i,E in enumerate(ps)}; couplings=[]
    for j in range(K):
        L=1<<(K-j-1)
        for ell in range(L.bit_length()-1):
            d=1<<ell; pairs=[]
            for i,E in enumerate(ps):
                if not ((E[j]>>ell)&1):
                    F=list(E); F[j]+=d; pairs.append((i,idx[tuple(F)]))
            couplings.append((j,ell,d,pairs))
    raws=[raw_array(K,E,N) for E in ps]
    arrays=[x[:] for x in raws]; ranks=[rankize(x) for x in raws]; D=q*q
    assert all(max(abs(x-i) for i,x in enumerate(v))<D for v in raws)
    assert all(all(r[i]<r[i+2] for i in range(N-2)) for r in ranks)
    current=bank(raws,couplings,N,q); assert current==Fraction(K*(K-1),2)
    H=3**ceil(log(2*D,3)); assert H>=2*D
    word=[3**u for u in range(round(log(H,3)),-1,-1)]; stats=Counter(); events=[]
    for g in word:
        if g==H:
            assert all(all(not (r[i]>r[i+g]) for i in range(N-g)) for r in ranks)
        for r in ranks:
            assert all(r[i]<r[i+2] for i in range(max(0,N-2)))
            assert all(r[i]<r[i+2*g] for i in range(max(0,N-2*g)))
            assert all(r[i]<r[i+3*g] for i in range(max(0,N-3*g)))
        W=C=S=0
        for raw,rank in zip(arrays,ranks):
            w,c,s=complete_pass(raw,rank,g); assert w<=N; assert c<=2*N
            W+=w; C+=c; S+=s
        current=bank(arrays,couplings,N,q); events.append(dict(g=g,moves=W,comparisons=C,scans=S,bank=[current.numerator,current.denominator]))
        stats.update(moves=W,comparisons=C,scans=S,passes=1)
    assert all(r==list(range(N)) for r in ranks)
    return dict(K=K,q=q,N=N,source_count=len(ps),D=D,word=word,final_bank=[current.numerator,current.denominator],**stats,events=events)

def main():
    rows=[one(2,64*2*2*(1<<2)**3),one(3,64*3*3*(1<<3)**3),one(4,65536)]
    out=dict(scope='Collapsed sign-column law; K2/K3 declared CB lengths, K4 reduced literal length. Proof CC1--3 is all-K.',rows=rows)
    Path('scratch-agent-oct27b-lower-collapsed-columns-audit.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps(out))

if __name__=='__main__': main()
