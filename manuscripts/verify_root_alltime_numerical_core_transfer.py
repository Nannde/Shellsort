"""Independent literal/binary/direct-periodic core-trace verification.

No affine kernel, candidate, discovery driver or registered verifier imported.
Analytic all-word theorem uses constant padding and threshold commutation.
"""
from math import gcd
from pathlib import Path
import json
import random


def direct(v,q):
    d=len(v);length=d//gcd(d,q);P=length*q
    out=[None]*d;W=0
    for root in range(gcd(d,q)):
        phases=[(root+j*q)%d for j in range(length)]
        keys=[v[r]+j*q for j,r in enumerate(phases)]
        for i in range(length):
            for j in range(i+1,length):W+=abs((keys[j]-keys[i])//P)
        residues=sorted(x%P for x in keys)
        assert len(set(residues))==length
        mass=sum(keys)-sum(residues)
        assert mass%P==0
        common,rotation=divmod(mass//P,length)
        ordered=residues[rotation:]+[x+P for x in residues[:rotation]]
        for j,r in enumerate(phases):out[r]=ordered[j]+common*P-j*q
    assert sum(out)==sum(v)
    assert len({(r+out[r])%d for r in range(d)})==d
    return out,W


def literal(a,q):
    b=a[:];w=c=0
    for i in range(q,len(a)):
        key=b[i];j=i
        while j>=q:
            c+=1
            if b[j-q]<=key:break
            b[j]=b[j-q];j-=q;w+=1
        b[j]=key
    return b,w,c


def binary_sorted(bits,q):
    out=bits[:]
    for r in range(min(q,len(bits))):
        indices=list(range(r,len(bits),q))
        lows=sum(bits[i] for i in indices)
        for j,i in enumerate(indices):out[i]=int(j<lows)
    return out


def inverse(v):
    d=len(v);u=[None]*d
    for r,x in enumerate(v):
        a=(r+x)%d
        assert u[a] is None
        u[a]=-x
    return u


def main():
    root=Path(__file__).resolve().parent;rng=random.Random(345202610141)
    histories=passes=central=threshold_coords=padding_coords=protected_pairs=0
    for d in [2,3,4,5,7,8,12,16]:
        for trial in range(24):
            # Arbitrary numerical-residue permutations plus arbitrary lifts.
            pi=list(range(d));rng.shuffle(pi)
            lifts=[rng.randrange(-5,6) for _ in range(d)]
            v=[pi[r]-r+d*lifts[r] for r in range(d)]
            # Sum need not vanish: canonical drift is retained, not silently
            # normalized. Every residue still represents a genuine Z bijection.
            V=max(map(abs,v))
            if V==0:continue
            n=4*V+2*d+3
            finite=[i+v[i%d] for i in range(n)]
            assert len(set(finite))==n
            word=[rng.randrange(1,n+5) for _ in range(25)]+[1,2,1]
            thresholds=sorted({V,V+1,n//2,n-V-1,n-V})
            binary={b:[int(x<b) for x in finite] for b in thresholds}
            for b in thresholds:
                for i in list(range(-2*V-d,0))+list(range(n,n+2*V+d)):
                    assert int(i+v[i%d]<b)==int(i<0)
                    padding_coords+=1
            for q in word:
                positions={value:i for i,value in enumerate(finite)}
                core=set(range(V,n-V))
                count=sum(finite[i]>finite[j] and finite[i] in core and finite[j] in core
                          for i in range(n) for j in range(i+q,n,q))
                finite,w,c=literal(finite,q)
                assert w>=count and c>=w
                protected_pairs+=count
                v,_=direct(v,q);u=inverse(v)
                positions={value:i for i,value in enumerate(finite)}
                for a in range(V,n-V):
                    assert positions[a]==a+u[a%d]
                    central+=1
                for b in thresholds:
                    binary[b]=binary_sorted(binary[b],q)
                    assert binary[b]==[int(x<b) for x in finite]
                    for i in range(n):
                        assert binary[b][i]==int(i+v[i%d]<b)
                        threshold_coords+=1
                    for i in [-2*V-d,-1,n,n+2*V+d]:
                        assert int(i+v[i%d]<b)==int(i<0)
                        padding_coords+=1
                passes+=1
            histories+=1
    # Finite-support infinite permutations: literal sorting on a much larger
    # padded interval is independent of the periodic representation entirely.
    support_histories=support_coords=0
    for _ in range(100):
        radius=rng.randrange(2,15);n=8*radius+1
        indices=list(range(-radius,2*radius));values=indices[:];rng.shuffle(values)
        permutation=dict(zip(indices,values))
        V=max(abs(permutation[i]-i) for i in indices)
        finite=[permutation.get(i,i) for i in range(n)]
        left=-10*n;right=11*n
        extended=[permutation.get(i,i) for i in range(left,right)]
        for q in [rng.randrange(1,n) for _ in range(20)]+[1]:
            finite,_,_=literal(finite,q)
            # Residue alignment for the extended interval must be global.
            for r in range(q):
                slots=[i for i in range(len(extended)) if (left+i)%q==r]
                vals=sorted(extended[i] for i in slots)
                for i,x in zip(slots,vals):extended[i]=x
            a={x:i for i,x in enumerate(finite)}
            b={x:left+i for i,x in enumerate(extended)}
            for key in range(V,n-V):
                assert a[key]==b[key]
                support_coords+=1
        support_histories+=1
    audit=dict(scope='All-word numerical-core theorem implementation checks; no finite whole-cost equality or upper.',
               independentPeriodicLiteralHistories=histories,actualCheckpoints=passes,
               centralOriginalKeyCoordinates=central,binaryThresholdCoordinates=threshold_coords,
               constantPaddingCoordinates=padding_coords,protectedActualInversionPairs=protected_pairs,
               finiteSupportInfiniteHistories=support_histories,finiteSupportCoreCoordinates=support_coords,
               proof='Thresholds V..N-V have identical constant padding; induction through the SAME whole word.')
    (root/'scratch-root-alltime-numerical-core-transfer-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(audit),flush=True)


if __name__=='__main__':main()
