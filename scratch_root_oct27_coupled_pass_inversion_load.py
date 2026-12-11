"""Independent exact finite whole-pass cancellation and inversion attribution."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from pathlib import Path
import json


def sortpass(a,g):
    a=a[:];w=0
    for i in range(g,len(a)):
        j=i
        while j>=g and a[j-g]>a[j]:a[j-g],a[j]=a[j],a[j-g];w+=1;j-=g
    return a,w


def pairload(A,B,g,scale):
    loads=[F(0),F(0)];events=0
    for r in range(min(g,len(A))):
        sites=list(range(r,len(A),g));levels=sorted({x for i in sites for x in(A[i],B[i])})
        for low,high in zip(levels,levels[1:]):
            P=[i for i in sites if A[i]<=low<B[i]]
            M=[i for i in sites if B[i]<=low<A[i]]
            if not P or not M:continue
            unit=F(high-low,scale*max(len(P),len(M)))
            for p in P:
                for m in M:
                    i,j=sorted((p,m));ia=A[i]>A[j];ib=B[i]>B[j]
                    assert ia!=ib
                    loads[0 if ia else 1]+=unit;events+=1
    AA,_=sortpass(A,g);BB,_=sortpass(B,g)
    drop=F(sum(abs(a-b) for a,b in zip(A,B))-sum(abs(a-b) for a,b in zip(AA,BB)),scale)
    assert drop==2*sum(loads)
    return loads,events


def main():
    stats=Counter();records=[]
    for K in (2,3,4):
        q=1<<K;n=4*q
        params=list(product(*(range(1<<(K-j-1)) for j in range(K))))
        states=[[i+q*sum((1-2*((i%q)>>j&1))*E[j] for j in range(K)) for i in range(n)] for E in params]
        index={E:i for i,E in enumerate(params)};matchings=[]
        for j in range(K):
            for l in range(K-j-1):
                delta=1<<l;pairs=[]
                for i,E in enumerate(params):
                    if not E[j]&delta:
                        ee=list(E);ee[j]+=delta;pairs.append((i,index[tuple(ee)]))
                matchings.append((q*delta,pairs))
        word=[q+3,3,max(1,q-1),2,q+1,1]
        for g in word:
            oldphi=newphi=F(0);sampleload=[F(0)]*len(params);new=[];W=0
            for A in states:
                B,w=sortpass(A,g);new.append(B);W+=w
            for scale,pairs in matchings:
                for i,j in pairs:
                    oldphi+=F(sum(abs(a-b) for a,b in zip(states[i],states[j])),n*scale*len(pairs))
                    newphi+=F(sum(abs(a-b) for a,b in zip(new[i],new[j])),n*scale*len(pairs))
                    load,events=pairload(states[i],states[j],g,scale)
                    sampleload[i]+=load[0];sampleload[j]+=load[1]
                    stats['fractional_opposite_pairs']+=events;stats['coupled_passes']+=1
            assert oldphi-newphi==F(4,n*len(params))*sum(sampleload)
            records.append({'K':K,'g':g,'drop':str(oldphi-newphi),'mean_moves':str(F(W,len(params))),'mean_load':str(sum(sampleload)/len(params))})
            states=new;stats['whole_law_passes']+=1
    out={'counts':dict(stats),'rows':records,'scope':'Exact finite whole-pass inversion-load identity, NOT a bound on accumulated coupling reuse.'}
    Path(__file__).with_name('scratch-root-oct27-coupled-pass-inversion-load-audit.json').write_text(json.dumps(out,indent=2),encoding='utf8')
    print(json.dumps({'counts':dict(stats),'last_rows':records[-3:]}),flush=True)


if __name__=='__main__':main()
