"""Independent actual sources/whole-period fees for the all-divisor profile.

Imports no constructor/kernel/discovery/registered verifier. Finite profiles
remain diagnostics; they do not certify all-N or all-input safety.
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
    R=(H+K-1)//K;rng=random.Random(345061+n*1000003);gaps={1}
    for j in range(H):
        m=2**(H-j)
        for q in [m,m-1]:
            if 0<q<n:gaps.add(q)
        if j%K:continue
        w=m//2;c=min(R,w)
        for t in range(c):
            q=rng.randrange(w+t*w//c,w+(t+1)*w//c)
            if 0<q<n:gaps.add(q)
    return sorted(gaps,reverse=True)


def direct(v,q):
    d=len(v);T=d//gcd(d,q);P=T*q;out=[None]*d;W=0
    for root in range(gcd(d,q)):
        residues=[(root+j*q)%d for j in range(T)]
        keys=[v[r]+j*q for j,r in enumerate(residues)]
        for i in range(T):
            for j in range(i+1,T):W+=abs((keys[j]-keys[i])//P)
        values=sorted(x%P for x in keys);assert len(set(values))==T
        mass=sum(keys)-sum(values);assert mass%P==0
        carry,phase=divmod(mass//P,T)
        ordered=values[phase:]+[x+P for x in values[:phase]]
        for j,r in enumerate(residues):out[r]=ordered[j]+carry*P-j*q
    assert sum(out)==sum(v)
    assert len({(r+out[r])%d for r in range(d)})==d
    return out,W


def main():
    root=Path(__file__).resolve().parent
    file=root/'scratch-root-balanced-all-divisor-tent-profile.json'
    data=json.loads(file.read_text())
    stats=dict(exactWords=0,wholeSourceHistories=0,noncoprimeSourceHistories=0,
               directCompletePeriodicPasses=0,oldPhysicalGapCoordinates=0,
               exactCrossClassBlockingTests=0,exactSlopeSelections=0)
    for c in data:
        n=2**c['H'];gaps=word(n);assert gaps==list(map(int,c['word']))
        scans=sum(n-g for g in gaps)
        for row in c['selected']:
            q=int(row['q']);d=row['d'];k=row['k'];D=row['D'];t=row['t']
            a=int(row['a']);b=int(row['b']);index=row['index']
            assert q==gaps[index] and k==gcd(q,d) and d==k*D and D>=2
            assert (t*(q//k))%D==D-1 and gcd(t,D)==1
            assert a==q//d+1 and 8*k*a*D*D<=n
            cap=None
            for g in gaps[:index]:
                z,e=divmod(g,k);phases={(t*z)%D}
                if e:phases.add((t*(z+1))%D)
                price=(g-1)//d
                for s in phases:
                    if s and price<a*(D-s):
                        cap=price//s if cap is None else min(cap,price//s)
                        stats['exactCrossClassBlockingTests']+=1
            assert cap is None or cap>0
            assert (None if cap is None else str(cap))==row['prefixCap']
            assert b==(a*(D-1) if cap is None else min(cap,a*(D-1)))
            stats['exactSlopeSelections']+=1
            f=[min(a*((t*u)%D),b*(D-(t*u)%D)) for u in range(D)];S=sum(f)
            v=[k*(D*f[r//k]-S) for r in range(d)]
            assert v==list(map(int,row['sourceOffsets']))
            for g in gaps[:index]:
                for r in range(d):
                    assert g+v[(r+g)%d]-v[r]>0
                    stats['oldPhysicalGapCoordinates']+=1
            L=b*D//(a+b);assert L==row['L']
            lower=F(n*L*(L+1),4*D)
            assert lower==F(row['certificateLower']) and lower/scans==F(row['certificateToScans'])
            fees=[]
            for g in gaps:
                v,w=direct(v,g);fees.append(w)
                stats['directCompletePeriodicPasses']+=1
            assert v==[0]*d and fees==list(map(int,row['periodicFees']))
            assert all(x==0 for x in fees[:index])
            assert F(sum(fees),d)==F(row['wholePeriodMoveDensity'])
            stats['wholeSourceHistories']+=1
            if k>1:stats['noncoprimeSourceHistories']+=1
        stats['exactWords']+=1
    audit=dict(scope='Twelve specified original full histories in finite all-target/all-gcd global-period profiles; not an all-N or all-input fee upper.',
               **stats,dataSha256=hashlib.sha256(file.read_bytes()).hexdigest())
    (root/'scratch-root-balanced-all-divisor-tent-profile-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(audit),flush=True)


if __name__=='__main__':main()
