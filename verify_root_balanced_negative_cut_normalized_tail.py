"""Independent full periodic replay of nine negative-cut block ledgers.

No candidate/kernel/discovery/old-verifier import. Online lift/residue
rectangles differ from discovery offline divide-and-conquer counting.
Finite diagnostics, not an all-input gate or finite-array cost equality.
"""
from pathlib import Path
from fractions import Fraction as F
from bisect import bisect_left,bisect_right
from math import gcd
import hashlib
import json
import random


class Tree:
    def __init__(self,n):self.v=[0]*(n+1)
    def add(self,i,x):
        while i<len(self.v):self.v[i]+=x;i+=i&-i
    def prefix(self,i):
        s=0
        while i:s+=self.v[i];i-=i&-i
        return s


def length(keys,P):
    hs=[x//P for x in keys];rs=[x%P for x in keys];n=len(keys)
    assert len(set(rs))==n
    levels=sorted(set(hs));ranks=sorted(rs);L=len(levels)
    bucket=[[] for _ in range(L+1)]
    for h,r in zip(hs,rs):
        i=bisect_left(levels,h)+1
        while i<=L:bucket[i].append(r);i+=i&-i
    bucket=[sorted(set(b)) for b in bucket];trees=[Tree(len(b)) for b in bucket]
    def rectangle(i,r):
        s=0
        while i:s+=trees[i].prefix(bisect_right(bucket[i],r));i-=i&-i
        return s
    cnt=Tree(L);mass=Tree(L);rct=Tree(n);W=totalh=0
    for j,(h,r) in enumerate(zip(hs,rs)):
        i=bisect_left(levels,h)+1;ri=bisect_left(ranks,r)+1
        less=cnt.prefix(i-1);le=cnt.prefix(i)
        absolute=h*less-mass.prefix(i-1)+totalh-mass.prefix(i)-h*(j-le)
        W+=absolute+(j-rct.prefix(ri))-2*(less-rectangle(i-1,r))
        cnt.add(i,1);mass.add(i,h);rct.add(ri,1);totalh+=h
        at=i
        while at<=L:trees[at].add(bisect_left(bucket[at],r)+1,1);at+=at&-at
    if n<=64:
        assert W==sum(abs((keys[j]-keys[i])//P) for i in range(n) for j in range(i+1,n))
    return W


def pass_sort(v,q,stats):
    d=len(v)
    if q>=max(v)-min(v) or all(q+v[(r+q)%d]-v[r]>0 for r in range(d)):
        return v[:],0
    k=gcd(q,d);T=d//k;P=q*T;out=[None]*d;W=0
    for root in range(k):
        residues=[(root+j*q)%d for j in range(T)]
        keys=[v[r]+j*q for j,r in enumerate(residues)]
        W+=length(keys,P);sortedR=sorted(x%P for x in keys)
        total=sum(keys)-sum(sortedR);assert total%P==0
        carry,phase=divmod(total//P,T)
        values=sortedR[phase:]+[x+P for x in sortedR[:phase]]
        for j,r in enumerate(residues):out[r]=values[j]+carry*P-j*q
        stats['onlineCoordinates']+=T
    assert sum(out)==sum(v) and max(map(abs,out))<=max(map(abs,v))
    assert len({(r+out[r])%d for r in range(d)})==d
    return out,W


def tail(v,stats):
    y,R=pass_sort(v,2,stats);z,S=pass_sort(y,1,stats)
    assert z==[0]*len(v)
    return F(R+S,len(v))


def construct(H):
    N=1<<H;K=1
    while (K+1)*(1<<(K+1))<=H:K+=1
    R=(H+K-1)//K;rng=random.Random(345061+N*1000003);gaps={1}
    for j in range(H):
        m=1<<(H-j)
        gaps.update(g for g in [m,m-1] if 0<g<N)
        if j%K:continue
        width=m//2;count=min(R,width)
        for a in range(count):
            g=rng.randrange(width+a*width//count,width+(a+1)*width//count)
            if g<N:gaps.add(g)
    return sorted(gaps,reverse=True),K,R


def main():
    file=Path('scratch-root-balanced-negative-cut-normalized-tail-probe.json')
    stats=dict(histories=0,wholeWordPasses=0,tailPasses=0,onlineCoordinates=0,exactBlocks=0)
    rows=[]
    for case in json.loads(file.read_text()):
        H=case['H'];N=1<<H;v=list(map(int,case['sourceWindow']));d=len(v)
        assert sum(v)==0 and len({(r+v[r])%d for r in range(d)})==d
        gaps,K,R=construct(H)
        assert gaps==list(map(int,case['word'])) and (K,R)==(case['K'],case['R'])
        cuts={(1<<(H-j))-1:(1<<(H-j)) for j in range(K,H,K)};cuts[1]=1
        firstT=tail(v,stats);stats['tailPasses']+=2
        assert firstT==F(case['initialTailPerN'])
        scale=N;entryT=firstT;start=0;W=0;fees=[];blocks=[]
        for index,q in enumerate(gaps):
            v,w=pass_sort(v,q,stats);fees.append(w);W+=w;stats['wholeWordPasses']+=1
            if q not in cuts:continue
            exitScale=cuts[q];exitT=tail(v,stats);stats['tailPasses']+=2
            P=index-start+1;price=F(W,d)+exitT/exitScale-entryT/scale
            block=dict(start=start,end=index+1,entryScale=str(scale),exitScale=str(exitScale),
                       movesPerN=str(F(W,d)),entryTailPerN=str(entryT),exitTailPerN=str(exitT),
                       passes=P,pricePerN=str(price),priceToPasses=str(price/P))
            assert block==case['blocks'][len(blocks)]
            blocks.append(block);stats['exactBlocks']+=1
            W=0;start=index+1;scale=exitScale;entryT=exitT
        assert start==len(gaps) and v==[0]*d and scale==1
        assert fees==list(map(int,case['perPassMoves'])) and len(blocks)==len(case['blocks'])
        assert sum(F(b['pricePerN']) for b in blocks)==F(sum(fees),d)-firstT/N
        maximum=max(F(b['priceToPasses']) for b in blocks)
        assert maximum==F(case['maxBlockPriceToPasses'])
        rows.append(dict(H=H,name=case['name'],d=d,blocks=len(blocks),maxPriceToPasses=str(maximum)))
        stats['histories']+=1
    audit=dict(scope='Nine specified full periodic histories and exact negative-cut repricing only; no finite upper or all-input theorem.',
               sourceSHA256=hashlib.sha256(file.read_bytes()).hexdigest(),**stats,rows=rows)
    Path('scratch-root-balanced-negative-cut-normalized-tail-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({key:audit[key] for key in audit if key!='rows'}))


if __name__=='__main__':main()
