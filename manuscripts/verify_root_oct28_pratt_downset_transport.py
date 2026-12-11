"""Finite original-rank transport for arbitrary subsets/orders of axis strips."""
from pathlib import Path
from random import Random
from fractions import Fraction
import json


def cells(n):
    result=[]; a=0; x=1
    while x<n:
        b=0; y=x
        while y<n:
            result.append((y,a,b)); b+=1; y*=3
        a+=1; x*=2
    return result


def original(n,A,B):
    assert n>=256*2**A*3**B
    d=1
    while 16*(2*d)**2*3**B<=n*2**A:
        d*=2
    P=1
    while P*2**(A+1)<=d:
        P*=3
    p=3**B*P; g=d//2*3**B
    c=(p-1)*(d-1)//2
    inv=pow(p,-1,d)
    raw=[i+c-(p-1)*((i*inv)%d) for i in range(n)]
    x=[0]*n
    for rank,i in enumerate(sorted(range(n),key=raw.__getitem__)):
        x[i]=rank
    assert len(set(raw))==n
    assert sum(raw[:d])==d*(d-1)//2
    assert sorted(v%d for v in raw[:d])==list(range(d))
    assert all(x[i]==raw[i] for i in range(2*c,n-2*c))
    central_blocks=[i for i in range(0,n,d) if i>=2*c and i+d<=n-2*c]
    assert 2*len(central_blocks)*d>=n
    for start in central_blocks:
        assert sum(abs(x[i]-i) for i in range(start,start+d))==(p-1)*d*d//4
    F=sum(abs(x[i]-i) for i in range(n))
    assert 8*F>=n*(p-1)*d
    assert all(x[i]<x[i+d] for i in range(n-d))
    assert all(x[i]<x[i+p] for i in range(n-p))
    return x,dict(d=d,p=p,g=g,c=c,P=P,F=F,central=len(central_blocks)*d)


def run(x,g):
    w=c=0
    for i in range(g,len(x)):
        key=x[i]; j=i
        while j>=g:
            c+=1
            if x[j-g]<key:
                break
            x[j]=x[j-g]; j-=g; w+=1
        x[j]=key
    return w,c,max(0,len(x)-g)


def check(n,A,B,word,kind):
    allowed={g for g,a,b in cells(n) if a<=A or b<=B}
    assert 1 in word and set(word)<=allowed
    x,meta=original(n,A,B)
    F=meta['F']; W=C=S=travel=large=0
    for g in word:
        before=sum(abs(v-i) for i,v in enumerate(x))
        w,c,s=run(x,g)
        after=sum(abs(v-i) for i,v in enumerate(x))
        assert abs(before-after)<=2*g*w
        if g>meta['g']:
            assert w==0
            large+=1
        assert all(x[i]<x[i+meta['d']] for i in range(n-meta['d']))
        assert all(x[i]<x[i+meta['p']] for i in range(n-meta['p']))
        W+=w; C+=c; S+=s; travel+=2*g*w
    assert x==list(range(n))
    assert travel>=F and 2*meta['g']*W>=F
    assert 24*2**A*W>=n*meta['d']
    return dict(n=n,A=A,B=B,kind=kind,passes=len(word),moves=W,
                comparisons=C,scans=S,total_token_travel=travel,
                permanently_inert_large_passes=large,**meta)


def rectangle_check(n,d,p,word):
    assert n>=4*d*p and d&(d-1)==0
    c=(p-1)*(d-1)//2; inv=pow(p,-1,d)
    raw=[i+c-(p-1)*((i*inv)%d) for i in range(n)]
    x=[0]*n
    for rank,i in enumerate(sorted(range(n),key=raw.__getitem__)):
        x[i]=rank
    assert all(x[i]==raw[i] for i in range(2*c,n-2*c))
    F=sum(abs(v-i) for i,v in enumerate(x))
    assert 8*F>=n*(p-1)*d
    G=max(g for g in word if g%d and g%p)
    W=0; inert=0
    for g in word:
        w,_,_=run(x,g)
        if g%d==0 or g%p==0:
            assert w==0
            inert+=1
        else:
            assert g<=G
        W+=w
    assert x==list(range(n))
    assert 2*G*W>=F
    assert 24*G*W>=n*d*p
    return dict(n=n,d=d,p=p,G=G,F=F,moves=W,passes=len(word),inert=inert)


