"""Independent residue admission, literal finite histories and aligned family.

No constructor/kernel/frozen verifier imported. Uniform statements are proved
analytically; finite execution checks retain all original keys and connectors.
"""
from pathlib import Path
import json
import random


def backbone(n):
    H=(n-1).bit_length()
    return {g for b in range(1,H+1) for g in [1<<b,(1<<b)-1] if g<n}


def inventory(n,word,d,residue):
    extra=set(word)-backbone(n);out=[];m=d
    while 8*d*m<=n:
        if all(g>=2*(m-1)*((-g)%d) if residue else g>=2*d*m
               for g in extra if g>m-1):out.append(m)
        m*=2
    return sorted(out,reverse=True)


def aligned(n):
    H=(n-1).bit_length();K=1
    while (K+1)*(2**(K+1))<=H:K+=1
    R=(H+K-1)//K;d=2**max(1,H//4)
    word=backbone(n);cells=[]
    for j in range(0,H,K):
        M=2**(H-j);w=M//2;c=min(R,w)
        for t in range(c):
            low=w+(t*w)//c;high=w+((t+1)*w)//c
            # Integer quotient/remainder form, independent of driver's ceil.
            q,r=divmod(low,d);g=low if r==0 else (q+1)*d
            if g>=high:g=low
            assert low<=g<high
            cells.append((M,low,high,g))
            if g<n:word.add(g)
    return sorted(word,reverse=True),H,K,R,d,cells


