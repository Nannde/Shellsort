"""Independent prefix-fixed tent and protected finite target checks.

No constructor, kernel, prior discovery or frozen verifier imported.
Huge parameter scope uses analytic integer certificates, not giant arrays.
"""
from pathlib import Path
import json


def build(n):
    H=(n-1).bit_length();K=1
    while (K+1)*2**(K+1)<=H:K+=1
    R=(H+K-1)//K;B=2**K
    back={g for j in range(1,H+1) for g in [2**j,2**j-1] if g<n}
    gaps=set(back);cells=[]
    for j in range(0,H,K):
        M=2**(H-j);w=M//2;count=min(R,w)
        for t in range(count):
            lo=w+(t*w)//count;hi=w+((t+1)*w)//count
            z,rem=divmod(lo-1,B);target=(z+bool(rem))*B+1
            g=target if target<hi else lo
            if g<n:gaps.add(g)
            cells.append((j,lo,hi,g))
    return sorted(gaps,reverse=True),back,K,R,cells


def finite(a,q):
    b=a[:];W=C=0
    for i in range(q,len(b)):
        key=b[i];j=i
        while j>=q:
            C+=1
            if b[j-q]<key:break
            b[j]=b[j-q];j-=q;W+=1
        b[j]=key
    return b,W,C


def main():
    stats=dict(allScaleParameterChecks=0,explicitHugeWords=0,
               actualOldSampleResidueChecks=0,oldBackboneAdmissionChecks=0,
               exactTentDifferenceChecks=0,protectedPeriodicPairChecks=0,
               literalFiniteWholeHistories=0,literalFinitePasses=0,
               literalFiniteMoves=0,literalFiniteComparisons=0,
               centralCheckpointCoordinates=0)
    huge=[]
    for K in range(4,129):
        B=2**K;H=K*B;b=H//2-2*K
        # Big integer inequalities reduce exactly after N=4 B^4 d^2.
        assert b%K==0 and b>K and 2**(K+1)*(K+1)>H
        assert b-1>=K and 4*B**4>=24
        assert 24<=4*B**4 and 10<=2*B**4
        stats['allScaleParameterChecks']+=1
        if K>7:continue
        d=2**(b-1)
        n=2**H;m=2**b;q=m-1
        word,back,k,R,cells=build(n);assert k==K and R==B
        old=word[:word.index(q)]
        for g in old:
            if g in back:
                if g%d:assert g%d==d-1 and (g-1)//d>=3
                stats['oldBackboneAdmissionChecks']+=1
            else:
                assert g%d==1 and (g-1)//d>=B
                stats['actualOldSampleResidueChecks']+=1
        for j,lo,hi,g in cells:
            if j<H-b:
                assert lo%d==0 and hi-lo>=d and g==lo+1
        assert len(word)<=H*H
        huge.append(dict(K=K,H=H,b=b,R=R,periodBits=b-1,passes=len(word),
                         exactFiniteMoveLower=f'2^{H+b-5}',
                         scope='Infinite-family analytic finite input lower; huge arrays not materialized.'))
        stats['explicitHugeWords']+=1
    # Independent nonlinear tent geometry checks at many manageable periods.
    for B in [4,8,16,32,64]:
        for d in [8,16,32,64,128,256]:
            F=[min(3*r,B*(d-r)) for r in range(d)]
            for r in range(d):
                assert F[r]-F[(r-1)%d]<=3
                assert F[r]-F[(r+1)%d]<=B
                stats['exactTentDifferenceChecks']+=2
            q=2*d-1
            for r in range(d//2+1):
                for t in range(1,r+1):
                    assert d*(F[r]-F[r-t])-t*q==(d+1)*t>0
                    assert (d+1)*t<=d*d
                    stats['protectedPeriodicPairChecks']+=1
    # Entire literal words, independently built arbitrary-size real instances.
    # Smaller periods on real K3/R8 and K4/R16 words keep literal costs
    # manageable; their finite lengths are explicit restrictions, not N2^H.
    rows=[]
    for H,b in [(24,6),(64,8),(64,8)]:
        n=2**H;word,back,K,R,cells=build(n);B=2**K
        # Restrict source length for literal verification; preserve actual
        # whole gap word and raw keys of the chosen period/source.
        d=2**(b-1);q=2*d-1;F=[min(3*r,B*(d-r)) for r in range(d)]
        S=sum(F);v=[d*f-S for f in F];V=max(map(abs,v))
        old=word[:word.index(q)]
        assert all(g+v[(r+g)%d]-v[r]>0 for g in old for r in range(d))
        length=max((8+len(rows))*V+2*d+1,4096)
        # Keep only gaps legal at this smaller finite restriction; original
        # larger gaps are genuinely inert and their scan counts are zero.
        assert length<n or H<=16
        raw=[i+v[i%d] for i in range(length)];initial=raw[:]
        W=C=targetW=0;protected=0
        for g in word:
            before=raw;raw,w,c=finite(raw,g)
            if g in old:assert w==0 and raw==before
            if g==q:
                targetW=w
                # Independently count translated protected pairs, by explicit
                # integer intervals of physical sites AND numerical endpoints.
                Vbar=3*d*d
                ceildiv=lambda x,y:-((-x)//y)
                for r in range(d//2+1):
                    for t in range(1,r+1):
                        j=r+t*q;a=r+v[r];z=j+v[j%d]
                        assert a-z==(d+1)*t
                        lo=max(ceildiv(-r,d),ceildiv(-j,d),
                               ceildiv(2*Vbar-a,d),ceildiv(Vbar-z,d))
                        hi=min((length-1-r)//d,(length-1-j)//d,
                               (length-Vbar-1-a)//d,(length-Vbar-1-z)//d)
                        if hi>=lo:
                            protected+=hi-lo+1
                            assert before[r+lo*d]==a+lo*d
                            assert before[j+hi*d]==z+hi*d
                assert w>=protected
                # Direct original-key chain-rank relocation independently
                # checks protected output coordinates at the real target.
                positions={key:i for i,key in enumerate(raw)}
                inv=[None]*d
                for r in range(d):
                    a=r+v[r];left=right=0
                    for t in range(1,2*V//q+1):
                        j=r+t*q;h=r-t*q
                        right+=int(j+v[j%d]<a)
                        left+=int(h+v[h%d]>a)
                    inv[a%d]=q*(right-left)-v[r]
                for key in range(V,length-V):
                    assert positions[key]==key+inv[key%d]
                    stats['centralCheckpointCoordinates']+=1
            W+=w;C+=c;stats['literalFinitePasses']+=1
        assert raw==sorted(initial) and W>=targetW
        stats['literalFiniteWholeHistories']+=1
        stats['literalFiniteMoves']+=W;stats['literalFiniteComparisons']+=C
        rows.append(dict(H=H,b=b,finiteLength=length,d=d,V=V,
                         actualTargetMoves=targetW,protectedTargetPairs=protected,
                         actualWholeMoves=W,
                         actualWholeComparisons=C,
                         scope='Actual full word on smaller finite restriction; not the asymptotic parameter family.'))
    audit=dict(scope='Analytic infinite-subsequence SAME finite input rejection of section350 deterministic constructor only; fixed-seed balanced word and unrestricted optimum not excluded.',
               **stats,hugeRows=huge,finiteRows=rows)
    Path('scratch-root-residue-targeted-prefix-tent-rejection-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k not in ['hugeRows','finiteRows']}),flush=True)


if __name__=='__main__':main()