def cover_check(n,kept):
    corner=[(g,a,b) for g,a,b in cells(n) if a and b and 4*g<=n]
    assignments=[]
    ratio=Fraction(0)
    for product,u,v in corner:
        g,a,b=max((g,a,b) for g,a,b in kept if a<u and b<v)
        ratio=max(ratio,Fraction(product,g))
        assignments.append((g,u-a,v-b))
    capacity=sum(1 for g,a,b in cells(n*24)
                 if a and b and g<=ratio)
    small={g for g,_,_ in kept if 24*g<=n}
    loads={g:0 for g in small}
    for g,a,b in assignments:
        assert g in small and 2**a*3**b<=ratio
        loads[g]+=1
    assert all(v<=capacity for v in loads.values())
    assert len(corner)<=len(small)*capacity
    return dict(n=n,corners=len(corner),small_retained=len(small),
                ratio=str(ratio),capacity=capacity,max_load=max(loads.values(),default=0))


def main():
    rng=Random(281140); rows=[]
    for A,B in [(0,0),(1,0),(0,1),(1,1),(2,0),(0,2),(2,1)]:
        n=256*2**A*3**B+1
        full=[g for g,a,b in cells(n) if a<=A or b<=B]
        for mode in range(6):
            word=full[:] if mode<2 else [g for g in full if g==1 or rng.randrange(3)==0]
            if mode==0:
                word.sort(reverse=True)
            elif mode==1:
                word.sort() # final sorting may happen at the very first pass
            else:
                rng.shuffle(word)
                word += [rng.choice(word) for _ in range(4)]
            rows.append(check(n,A,B,word,'arbitrary_strip_subset'))
    downsets=0
    for n in [513,1025,2049,4097]:
        allcells=cells(n)
        for attempt in range(30):
            maxa=max(a for _,a,_ in allcells)
            maxb=max(b for _,_,b in allcells)
            # Union of downward rectangles, with both complete axes present.
            peaks=[(maxa,0),(0,maxb)]
            peaks += [(rng.randrange(1,maxa+1),rng.randrange(1,maxb+1))
                      for _ in range(rng.randrange(3))]
            kept=[(g,a,b) for g,a,b in allcells
                  if any(a<=u and b<=v for u,v in peaks)]
            keptset={g for g,_,_ in kept}
            for g,a,b in kept:
                assert all(2**u*3**v in keptset for u in range(a+1) for v in range(b+1))
            missing=sorted((g,a,b) for g,a,b in allcells
                           if a and b and g not in keptset)
            if not missing:
                continue
            gap,a,b=missing[0]
            if n<256*2**(a-1)*3**(b-1):
                continue
            word=list(keptset); rng.shuffle(word)
            word += [rng.choice(word) for _ in range(3)]
            row=check(n,a-1,b-1,word,'downset')
            row['missing_cell']=gap
            rows.append(row); downsets+=1
    rectangles=[]; covers=[]
    for n in [257,513,1025,2049]:
        available=cells(n)
        for trial in range(8):
            kept=[c for c in available if c[0]==1 or rng.randrange(3)==0]
            covers.append(cover_check(n,kept))
            word=[c[0] for c in kept]; rng.shuffle(word)
            word += [rng.choice(word) for _ in range(2)]
            eligible=[(2**u,3**v) for _,u,v in available
                      if u and v and 4*2**u*3**v<=n]
            for d,p in rng.sample(eligible,min(3,len(eligible))):
                rectangles.append(rectangle_check(n,d,p,word))
    result=dict(status='passed',complete_histories=len(rows),downset_histories=downsets,
                actual_passes=sum(r['passes'] for r in rows),
                permanently_inert_large_passes=sum(r['permanently_inert_large_passes'] for r in rows),
                exact_central_rank_checks=sum(r['central'] for r in rows),results=rows,
                rectangle_histories=len(rectangles),rectangle_passes=sum(r['passes'] for r in rectangles),
                rectangle_results=rectangles,cover_cases=len(covers),cover_results=covers)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items()
                      if k not in ['results','rectangle_results','cover_results']}))


if __name__=='__main__':
    main()