def partners(v,q):
    d=len(v);cap=max(map(abs,v));output=[None]*d;fee=0
    for r in range(d):
        key=r+v[r];left=right=0
        for t in range(1,2*cap//q+1):
            j=r+t*q;h=r-t*q
            right+=int(j+v[j%d]<key)
            left+=int(h+v[h%d]>key)
        pos=r+q*(right-left);assert output[pos%d] is None
        output[pos%d]=key-pos;fee+=right
    assert len({(r+output[r])%d for r in range(d)})==d
    return output,fee


def insertion(a,q):
    out=a[:];w=c=0
    for i in range(q,len(out)):
        key=out[i];j=i
        while j>=q:
            c+=1
            if out[j-q]<key:break
            out[j]=out[j-q];j-=q;w+=1
        out[j]=key
    return out,w,c


def history(n,word,d,stats,name):
    chosen=inventory(n,word,d,True)
    assert set(inventory(n,word,d,False))<=set(chosen)
    if not chosen:return None
    slopes=[0]
    for m in reversed(chosen):slopes.insert(0,2*(m-1)-slopes[0])
    assert all(m-1<A<=2*(m-1) and A%2==0 for m,A in zip(chosen,slopes))
    A=slopes[0];v=[A*(2*r-(d-1))//2 for r in range(d)]
    Vbar=chosen[0]*d;assert max(map(abs,v))<=Vbar<=n//8
    finite=[i+v[i%d] for i in range(n)];initial=finite[:]
    assert len(set(finite))==n
    selected={m-1:t for t,m in enumerate(chosen)};W=C=0;fees=[]
    extra=set(word)-backbone(n)
    for q in word:
        if q in selected:
            t=selected[q];assert A==slopes[t]
        else:
            assert q-A*((-q)%d)>0
            if q in extra and A:
                stats['actualOldExtraAdmissionChecks']+=1
        v,infinite=partners(v,q)
        if q in selected:
            t=selected[q];A=slopes[t+1]
            assert infinite==d*(d-1)//2
            assert v==[A*(2*r-(d-1))//2 for r in range(d)]
            stats['directSelectedFolds']+=1
        else:assert infinite==0
        finite,w,c=insertion(finite,q);assert c>=w
        if q in selected:
            assert 8*w>=n*d
            fees.append(w)
        positions={key:i for i,key in enumerate(finite)}
        inv={((r+v[r])%d):-v[r] for r in range(d)}
        for key in range(Vbar,n-Vbar):
            assert positions[key]==key+inv[key%d]
            stats['centralOriginalKeyChecks']+=1
        W+=w;C+=c;stats['literalPasses']+=1
    assert A==0 and v==[0]*d and finite==sorted(initial)
    assert 8*W>=n*d*len(chosen)
    stats['literalWholeHistories']+=1
    stats['literalMoves']+=W;stats['literalComparisons']+=C
    return dict(name=name,N=n,d=d,selectedAnchors=chosen,selectedFiniteFees=fees,
                actualWholeMoves=W,actualWholeComparisons=C,
                guaranteedMoveLower=n*d*len(chosen)//8)


def main():
    root=Path(__file__).resolve().parent;rng=random.Random(34920261014)
    stats=dict(exactRampGapSortednessChecks=0,literalWholeHistories=0,
               literalPasses=0,literalMoves=0,literalComparisons=0,
               centralOriginalKeyChecks=0,directSelectedFolds=0,
               actualOldExtraAdmissionChecks=0,alignedHugeWordChecks=0,
               alignedCellChecks=0,allScaleIntegerRegimeChecks=0)
    for d in [2,4,8,16]:
        for A in range(2,34,2):
            v=[A*(2*r-(d-1))//2 for r in range(d)]
            assert len({(r+v[r])%d for r in range(d)})==d
            for g in range(1,2*A*d+1):
                actual=min(g+v[(r+g)%d]-v[r] for r in range(d))
                predicted=g-A*((-g)%d)
                assert actual==predicted and actual!=0
                assert (actual>0)==(g>=A*((-g)%d))
                stats['exactRampGapSortednessChecks']+=1
    rows=[]
    for n in [96,128,192,256,512,768,1024,2049]:
        for trial in range(4):
            word=backbone(n)
            extras=[q for q in range(2,n) if q not in word]
            if trial==1:word.update(q for q in extras if q%4==0)
            if trial==2:word.update(rng.sample(extras,min(10,len(extras))))
            if trial==3:word.update(q for q in extras if q%8==0 and q>=n//4)
            word=sorted(word,reverse=True)
            for d in [2,4,8]:
                r=history(n,word,d,stats,f'irregular-{trial}')
                if r:rows.append(r)
    for H in [14,16]:
        n=1<<H;word,h,k,R,d,cells=aligned(n)
        r=history(n,word,d,stats,'aligned-balanced')
        assert r;rows.append(r)
    huge=[]
    for H in [64,128,256,512,1024]:
        n=1<<H;word,h,K,R,d,cells=aligned(n)
        mmax=n//(8*d);c=(2*R-1).bit_length();mmin=d*(1<<c)
        selected=[];m=mmax
        while m>=mmin:selected.append(m);m//=2
        J=H-2*(H//4)-c-2
        assert len(selected)==J and J>=H//4
        assert len(word)<=2*H+R*R+1<=H*H
        old=[g for g in word if g>=mmin and g not in backbone(n)]
        assert all(g%d==0 for g in old)
        # Every coarse cell is checked, not just a chosen connector subset.
        for M,lo,hi,g in cells:
            if M>=2*mmin:
                assert hi-lo>=d and g%d==0
            stats['alignedCellChecks']+=1
        newcount=len(inventory(n,word,d,True))
        assert newcount>=J
        scans=sum(n-g for g in word)
        lower=n*d*J//8
        assert lower*64*H>=scans*(1<<(H//4))
        huge.append(dict(H=H,K=K,R=R,d=str(d),passes=len(word),
                         selectedJ=J,residueInventoryCount=newcount,
                         guaranteedMoveLower=str(lower),wholeScans=str(scans),
                         scope='Analytic common-source lower; full huge finite arrays not replayed.'))
        stats['alignedHugeWordChecks']+=1
    # The proof supplies all H; broad exact arithmetic checks guard ceilings.
    for H in range(64,8193):
        K=1
        while (K+1)*(1<<(K+1))<=H:K+=1
        R=(H+K-1)//K;c=(2*R-1).bit_length();a=H//4
        assert 2*R<=H and c<=H/8
        assert H-2*a-c-2>=H/4
        assert 2*H+R*R+1<=H*H
        stats['allScaleIntegerRegimeChecks']+=1
    audit=dict(scope='Analytic all-N residue-aware common-source lower and all-H aligned-cell BAD family; frozen fixed-seed candidate and unrestricted optimum not rejected.',
               **stats,finiteRows=rows,hugeRows=huge)
    (root/'scratch-root-residue-aware-anchor-lower-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k not in ['finiteRows','hugeRows']}),flush=True)


if __name__=='__main__':main()
