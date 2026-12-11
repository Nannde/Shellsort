"""Independent deterministic word reconstruction and directed inventory.

No constructor, previous inventory driver or frozen verifier imported.
Exact arithmetic and nearest-old-price versus direct complete-old checks.
"""
from pathlib import Path
import json


def word(n):
    H=(n-1).bit_length();K=1
    while (K+1)*2**(K+1)<=H:K+=1
    R=(H+K-1)//K;B=2**K
    back={g for b in range(1,H+1) for g in [2**b,2**b-1] if g<n}
    gaps=set(back);cells=[]
    for j in range(0,H,K):
        M=2**(H-j);half=M//2;count=min(R,half)
        for t in range(count):
            lo=half+(t*half)//count;hi=half+((t+1)*half)//count
            # Independent quotient/remainder construction of residue1.
            z,r=divmod(lo-1,B);target=(z+(r!=0))*B+1
            g=target if target<hi else lo
            assert lo<=g<hi
            cells.append((M,lo,hi,g))
            if g<n:gaps.add(g)
    return sorted(gaps,reverse=True),back,H,K,R,B,cells


def profile(n,stats,direct=False):
    gaps,back,H,K,R,B,cells=word(n);extra=[g for g in gaps if g not in back]
    maxweight=0;profiles=[]
    for a in range(1,(H+1)//2):
        d=2**a;price=None;index=0;count=0
        for b in range(H-1,a-1,-1):
            m=2**b;q=m-1
            while index<len(extra) and extra[index]>q:
                g=extra[index];defect=(-g)%d
                if defect:
                    t=g//(2*defect)
                    price=t if price is None else min(price,t)
                index+=1
            if 8*d*m>n:continue
            admit=price is None or q<=price
            if direct:
                full=all(g>=2*q*((-g)%d) for g in extra if g>q)
                assert full==admit
                stats['independentCompletePrefixChecks']+=1
            if admit:count+=1
            stats['directedAnchorCoordinates']+=1
        if K>=2:
            assert count<=(R+1)*max(K-a,0)
            if d>=B:assert count==0
            assert 2*d*count<=B*(R+1)
        assert d*count<=3*len(gaps)
        profiles.append((a,count));maxweight=max(maxweight,d*count)
    # Check every fully legal band of sufficient size has an actual EXTRA.
    for M in sorted({row[0] for row in cells}):
        if M<=n and M//2>=B and K>=2:
            assert any(M//2<=g<M and g%B==1 for g in extra)
            stats['actualLegalGoodExtraBands']+=1
    stats['exactWords']+=1;stats['sampleCells']+=len(cells)
    return dict(N=str(n),H=H,K=K,R=R,B=B,passes=len(gaps),
                maximumDirectedInventory=str(maxweight),profiles=profiles,
                scope='Necessary directed inventory only; no actual all-input move upper.')


def main():
    root=Path(__file__).resolve().parent
    stats=dict(exactWords=0,sampleCells=0,directedAnchorCoordinates=0,
               independentCompletePrefixChecks=0,actualLegalGoodExtraBands=0,
               allScaleCountArithmeticChecks=0)
    rows=[]
    for n in range(2,513):profile(n,stats,True)
    for H in [12,16,24,32,64,128,256,512,1024]:
        rows.append(profile(1<<H,stats,H<=32))
        for n in [((1<<H)+(1<<(H-1)))//2,(1<<H)-1]:
            profile(n,stats,H<=32)
    for H in range(8,8193):
        K=1
        while (K+1)*2**(K+1)<=H:K+=1
        R=(H+K-1)//K;B=2**K
        for a in range(1,K):
            assert 2*(1<<a)*(K-a)<=B
        if H>=64:
            assert R>=B>=16 and 8*B*(R+1)<=17*R*B
        elif K==2:assert B*(R+1)/2<=H+4<=2*H-2
        elif K==3:assert B*(R+1)/2<=4*H/3+8<=2*H-2
        else:assert False
        stats['allScaleCountArithmeticChecks']+=1
    audit=dict(scope='Analytic all-N positive directed inventory repair, NOT actual-cost upper or final optimum.',
               **stats,largeProfiles=rows)
    (root/'scratch-root-residue-targeted-clean-inventory-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='largeProfiles'}),flush=True)


if __name__=='__main__':main()
