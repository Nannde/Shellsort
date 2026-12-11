"""Independently reconstruct fixed-seed word and all saved literal-period fees.

No candidate/kernel/discovery/frozen verifier imported. The diagnostic family
search is not an all-input upper or an all-N safety claim.
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import hashlib
import json
import random


def word(n):
    H=(n-1).bit_length();K=1
    while (K+1)*2**(K+1)<=H:K+=1
    R=(H+K-1)//K
    rng=random.Random(345061+n*1000003)
    out={1}
    for j in range(H):
        m=2**(H-j)
        for g in [m,m-1]:
            if 0<g<n:out.add(g)
        if j%K:continue
        w=m//2;c=min(R,w)
        for t in range(c):
            lo=w+t*w//c;hi=w+(t+1)*w//c
            g=rng.randrange(lo,hi)
            if 0<g<n:out.add(g)
    return sorted(out,reverse=True),H,K,R


def direct(v,q):
    d=len(v);T=d//gcd(d,q);P=T*q;out=[None]*d;W=0
    for root in range(gcd(d,q)):
        residues=[(root+k*q)%d for k in range(T)]
        keys=[v[r]+k*q for k,r in enumerate(residues)]
        for i in range(T):
            for j in range(i+1,T):W+=abs((keys[j]-keys[i])//P)
        values=sorted(x%P for x in keys)
        assert len(set(values))==T
        mass=sum(keys)-sum(values);assert mass%P==0
        carry,phase=divmod(mass//P,T)
        ordered=values[phase:]+[x+P for x in values[:phase]]
        for k,r in enumerate(residues):out[r]=ordered[k]+carry*P-k*q
    assert len({(r+out[r])%d for r in range(d)})==d
    return out,W


def main():
    root=Path(__file__).resolve().parent
    datafile=root/'scratch-root-balanced-twisted-tent-prefix-probe.json'
    data=json.loads(datafile.read_text())
    counts=dict(words=0,sourceHistories=0,directPeriodicPasses=0,
                fullOldGapPhysicalCoordinates=0,exactBlockingPrices=0)
    rows=[]
    for c in data:
        n=2**c['H'];gaps,H,K,R=word(n)
        assert gaps==list(map(int,c['word'])) and K==c['parameters']['K'] and R==c['parameters']['R']
        scans=sum(n-g for g in gaps)
        for row in c['selected']:
            d=row['d'];t=row['t'];a=int(row['a']);b=int(row['b']);q=int(row['q']);index=row['index']
            assert gaps[index]==q and (t*q)%d==d-1 and gcd(t,d)==1
            # Test b and b+1 directly against each old inequality: the finite
            # family cap is reached and not merely a guessed safe amplitude.
            old=gaps[:index]
            f=[min(a*((t*r)%d),b*(d-(t*r)%d)) for r in range(d)]
            v=[d*x-sum(f) for x in f]
            assert v==list(map(int,row['sourceOffsets']))
            assert max(map(abs,v))<=a*d*d and 8*a*d*d<=n
            for g in old:
                for r in range(d):
                    assert g+v[(r+g)%d]-v[r]>0
                    counts['fullOldGapPhysicalCoordinates']+=1
            if not row['cappedUnboundedB']:
                f1=[min(a*((t*r)%d),(b+1)*(d-(t*r)%d)) for r in range(d)]
                blocker=int(row['blockingOldGap']);assert blocker in old
                assert max(f1[r]-f1[(r+blocker)%d] for r in range(d))>(blocker-1)//d
                counts['exactBlockingPrices']+=1
            L=b*d//(a+b)
            assert L==row['L'] and F(n*L*(L+1),4*d)==F(row['guaranteedMoveLower'])
            assert F(n*L*(L+1),4*d*scans)==F(row['lowerToScans'])
            fees=[]
            for g in gaps:
                v,w=direct(v,g);fees.append(w)
                counts['directPeriodicPasses']+=1
            assert v==[0]*d and fees==list(map(int,row['periodicFees']))
            assert all(w==0 for w in fees[:index])
            assert F(sum(fees),d)==F(row['wholePeriodicMoveDensity'])
            counts['sourceHistories']+=1
            rows.append(dict(H=H,index=index,d=d,t=t,a=str(a),b=str(b),
                             lowerToScans=row['lowerToScans'],wholePeriodDensity=row['wholePeriodicMoveDensity']))
        counts['words']+=1
    audit=dict(scope='Sixteen specified fixed-seed balanced prefix-fixed source histories; finite profiles not all-N/all-input upper.',
               **counts,sourceDataSha256=hashlib.sha256(datafile.read_bytes()).hexdigest(),rows=rows)
    (root/'scratch-root-balanced-twisted-tent-prefix-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
