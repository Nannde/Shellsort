"""Independent variable-bin source and full actual-word audit.

No constructor, kernel, laboratory or earlier verifier imports. Writes its
own audit; do not rerun after registered evidence is frozen.
"""
from pathlib import Path
from math import gcd,ceil
from fractions import Fraction as F
import random
import json


def inv(values):
    if len(values)<2:return list(values),0
    mid=len(values)//2;l,L=inv(values[:mid]);r,R=inv(values[mid:]);out=[];i=j=0;count=L+R
    while i<len(l) and j<len(r):
        if l[i]<r[j]:out.append(l[i]);i+=1
        else:out.append(r[j]);j+=1;count+=len(l)-i
    return out+l[i:]+r[j:],count


def certificate(N,prefix,d,A):
    assert A>=32 and d*A<=N
    k=d
    for g in set(prefix):
        if (g-1)//d==0:k=gcd(k,g)
    heads=[(g,(g-1)//d) for g in sorted(set(prefix)) if 1<=(g-1)//d<A//2]
    bins=[(A+c-1)//c for g,c in heads];L=1
    for b in bins:L*=b
    if k<16*L:return None
    seen={};u=None
    for z in range(L+1):
        box=tuple(b*((z*g)%k)//k for (g,c),b in zip(heads,bins))
        if box in seen:u=z-seen[box];break
        seen[box]=z
    assert u is not None and 1<=u<=L
    assert all(b*min((u*g)%k,k-(u*g)%k)<k for (g,c),b in zip(heads,bins))
    t=(d//k)*u;D=d//gcd(t,d);assert D>=16
    ff=[A*min(t*r%d,d-t*r%d)//d for r in range(d)];S=sum(ff)
    v=[d*f-S for f in ff];raw=[i+v[i%d] for i in range(N)]
    assert len(set(raw))==N
    for g in set(prefix):
        c=(g-1)//d
        assert max(ff[r]-ff[(r+g)%d] for r in range(d))<=c
        if c==0:assert t*g%d==0
        assert all(raw[i]<raw[i+g] for i in range(N-g))
    ranked={key:i for i,key in enumerate(sorted(raw))};x=[ranked[key] for key in raw]
    _,I=inv(x)
    low=[r for r in range(d) if 8*(t*r%d)<=d or 8*(t*r%d)>=7*d]
    high=[r for r in range(d) if 8*(t*r%d)>=3*d and 8*(t*r%d)<=5*d]
    assert 8*len(low)>=d and 8*len(high)>=d
    pairs=0
    for r in high:
        i=r
        for s in low:
            for h in range(1,A//16+1):
                j=i+h*d+s-r
                assert i<j<N and raw[i]>raw[j];pairs+=1
    assert I*8192>=N*d*A
    return x,dict(d=d,A=A,k=k,headAllowances=[c for g,c in heads],
                  binCounts=bins,product=L,character=t,orbit=D,inversions=I,
                  checkedExplicitPairs=pairs)


def insertion(x,q,stats):
    y=list(x);W=C=0
    for i in range(q,len(y)):
        j=i
        while j>=q:
            C+=1
            if y[j-q]<y[j]:break
            if stats['sampledSwapIdentities']<2048:
                low=y[j];high=y[j-q]
                drop=1+2*sum(low<y[z]<high for z in range(j-q+1,j))
                assert 1<=drop<=2*q-1
                stats['sampledSwapIdentities']+=1
            y[j],y[j-q]=y[j-q],y[j];j-=q;W+=1
    return y,W,C


def main():
    rng=random.Random(370061);stats=dict(histories=0,actualPasses=0,actualMoves=0,
                                       actualComparisons=0,sampledSwapIdentities=0,
                                       zeroAllowanceCases=0,variableBinCases=0)
    rows=[]
    configs=[(128,32,64,[8]),(128,32,None,[4]),(192,32,None,[8,12]),
             (256,48,None,[16,20]),(384,32,192,[8,12])]
    for d,A,zero,allowances in configs:
        N=d*A
        for repeat in range(3):
            prefix=[c*d+rng.randrange(1,d) for c in allowances]
            prefix.extend([d,((A//2)*d)+1,N-1])
            if zero is not None:prefix.extend([zero,zero])
            prefix.extend([prefix[0],prefix[-1]])
            rng.shuffle(prefix)
            result=certificate(N,prefix,d,A);assert result is not None
            x,row=result;G=d+repeat
            suffix=[G//2,G,G//3,G//2,1]
            assert max(suffix)==G
            current=x;W=C=0;prefixC=0;remainingI=row['inversions']
            for index,q in enumerate(prefix+suffix):
                current,w,c=insertion(current,q,stats)
                _,I=inv(current)
                if index<len(prefix):
                    assert w==0 and c==N-q and current==x
                    prefixC+=c
                else:
                    assert 0<=remainingI-I<=(2*G-1)*w
                    remainingI=I
                W+=w;C+=c;stats['actualPasses']+=1
            assert current==list(range(N)) and remainingI==0
            assert (2*G-1)*W>=row['inversions']
            assert 8192*(2*G-1)*W>=N*d*A and C>=W
            stats['histories']+=1;stats['actualMoves']+=W;stats['actualComparisons']+=C
            stats['zeroAllowanceCases']+=int(zero is not None)
            stats['variableBinCases']+=int(len(set(row['binCounts']))>1)
            row.update(N=N,actualPrefix=prefix,actualSuffix=suffix,suffixMaximum=G,
                       actualMoves=W,actualComparisons=C,paidPrefixComparisons=prefixC)
            rows.append(row)
    # Explicit limits: old gap1 annihilates all nontrivial characters.
    assert certificate(4096,[1,1025],128,32) is None
    # The amplitude product is monotone, including free->active jumps.
    monotone=0
    for c in range(1,65):
        previous=1
        for A in range(32,257):
            b=1 if c>=A//2 else (A+c-1)//c
            assert b>=previous;previous=b;monotone+=1
    audit=dict(scope='Arbitrary-order/repeated actual prefix and true suffix-max finite resonance certificate; no universal matching complexity claim.',
               leanVerified=False,**stats,monotoneAmplitudeFactors=monotone,
               exactZeroGCDRejection=True,rows=rows)
    Path('scratch-root-arbitrary-word-resonance-move-certificate-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({key:audit[key] for key in audit if key!='rows'},ensure_ascii=False))


if __name__=='__main__':main()
