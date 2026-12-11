"""Omit arithmetically inert Gray passes; preserve every ordinary checkpoint.

The optional dyadic top avoids a potentially large B-power padding band.
All helper passes remain paid. No claim of an improved optimal order.
"""
import json
from collections import Counter
from random import Random
from fractions import Fraction
from verify_root_oct27_gray_wholeword_witnesses import gray


def bands(n,b,dyadic_top=True):
    assert b>=1
    C=1
    if dyadic_top:
        while C<n:C*=2
    else:
        while C<n:C*=1<<b
    while C>1:
        bi=min(b,C.bit_length()-1)
        H=C>>bi
        yield H,C,bi
        C=H


def gray_rank(g,C):
    bits=C.bit_length()-1
    x=int(f'{g:0{bits}b}'[::-1],2)
    answer=0
    while x:
        answer^=x
        x>>=1
    return answer


def retained(g,H):
    q,r=divmod(g,H)
    if r:
        return q==1 if r.bit_count()%2 else q&(q-1)==0
    odd=q//(q&-q)
    return odd in (1,3)


def helpers(g,C):
    if g==3*(g&-g) and 3*g<C:
        out=[]
        while g<C:
            out.append(g)
            g*=3
        return out[::-1]
    return [g]


def word(n,b,dyadic_top=True):
    answer=[]
    detail=[]
    for H,C,bi in bands(n,b,dyadic_top):
        B=1<<bi
        candidates={H*(1<<v) for v in range(bi)}
        candidates.update(3*H*(1<<v) for v in range(bi-1))
        for r in range(1,min(H,n-H)):
            quotients=[1] if r.bit_count()%2 else [1<<v for v in range(bi)]
            candidates.update(H*q+r for q in quotients if H*q+r<n)
        candidates=sorted((g for g in candidates if g<n),key=lambda g:gray_rank(g,C))
        local=[]
        for g in candidates:
            local.extend(h for h in helpers(g,C) if h<n)
        L=0
        p=1
        while p<B:
            p*=3
            L+=1
        # Twice a convenient uniform per-band bound, including H=1.
        bound2=H*(bi+1)+2*bi+2*(bi+1)*L
        assert 2*len(local)<=bound2
        detail.append(dict(H=H,C=C,bits=bi,passes=len(local),bound2=bound2))
        answer.extend(local)
    L=(n-1).bit_length()
    if dyadic_top and 1<=b<=L:
        upper=Fraction(b+1,2)*(Fraction(1<<L,(1<<b)-1)+1)+(b+2)*L
        assert len(answer)<=upper
    return answer,detail


def literal(a,g):
    moves=comparisons=0
    for i in range(g,len(a)):
        j=i
        while j>=g:
            comparisons+=1
            if a[j-g]<=a[j]:break
            a[j-g],a[j]=a[j],a[j-g]
            moves+=1
            j-=g
    return moves,comparisons


def check(source,b,dyadic_top):
    n=len(source)
    a=source[:]
    reduced=source[:]
    compiled=[]
    counts=Counter()
    for H,C,bi in bands(n,b,dyadic_top):
        for g in gray(C):
            if not H<=g<min(C,n):continue
            keep=retained(g,H)
            for h in helpers(g,C):
                if h>=n:continue
                assert all(a[i]<a[i+step] for step in (2*h,3*h)
                           for i in range(max(0,n-step)))
                w,c=literal(a,h)
                counts['full_passes']+=1
                counts['full_comparisons']+=c
                counts['full_scans']+=n-h
                counts['moves']+=w
                if keep:
                    compiled.append(h)
                    ww,cc=literal(reduced,h)
                    assert ww==w and cc==c
                    counts['retained_passes']+=1
                    counts['retained_comparisons']+=cc
                    counts['retained_scans']+=n-h
                else:
                    assert w==0
                    counts['omitted_zero_passes']+=1
            assert reduced==a
            counts['equal_checkpoints']+=1
    expected,details=word(n,b,dyadic_top)
    assert compiled==expected
    assert reduced==list(range(n))
    assert counts['full_comparisons']-counts['retained_comparisons']==counts['full_scans']-counts['retained_scans']
    assert 2*counts['moves']<=n*len(compiled)
    assert counts['retained_comparisons']<=counts['moves']+counts['retained_scans']
    return dict(n=n,bits=b,dyadic_top=dyadic_top,**counts,details=details)


if __name__=='__main__':
    rng=Random(271028)
    results=[]
    for n in (7,16,25,32,65,128):
        for b in (1,2,3,4,6):
            for dyadic_top in (False,True):
                a=list(range(n))
                rng.shuffle(a)
                results.append(check(a,b,dyadic_top))
    # Inspect every original color arithmetically, independently of inputs.
    arithmetic=0
    for exponent in range(1,10):
        C=1<<exponent
        for bi in range(1,min(exponent,6)+1):
            H=C>>bi
            reachable=[False]*C
            reachable[0]=True
            for g in gray(C):
                if g<H:continue
                if not retained(g,H):assert reachable[g]
                reachable[g]=True
                for t in range(g,C):
                    if reachable[t-g]:reachable[t]=True
                arithmetic+=1
    out=dict(histories=len(results),arithmetic_gap_checks=arithmetic,results=results,
             scope='exact checkpoint-preserving compiler and all-n pass bounds; no optimal-order improvement')
    with open('scratch-root-oct27-gray-residue-record-compiler-audit.json','w',encoding='utf-8') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(dict(histories=len(results),arithmetic_gap_checks=arithmetic,
        omitted=sum(r.get('omitted_zero_passes',0) for r in results),
        checkpoints=sum(r['equal_checkpoints'] for r in results),
        examples=[{k:v for k,v in r.items() if k!='details'} for r in results
                  if r['n']==128 and r['bits'] in (3,6) and r['dyadic_top']])))
