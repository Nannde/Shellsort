"""Independent full-support finite witness and arbitrary-order audit.

No constructor/kernel/laboratory/old-verifier imports. Writes its own audit.
"""
from pathlib import Path
from math import gcd
import random
import json


def inv(x):
    if len(x)<2:return list(x),0
    mid=len(x)//2;l,L=inv(x[:mid]);r,R=inv(x[mid:]);a=[];i=j=0;total=L+R
    while i<len(l) and j<len(r):
        if l[i]<r[j]:a.append(l[i]);i+=1
        else:a.append(r[j]);j+=1;total+=len(l)-i
    return a+l[i:]+r[j:],total


def source(N,d,A,large):
    k=d
    for g in large:
        if (g-1)//d==0:k=gcd(k,g)
    head=[(g,(g-1)//d) for g in sorted(large) if 1<=(g-1)//d<A//2 and g%d]
    bins=[(A+c-1)//c for g,c in head];L=1
    for b in bins:L*=b
    assert k>=16*L and d*A<=N
    seen={}
    for z in range(L+1):
        key=tuple(b*((z*g)%k)//k for (g,c),b in zip(head,bins))
        if key in seen:u=z-seen[key];break
        seen[key]=z
    t=d//k*u;F=[A*min(t*r%d,d-t*r%d)//d for r in range(d)];S=sum(F)
    raw=[i+d*F[i%d]-S for i in range(N)]
    assert len(set(raw))==N
    for g in large:assert all(raw[i]<raw[i+g] for i in range(N-g))
    ranks={v:i for i,v in enumerate(sorted(raw))};x=[ranks[v] for v in raw]
    _,I=inv(x);assert I*8192>=N*d*A
    return x,I


def insertion(x,q):
    a=list(x);w=c=0
    for i in range(q,len(a)):
        j=i
        while j>=q:
            c+=1
            if a[j-q]<a[j]:break
            a[j-q],a[j]=a[j],a[j-q];j-=q;w+=1
    return a,w,c


def main():
    rng=random.Random(372061);cases=passes=largepasses=moves=comparisons=checkpoints=0;rows=[]
    for d,A,allow in [(64,32,[8]),(128,32,[4]),(192,32,[8,12]),(256,48,[16,20])]:
        N=d*A;M=d-1
        large={d,N-1,(A//2)*d+1}
        for c in allow:large.add(c*d+rng.randrange(1,d))
        x,I=source(N,d,A,large)
        for experiment in range(6):
            small={1,M,max(1,M//2),max(1,M//3),2,3}
            if experiment>=3:
                small.update(range(1,min(M,16)+1))
            prefix=list(small|large);rng.shuffle(prefix)
            # Repetition and an explicitly EARLY genuinely active small pass.
            prefix=[max(1,M//2)]+prefix+[rng.choice(sorted(large)),rng.choice(sorted(small)),1]
            cur=x;W=C=0;earlymoves=0
            for index,q in enumerate(prefix):
                before=cur;cur,w,c=insertion(cur,q)
                if index==0:earlymoves=w
                for g in large:
                    assert all(cur[i]<cur[i+g] for i in range(N-g));checkpoints+=1
                if q>M:
                    assert w==0 and cur==before and c==N-q;largepasses+=1
                W+=w;C+=c;passes+=1
            assert cur==list(range(N)) and earlymoves>0
            assert (2*M-1)*W>=I and 8192*(2*M-1)*W>=N*d*A and C>=W
            rows.append(dict(d=d,A=A,N=N,threshold=M,addedDenseSmall=experiment>=3,
                             word=prefix,inversions=I,earlySmallMoves=earlymoves,
                             wholeMoves=W,wholeComparisons=C))
            cases+=1;moves+=W;comparisons+=C
    audit=dict(scope='Order-free actual movement theorem and balanced-support corollary; arbitrary finite reorderings fully checked, giant balanced source reused from §371.',
               leanVerified=False,wholeHistories=cases,actualPasses=passes,
               permanentlyInertLargePasses=largepasses,heldLargeOrderCheckpoints=checkpoints,
               actualMoves=moves,actualComparisons=comparisons,earlyPaidSmallPassCases=cases,rows=rows)
    Path('scratch-root-order-free-resonance-move-lower-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({key:audit[key] for key in audit if key!='rows'},ensure_ascii=False))


if __name__=='__main__':main()
