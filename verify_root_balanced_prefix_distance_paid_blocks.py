"""Independent online two-dimensional counting and actual periodic outputs.

No kernel/constructor/discovery/frozen verifier imported. Online compressed
Fenwick rectangles replace the discovery's offline divide-and-conquer count.
The same classical pair-length identity is checked directly on small cycles.
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
from bisect import bisect_left,bisect_right
import hashlib
import json
import random


def construct(n):
    H=(n-1).bit_length();K=1
    while (K+1)*2**(K+1)<=H:K+=1
    R=(H+K-1)//K;rng=random.Random(345061+n*1000003);gaps={1}
    for j in range(H):
        m=2**(H-j)
        for q in [m,m-1]:
            if 0<q<n:gaps.add(q)
        if j%K:continue
        width=m//2;c=min(R,width)
        for t in range(c):
            q=rng.randrange(width+t*width//c,width+(t+1)*width//c)
            if 0<q<n:gaps.add(q)
    return sorted(gaps,reverse=True),K,R


class BIT:
    def __init__(self,n):self.a=[0]*(n+1)
    def add(self,i,w):
        while i<len(self.a):self.a[i]+=w;i+=i&-i
    def query(self,i):
        z=0
        while i:z+=self.a[i];i-=i&-i
        return z


def online(keys,P):
    n=len(keys);lifts=[x//P for x in keys];res=[x%P for x in keys]
    assert len(set(res))==n
    hs=sorted(set(lifts));ranks=sorted(res);m=len(hs)
    # Prepare compressed residue lists for online prefix rectangles in lift.
    buckets=[[] for _ in range(m+1)]
    for h,r in zip(lifts,res):
        i=bisect_left(hs,h)+1
        while i<=m:buckets[i].append(r);i+=i&-i
    buckets=[sorted(set(b)) for b in buckets]
    trees=[BIT(len(b)) for b in buckets]
    def rect(hi,r):
        total=0
        while hi:
            total+=trees[hi].query(bisect_right(buckets[hi],r));hi-=hi&-hi
        return total
    hc=BIT(m);hvalue=BIT(m);rc=BIT(n)
    cost=0;totalh=0
    for j,(h,r) in enumerate(zip(lifts,res)):
        hi=bisect_left(hs,h)+1;ri=bisect_left(ranks,r)+1
        less=hc.query(hi-1);lesssum=hvalue.query(hi-1)
        notgreater=hc.query(hi);notgreatersum=hvalue.query(hi)
        absolute=h*less-lesssum+(totalh-notgreatersum)-h*(j-notgreater)
        inv=j-rc.query(ri)
        ascending_inv=less-rect(hi-1,r)
        cost+=absolute+inv-2*ascending_inv
        hc.add(hi,1);hvalue.add(hi,h);rc.add(ri,1);totalh+=h
        i=hi
        while i<=m:
            trees[i].add(bisect_left(buckets[i],r)+1,1);i+=i&-i
    if n<=32:
        assert cost==sum(abs((keys[j]-keys[i])//P) for i in range(n) for j in range(i+1,n))
    return cost


def step(v,q,stats):
    d=len(v)
    if q>=max(v)-min(v) or q%d==0:return v[:],0,0
    if all(q+v[(r+q)%d]-v[r]>0 for r in range(d)):return v[:],0,0
    T=d//gcd(d,q);P=T*q;out=[None]*d;W=0
    for root in range(gcd(d,q)):
        residues=[(root+j*q)%d for j in range(T)]
        keys=[v[r]+j*q for j,r in enumerate(residues)]
        W+=online(keys,P);values=sorted(x%P for x in keys)
        mass=sum(keys)-sum(values);assert mass%P==0
        carry,phase=divmod(mass//P,T)
        ordered=values[phase:]+[x+P for x in values[:phase]]
        for j,r in enumerate(residues):out[r]=ordered[j]+carry*P-j*q
        stats['onlineOriginalKeyCoordinates']+=T
    assert sum(out)==sum(v)
    assert len({(r+out[r])%d for r in range(d)})==d
    E=sum(x*x for x in v)-sum(x*x for x in out)
    assert E>=0 and E%(2*q)==0
    stats['activePasses']+=1
    return out,W,E//(2*q)


def main():
    root=Path(__file__).resolve().parent
    file=root/'scratch-root-balanced-prefix-distance-paid-block-probe.json'
    data=json.loads(file.read_text())
    stats=dict(fullOriginalHistories=0,allCompletePasses=0,activePasses=0,
               oldDirectedDualCoordinates=0,primalDistanceNodes=0,
               onlineOriginalKeyCoordinates=0,actualPaidBlocks=0,
               smallDirectOnlinePairChecks=0)
    rng=random.Random(35720261014)
    for n in range(2,24):
        for _ in range(12):
            P=2*n+1;res=rng.sample(range(P),n)
            keys=[P*rng.randrange(-8,9)+r for r in res]
            assert online(keys,P)==sum(abs((keys[j]-keys[i])//P) for i in range(n) for j in range(i+1,n))
            stats['smallDirectOnlinePairChecks']+=1
    rows=[]
    for c in data:
        n=2**c['H'];word,K,R=construct(n);assert word==list(map(int,c['word']))
        d=c['d'];start=c['start'];end=c['end'];q=2**c['b']-1
        assert word[start]==q and end==word.index(2**(c['b']-K)-1)
        D=list(map(int,c['sourceF']));assert len(D)==d and D[0]==0
        edges={}
        for g in word[:start]:
            s=g%d
            if s:edges[s]=min((g-1)//d,edges.get(s,(g-1)//d))
        assert edges=={s:int(w) for s,w in c['edges']}
        # All old directed inequalities give dual feasibility. Each nonzero
        # distance has an equality edge with strictly lower distance, giving
        # a path to the root and proving true shortest-distance primality.
        for s,w in edges.items():
            assert w>0
            for r in range(d):
                assert D[r]<=w+D[(r+s)%d]
                stats['oldDirectedDualCoordinates']+=1
        for r in range(1,d):
            assert any(D[r]==w+D[(r+s)%d] and D[(r+s)%d]<D[r] for s,w in edges.items())
            stats['primalDistanceNodes']+=1
        S=sum(D);v=[d*x-S for x in D]
        assert max(map(abs,v))==int(c['sourceCap'])<=n//8
        fees=[];spans=[]
        for g in word:
            v,w,a=step(v,g,stats);fees.append(w);spans.append(a)
            stats['allCompletePasses']+=1
        assert v==[0]*d and fees==list(map(int,c['periodicFees']))
        assert spans==list(map(int,c['periodicRankSpanFees']))
        assert all(w==0 for w in fees[:start])
        assert F(fees[start],d)==F(c['actualTargetDensity'])
        assert F(sum(fees[start:end]),d)==F(c['actualBlockDensity'])
        assert F(sum(fees),d)==F(c['actualWholeDensity'])
        assert F(sum(fees[start:end]),d*R)==F(c['blockDensityToR'])
        stats['fullOriginalHistories']+=1;stats['actualPaidBlocks']+=1
        rows.append(dict(H=c['H'],b=c['b'],d=d,actualBlockDensity=c['actualBlockDensity'],
                         blockDensityToR=c['blockDensityToR'],wholeDensityToScans=c['wholeDensityToScans']))
        print(json.dumps(dict(verifiedH=c['H'],b=c['b'],d=d,activePasses=stats['activePasses'])),flush=True)
    audit=dict(scope='Eight specified whole original prefix-distance sources and actual paid blocks; independent full replays, NOT all-input block upper or finite full-array equality.',
               **stats,dataSha256=hashlib.sha256(file.read_bytes()).hexdigest(),rows=rows)
    (root/'scratch-root-balanced-prefix-distance-paid-block-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
