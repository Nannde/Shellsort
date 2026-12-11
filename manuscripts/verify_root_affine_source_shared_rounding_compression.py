"""Independent shared-rational-rounding and actual static-source audit.

No old kernel/constructor/laboratory/verifier imported. Not a trajectory map.
"""
from pathlib import Path
from fractions import Fraction
from itertools import permutations,product
import random
import json


def raw(p,L,N):
    d=len(p)
    return [i//d*d+p[i%d]+d*L[i%d] for i in range(N)]


def cone_raw(F,N):
    d=len(F);S=sum(F)
    return [i+d*F[i%d]-S for i in range(N)]


def pairs(p,L,N):
    d=len(p);q,b=divmod(N,d);counts=[q+int(r<b) for r in range(d)]
    total=A=0
    for r in range(d):
        for s in range(r+1,d):
            z=L[s]-L[r]-int(p[s]<p[r]);A+=abs(z)
            if z<0:
                t=min(-z,counts[s]);total+=counts[s]*t-t*(t-1)//2
            else:
                t=min(z,max(counts[r]-1,0));total+=counts[r]*t-t*(t+1)//2
    return total,A


def gini(F):
    d=len(F)
    return sum((2*r-d+1)*v for r,v in enumerate(sorted(F)))


def rounded(V,lam):
    values=[lam*v for v in V]
    endpoints=sorted({Fraction(0),Fraction(1)}|{(-v)%1 for v in values})
    result=[]
    for a,b in zip(endpoints,endpoints[1:]):
        theta=(a+b)/2
        F=[(v+theta).numerator//(v+theta).denominator for v in values]
        result.append((b-a,F,theta))
    assert sum(w for w,F,t in result)==1 and len(result)<=len(V)+1
    return result


def held(p,L,g):
    d=len(p)
    return all((r+g)//d*d+p[(r+g)%d]+d*L[(r+g)%d]>p[r]+d*L[r]
               for r in range(d))


def insertion(x,g):
    a=list(x);W=C=0
    for i in range(g,len(a)):
        key=a[i];j=i
        while j>=g:
            C+=1
            if a[j-g]<key:break
            a[j]=a[j-g];j-=g;W+=1
        a[j]=key
    assert C>=len(a)-g
    return a,W,C


def inv(x):
    if len(x)<2:return list(x),0
    m=len(x)//2;l,L=inv(x[:m]);r,R=inv(x[m:])
    out=[];i=j=0;total=L+R
    while i<len(l) and j<len(r):
        if l[i]<r[j]:out.append(l[i]);i+=1
        else:out.append(r[j]);j+=1;total+=len(l)-i
    return out+l[i:]+r[j:],total


def main():
    rng=random.Random(379061)
    configurations=theta_vectors=constraints=leading=finite=actual_count=0
    improved=0
    configs=[]
    for d in range(2,5):
        configs.extend((p,L) for p in permutations(range(d)) for L in product([-1,0,1],repeat=d))
    for d in [5,7,12]:
        for experiment in range(32):
            p=list(range(d));rng.shuffle(p)
            L=[rng.randrange(-8,9) for r in range(d)]
            configs.append((p,L))
    for p,L in configs:
        d=len(p);C=d*(d-1)//2
        V=[Fraction(d*L[r]+p[r]-r,d) for r in range(d)]
        E=[g for g in range(d,4*d+1) if held(p,L,g)]
        candidates=[Fraction(d*((g-1)//d),g) for g in E if g%d]
        lam_best=min([Fraction(1)]+candidates)
        assert lam_best>=Fraction(1,2)
        for lam in sorted({Fraction(1,2),lam_best}):
            entries=rounded(V,lam);theta_vectors+=len(entries)
            if lam>Fraction(1,2):improved+=1
            for weight,F,theta in entries:
                for g in E:
                    assert all(F[r]-F[(r+g)%d]<=(g-1)//d for r in range(d))
                    constraints+=d
            avgG=sum(weight*gini(F) for weight,F,t in entries)
            GV=sum(abs(V[r]-V[s]) for r in range(d) for s in range(r+1,d))
            A=pairs(p,L,0)[1]
            assert avgG==lam*GV and avgG>=lam*(A-C)
            assert max(gini(F) for weight,F,t in entries)>=lam*(A-C)
            leading+=1
            for q in [1,2,5]:
                for b in sorted({0,1,d-1}):
                    N=q*d+b;I=pairs(p,L,N)[0]
                    avgI=sum(weight*pairs(range(d),F,N)[0] for weight,F,t in entries)
                    m=(N+d-1)//d
                    loss=(1+lam)*q*C if b==0 else (2+lam)*m*C
                    assert avgI>=lam*I-loss
                    assert max(pairs(range(d),F,N)[0] for weight,F,t in entries)>=lam*I-loss
                    finite+=1
                    if q==1 and b==1 and configurations%16==0:
                        _,literal=inv(raw(p,L,N));assert literal==I
                        for weight,F,t in entries:
                            _,literal=inv(cone_raw(F,N))
                            assert literal==pairs(range(d),F,N)[0]
                        actual_count+=1
        configurations+=1

    # The large-gap premise is essential. The source is full-period2-sorted,
    # but half-rounded displacement with theta0 violates its zero allowance.
    p=[0,2,1];L=[0,0,0];d=3;g=2
    assert held(p,L,g)
    V=[Fraction(p[r]-r,d) for r in range(d)]
    F=[(v/2).numerator//(v/2).denominator for v in V]
    assert F==[0,0,-1]
    assert any(F[r]-F[(r+g)%d]>(g-1)//d for r in range(d))

    rows=[];moves=comparisons=passes=inert=checkpoints=0
    for d in [12,24,48]:
        p=list(range(d));rng.shuffle(p)
        L=[rng.randrange(-6,7) for r in range(d)]
        V=[Fraction(d*L[r]+p[r]-r,d) for r in range(d)]
        N=64*d;M=d-1;C=d*(d-1)//2
        E=set(g for g in range(d,12*d) if held(p,L,g))
        E=set(sorted(E)[:6])|{N-1}
        assert E and all(held(p,L,g) for g in E)
        entries=rounded(V,Fraction(1,2))
        selected=max(entries,key=lambda entry:pairs(range(d),entry[1],N)[0])
        weight,F,theta=selected
        Iold=pairs(p,L,N)[0];Inew=pairs(range(d),F,N)[0]
        assert Iold<=2*Inew+3*(N//d)*C
        for Fentry in [entry[1] for entry in entries]:
            assert all(all(Fentry[r]-Fentry[(r+g)%d]<=(g-1)//d for r in range(d)) for g in E)
        middle=list(E|{1,2,M});rng.shuffle(middle)
        word=[M]+middle+[min(E),2,1]
        actual=[]
        for name,xraw,I in [('generic',raw(p,L,N),Iold),('rounded',cone_raw(F,N),Inew)]:
            ranks={v:i for i,v in enumerate(sorted(xraw))};x=[ranks[v] for v in xraw]
            _,literalI=inv(x);assert literalI==I
            cur=x;W=Cfee=0
            for g in word:
                cur,w,c=insertion(cur,g)
                if g in E:assert w==0;inert+=1
                for gap in E:
                    assert all(cur[i]<cur[i+gap] for i in range(N-gap));checkpoints+=1
                W+=w;Cfee+=c;passes+=1
            assert cur==list(range(N)) and (2*M-1)*W>=I
            assert Cfee>=W and Cfee>=sum(N-g for g in word)
            moves+=W;comparisons+=Cfee
            actual.append(dict(source=name,inversions=I,moves=W,comparisons=Cfee))
        rows.append(dict(N=N,d=d,originalResiduePermutation=p,originalLifts=L,
                         sharedTheta=str(theta),roundedHeight=F,word=word,
                         scope='Two DIFFERENT original sources; no per-pass trajectory identification',
                         histories=actual))

    audit=dict(scope='Shared rounding STATIC-source comparison with exact theta expectations '
                     'and finite truncation; not an actual-history simulation or uniform-input law.',
               leanVerified=False,genericSourceConfigurations=configurations,
               allRoundingVectors=theta_vectors,sameLargeOrderConstraints=constraints,
               exactLeadingInventoryExpectations=leading,
               finiteInventoryComparisonChecks=finite,
               literalFiniteInventorySpotChecks=actual_count,
               improvedContractionCases=improved,smallGapLimitationChecked=True,
               actualWholeHistories=6,actualPasses=passes,inertLargePasses=inert,
               heldLargeOrderChecks=checkpoints,actualMoves=moves,actualComparisons=comparisons,
               rows=rows)
    Path('scratch-root-affine-source-shared-rounding-compression-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'},ensure_ascii=False))


if __name__=='__main__':main()
