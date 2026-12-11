"""Independent arbitrary-residue affine finite pair and order audit.

No old affine kernel, constructor, lab or frozen-verifier import.
"""
from pathlib import Path
from itertools import permutations,product
import random
import json


def raw(p,L,N):
    d=len(p)
    return [i//d*d+p[i%d]+d*L[i%d] for i in range(N)]


def inversion(x):
    if len(x)<2:return list(x),0
    m=len(x)//2;l,L=inversion(x[:m]);r,R=inversion(x[m:])
    out=[];i=j=0;total=L+R
    while i<len(l) and j<len(r):
        if l[i]<r[j]:out.append(l[i]);i+=1
        else:out.append(r[j]);j+=1;total+=len(l)-i
    return out+l[i:]+r[j:],total


def pairs(p,L,N):
    d=len(p);q,b=divmod(N,d);counts=[q+int(r<b) for r in range(d)]
    total=A=B=Z=0
    for r in range(d):
        for s in range(r+1,d):
            z=L[s]-L[r]-int(p[s]<p[r]);A+=abs(z);B+=z*(z+1)//2;Z=max(Z,abs(z))
            if z<0:
                t=min(-z,counts[s]);total+=counts[s]*t-t*(t-1)//2
            else:
                t=min(z,max(counts[r]-1,0));total+=counts[r]*t-t*(t+1)//2
    assert B>=0
    return total,A,B,Z


def crossing(lifts,residues):
    def recurse(indices):
        if len(indices)<2:return 0
        mid=len(indices)//2;left=indices[:mid];right=indices[mid:]
        count=recurse(left)+recurse(right)
        coordinate={v:r+1 for r,v in enumerate(sorted(residues[i] for i in indices))}
        bit=[0]*(len(indices)+1);i=inserted=0
        left.sort(key=lambda a:lifts[a]);right.sort(key=lambda a:lifts[a])
        for j in right:
            while i<len(left) and lifts[left[i]]<lifts[j]:
                k=coordinate[residues[left[i]]]
                while k<len(bit):bit[k]+=1;k+=k&-k
                i+=1;inserted+=1
            k=coordinate[residues[j]];low=0
            while k:low+=bit[k];k-=k&-k
            count+=inserted-low
        return count
    return recurse(list(range(len(lifts))))


def fast(p,L):
    d=len(p);ordered=sorted(L)
    G=sum((2*r-d+1)*v for r,v in enumerate(ordered))
    _,Ip=inversion(p);Q=crossing(L,p)
    A=G+Ip-2*Q
    counts=[0]*(d+1);sums=[0]*(d+1);total_count=total_sum=weighted=0
    for residue,lift in zip(p,L):
        k=residue+1;lowcount=lowsum=0
        while k:
            lowcount+=counts[k];lowsum+=sums[k];k-=k&-k
        weighted+=lift*(total_count-lowcount)-(total_sum-lowsum)
        k=residue+1
        while k<=d:
            counts[k]+=1;sums[k]+=lift;k+=k&-k
        total_count+=1;total_sum+=lift
    value=d*sum(v*v for v in L)-sum(L)**2+sum((2*r-d+1)*v for r,v in enumerate(L))-2*weighted
    assert value%2==0 and value>=0
    return A,value//2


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


def main():
    rng=random.Random(378061)
    all_lengths=wholeperiod=rapid=orders=finite_universal=large_lifts=0
    configs=[]
    for d in range(2,5):
        configs.extend((p,L) for p in permutations(range(d)) for L in product([-1,0,1],repeat=d))
    for d in [5,7,12,32]:
        for experiment in range(32):
            p=list(range(d));rng.shuffle(p)
            L=[rng.randrange(-5,6) for _ in range(d)]
            configs.append((p,L))
    for p,L in configs:
        d=len(p)
        _,A,B,Z=pairs(p,L,0)
        assert fast(p,L)==(A,B);rapid+=1
        for N in sorted({0,1,d-1,d,d+1,2*d-1,2*d+1,(Z+1)*d,(Z+1)*d+1}):
            x=raw(p,L,N);_,I=inversion(x);count,A,B,Z=pairs(p,L,N)
            assert len(set(x))==N and I==count
            q,b=divmod(N,d)
            assert max(0,q-Z)*A<=I<=((N+d-1)//d)*A
            if b==0 and q>=Z:assert I==q*A-B;wholeperiod+=1
            all_lengths+=1
        for g in range(1,2*d+1):
            valid=True
            for r in range(d):
                s=(r+g)%d;w=(r+g)//d
                literal=p[s]+d*(L[s]+w)-p[r]-d*L[r]>0
                test=True if s==r else L[r]-L[s]<=w-int(p[s]<p[r])
                assert literal==test
                valid &= test;orders+=1
            if valid:
                x=raw(p,L,4*d)
                assert all(x[i]<x[i+g] for i in range(len(x)-g))
    for d in range(2,8):
        for p in permutations(range(d)):
            L=[0]*d;N=d;x=raw(p,L,N)
            count,_,_,_=pairs(p,L,N);_,I=inversion(p)
            assert x==list(p) and count==I
            for g in range(1,d):
                finite=all(p[r]<p[r+g] for r in range(d-g))
                full=all(0<=((r+g)//d)-int(p[(r+g)%d]<p[r]) for r in range(d))
                assert finite==full
            finite_universal+=1
    for experiment in range(100):
        d=rng.randrange(2,32);p=list(range(d));rng.shuffle(p)
        L=[rng.randrange(-10**12,10**12) for _ in range(d)]
        N=rng.randrange(1,200);_,I=inversion(raw(p,L,N))
        assert pairs(p,L,N)[0]==I
        assert fast(p,L)==pairs(p,L,0)[1:3]
        large_lifts+=1

    # Common-residue input class is not closed under a true periodic gap2:
    initial=[-1,4,1,2]
    finite_long=raw([3,0,1,2],[-1,1,0,0],48)
    output,W,C=insertion(finite_long,2)
    center=range(16,20)
    assert [output[i]-i//4*4 for i in center]==[-1,2,1,4]
    assert len({(output[i]-i)%4 for i in center})>1
    # Boundary restrictions cannot silently be substituted for a finite pass.
    finite,Wb,Cb=insertion([2,-1],1)
    assert finite==[-1,2] and finite!=[0,1] and Wb==1
    _,periodA,_,_=pairs([0,1],[1,-1],0)
    assert periodA==2 and periodA!=Wb

    actual_rows=[];moves=comparisons=passes=inert=held=0
    for d in [12,24,48]:
        p=list(range(d));rng.shuffle(p)
        L=[rng.randrange(-3,4) for _ in range(d)]
        _,A,B,Z=pairs(p,L,0);q=4*(Z+1);N=q*d
        assert fast(p,L)==(A,B)
        xraw=raw(p,L,N);_,I=inversion(xraw)
        assert I==q*A-B and I>0
        ranks={v:i for i,v in enumerate(sorted(xraw))};x=[ranks[v] for v in xraw]
        heldg=[]
        for g in range(d,N):
            if all((r+g)//d*d+p[(r+g)%d]+d*L[(r+g)%d]>p[r]+d*L[r]
                   for r in range(d)):
                heldg.append(g)
        E=set(heldg[:5])|{N-1};M=d-1
        # Explicitly include only genuinely held large gaps in this actual word.
        assert all(all(x[i]<x[i+g] for i in range(N-g)) for g in E)
        middle=list(E|{1,2,M});rng.shuffle(middle)
        word=[M]+middle+[min(E),2,1]
        cur=x;W=C=0
        for g in word:
            cur,w,c=insertion(cur,g)
            if g in E:assert w==0;inert+=1
            for z in E:
                assert all(cur[i]<cur[i+z] for i in range(N-z));held+=1
            W+=w;C+=c;passes+=1
        assert cur==list(range(N)) and (2*M-1)*W>=I
        assert C>=W and C>=sum(N-g for g in word)
        moves+=W;comparisons+=C
        actual_rows.append(dict(N=N,d=d,residuePermutation=p,lifts=L,
                                affineLength=A,boundary=B,inversions=I,
                                word=word,moves=W,comparisons=C))

    audit=dict(scope='Exact all-length arbitrary-residue affine inventories and full '
                     'finite actual source histories; no finite/infinite trajectory identification.',
               leanVerified=False,allLengthExactInventoryChecks=all_lengths,
               fastWholePeriodIdentities=wholeperiod,fastDominanceBoundaryChecks=rapid,
               exactResidueGapConstraintChecks=orders,allFinitePermutationSources=finite_universal,
               hugeLiftTruncationChecks=large_lifts,residueClassClosureCounterexample=True,
               finiteInfiniteBoundaryCounterexample=True,
               actualWholeHistories=len(actual_rows),actualPasses=passes,
               inertLargePasses=inert,heldLargeOrderChecks=held,
               actualMoves=moves,actualComparisons=comparisons,rows=actual_rows)
    Path('scratch-root-general-affine-exact-finite-inventory-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'},ensure_ascii=False))


if __name__=='__main__':main()
