"""Fresh literal global cut entropy checks, ordinary finite arrays.
No old verifier/registration/import is used. Integer products validate
the monotonicity and own-endpoint factor before logarithmic fee bounds.
"""
from fractions import Fraction
from math import prod,log
from random import Random
import json

def state(x,p):
    n=len(x);E={(i,j)for i in range(p+1)for j in range(p+1,n)if x[i]>x[j]}
    deg=[0]*n
    for i,j in E:deg[i]+=1;deg[j]+=1
    return E,deg,prod(v+1 for v in deg)

def run(x,word,C,G):
    x=list(x);n=len(x);cuts=list(range(G-1,n-1,G));initial={p:state(x,p)[2]for p in cuts};thick=hits=tests=0
    assert all(initial[p] <=(2*C-1)**(2*C-2)for p in cuts)
    for g in word:
        for i in range(g,n):
            j=i
            while j>=g and x[j-g]>x[j]:
                l,r=j-g,j;A,B=x[l],x[r];old={p:state(x,p)for p in cuts}
                x[l],x[r]=B,A;assigned=next((p for p in cuts if l<=p<r),None)
                for p in cuts:
                    E,d,P=old[p];F,e,Q=state(x,p);tests+=1
                    assert Q<=P
                    if not l<=p<r:assert P==Q;continue
                    assert F<=E
                    dead=E-F;rr=sum(u==l for u,v in dead);ll=sum(v==r for u,v in dead)
                    assert len(dead)==A-B==rr+ll-1
                    c,dd=e[l],e[r];own=Fraction(c+1+rr,c+1)*Fraction(dd+1+ll,dd+1)
                    # GD depths in the OLD actual state (reconstruct endpoints).
                    oldvalues=x[:];oldvalues[l],oldvalues[r]=A,B
                    assert c==sum(v<B for v in oldvalues[p+1:])
                    assert dd==sum(v>A for v in oldvalues[:p+1])
                    assert Fraction(P,Q)>=own>=1+Fraction(A-B+1,c+dd+2)
                    if p==assigned and r-l>=G and 2*(A-B+1)>=c+dd+2:thick+=1
                hits+=1;j-=g
    budget=sum(log(P)for P in initial.values())/log(1.5)
    assert thick<=budget+1e-10
    return dict(successes=hits,cut_checks=tests,thick_assigned=thick,exact_initial_log_budget=budget)

if __name__=='__main__':
    rng=Random(184518);rows=[]
    for n,C,G in[(12,3,2),(20,4,3),(30,5,4),(40,7,6)]:
        total=dict(successes=0,cut_checks=0,thick_assigned=0)
        for _ in range(20):
            x=[]
            for s in range(0,n,C):
                block=list(range(s,min(n,s+C)));rng.shuffle(block);x.extend(block)
            word=[rng.randrange(1,n)for _ in range(10)]+[1]
            out=run(x,word,C,G)
            for k in total:total[k]+=out[k]
        row=dict(n=n,C=C,G=G,histories=20,**total);rows.append(row);print(row,flush=True)
    open('scratch-route-inverse-pressure-global-cut-hook-entropy.json','w').write(json.dumps(rows,indent=2))
