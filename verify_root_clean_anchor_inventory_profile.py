"""Independent extra-band support and uniform balanced inventory audit.

No profile/candidate/affine/frozen-verifier import. The bitmask method is
independent of the profile driver's closest-numerical-gap binary search.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import random


def construct(n,balanced):
    H=(n-1).bit_length()
    if balanced:
        K=H.bit_length()-1
        while K*(1<<K)>H:K-=1
        K=max(K,1);seed=345061
    else:K=(H+1).bit_length();seed=332061
    R=(H+K-1)//K;rng=random.Random(seed+n*1000003);gaps={1};base={1}
    for j in range(H):
        m=1<<(H-j)
        for q in [m,m-1]:
            if 0<q<n:gaps.add(q);base.add(q)
        if j%K:continue
        width=m//2;count=min(R,width)
        for t in range(count):
            q=rng.randrange(width+t*width//count,width+(t+1)*width//count)
            if q<n:gaps.add(q)
    return sorted(gaps,reverse=True),base,H,K,R


def inventory(n,word,base):
    occupied=0
    for g in set(word)-base:occupied|=1<<(g.bit_length()-1)
    out=[];a=1
    while 8*(1<<a)**2<=n:
        d=1<<a;upper=(n//(8*d)).bit_length()-1
        eligible=((1<<(upper+1))-1)^((1<<a)-1)
        forbidden=0
        for t in range(a+1):forbidden|=occupied>>t
        clean=eligible&~forbidden
        exponents=[b for b in range(a,upper+1) if clean>>b&1]
        out.append((a,d,exponents,d*len(exponents)))
        a+=1
    return out


def main():
    root=Path(__file__).resolve().parent
    path=root/'scratch-root-clean-anchor-inventory-profile.json'
    data=json.loads(path.read_text());profiles=anchors=arith=0;rows=[]
    for c in data:
        n=int(c['n']);balanced=c['name']=='balanced';word,base,H,K,R=construct(n,balanced)
        assert word==list(map(int,c['word'])) and H==c['H']
        computed=inventory(n,word,base)
        assert len(computed)==len(c['profiles'])
        for (a,d,exponents,weight),saved in zip(computed,c['profiles']):
            assert (a,str(d),exponents,len(exponents),str(weight))==(
                saved['a'],saved['d'],saved['cleanAnchorExponents'],saved['count'],saved['weightedInventory'])
            profiles+=1;anchors+=len(exponents)
            if balanced:
                assert len(exponents)<=((H+K-1)//K)*max(K-a-1,0)+int(a==1)
                assert weight<=2*len(word)
        chosen=max(c['profiles'],key=lambda x:int(x['weightedInventory']))
        assert (chosen['d'],chosen['count'],chosen['weightedInventory'])==(
            c['selectedD'],c['selectedCount'],c['selectedInventory'])
        scans=sum(n-q for q in word);lower=n*int(chosen['weightedInventory'])//8
        assert lower==int(c['sameInputMoveLower']) and F(lower,scans)==F(c['lowerToScans'])
        assert F(int(chosen['weightedInventory']),len(word))==F(c['inventoryToPasses'])
        row={k:c[k] for k in ['H','name','passes','selectedD','selectedCount','selectedInventory','inventoryToPasses']}
        rows.append(row);print(json.dumps(row),flush=True)
    for H in range(1,20001):
        K=H.bit_length()-1
        while K>=1 and K*(1<<K)>H:K-=1
        K=max(K,1);R=(H+K-1)//K;B=1<<K
        if H>=64:
            assert K>=4 and R>=B>=16 and H>=4*K
            b_min=(8*R-1).bit_length()
            assert b_min<=H//4
            Fbands=(H-b_min)//K
            assert Fbands>=F(H,2*K)
            Plower=(R-2)*Fbands
            assert Plower>=F(R*H,4*K)>=F(B*H,4*K)
            Ilowerprice_cap=F(B*((H+K-1)//K),4)+2
            assert Ilowerprice_cap<=2*Plower
        elif H>=5:
            assert R>=4
            if K<=2:assert 2<=2*H-2
            else:
                assert K==3 and 2*((H+2)//3)+2<=2*H-2
        for a in range(1,max(K,2)):
            if a<=K-2:
                assert (1<<a)*(K-a-1)<=F(B,4)
            arith+=1
    # Nonpower actual words, using each physical old-extra band mask.
    nonpower=0
    for H in [8,16,32,64,128,256,512,1024]:
        for n in [(1<<(H-1))+1,(1<<H)-1]:
            word,base,_,K,R=construct(n,True)
            for a,d,exponents,weight in inventory(n,word,base):
                assert weight<=2*len(word)
                assert len(exponents)<=((H+K-1)//K)*max(K-a-1,0)+int(a==1)
                nonpower+=1
    audit=dict(scope='Exact §346 lower inventory and uniform necessary-condition bound for balanced cell words; no actual cost upper.',
               savedSchedules=len(data),independentOccupiedBandProfiles=profiles,
               cleanAnchorCountCoordinates=anchors,allHArithmeticChecks=arith,
               nonpowerPeriodChecks=nonpower,rows=rows,
               uniformBalancedInventory='d*|C_d|<=2*P for all eligible d and all N',
               dataSHA256=hashlib.sha256(path.read_bytes()).hexdigest())
    (root/'scratch-root-clean-anchor-inventory-profile-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
