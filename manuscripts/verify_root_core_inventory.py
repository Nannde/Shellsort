"""Audit heterogeneous core inventories on one chronological matching word.

Independent set closure and membership; no solver or research checker import.
"""
from pathlib import Path
from math import prod
import json
import random


def smooth(n):
    result=set();a=1
    while a<n:
        b=a
        while b<n:result.add(b);b*=3
        a*=2
    return result


def factors(g):
    a=b=0
    while g%2==0:a+=1;g//=2
    while g%3==0:b+=1;g//=3
    return a,b,g


def member(g,A,B):
    # Unique coefficient of B in [0,A); no closure oracle reused.
    return B*((g*pow(B,-1,A))%A)<=g


def service(q):
    result=[]
    for s in smooth(q+1):
        a,b,_=factors(s);A=2**(a+1);B=3**(b+1)
        if not member(q,A,B) and member(2*q,A,B) and member(3*q,A,B):
            result.append(s)
    return set(result)


def word(n,cores,rng):
    allowed={q*d for q in cores for d in smooth(n) if q*d<n}
    held={0};out=[]
    while 1 not in held:
        ready=[g for g in sorted(allowed-held)
               if all(h>=n or h in held for h in (2*g,3*g))]
        assert ready
        g=rng.choice(ready);out.append(g)
        for i in range(g,n):
            if i-g in held:held.add(i)
    return out


def audit(n,w):
    P={h for h in smooth(n) if 18*h<n};support=set(w)
    small={g for g in support if 3*g<n}
    rough={g for g in small if factors(g)[2]>1}
    actual_smooth=len(P&support)
    service_sets={g:service(factors(g)[2]) for g in small}
    assigned={}
    for h in P:
        a,b,_=factors(h);A=2**(a+1);B=3**(b+1)
        g=next(g for g in w if not member(g,A,B))
        assert g in small and member(2*g,A,B) and member(3*g,A,B)
        u,v,q=factors(g);d=2**u*3**v
        assert h%d==0 and h//d in service_sets[g]
        assigned.setdefault(g,[]).append(h)
        if q==1:assert h==g
    for g,targets in assigned.items():assert len(targets)<=len(service_sets[g])
    missing=len(P)-actual_smooth
    assert missing<=sum(len(service_sets[g]) for g in rough)
    bits=sum(factors(g)[2].bit_length() for g in rough)
    assert missing<=2*bits
    t=len(rough);core_product=prod(factors(g)[2] for g in rough)
    assert ((2**t)*core_product)**2>=2**missing
    B=sum(n-g for g in w)
    weighted=sum((n-g)*len(service_sets[g]) for g in small)
    assert 3*weighted>=2*n*len(P)
    assert 2*n*(actual_smooth+t)<=3*B
    tails=[]
    for threshold in (5,11,25,100):
        low={g for g in rough if factors(g)[2]<=threshold};high=rough-low
        K0=max([1]+[len(service_sets[g]) for g in low])
        K1=max([1]+[len(service_sets[g]) for g in high])
        assert len(P)<=actual_smooth+K0*len(low)+K1*len(high)
        tails.append(dict(threshold=threshold,low=len(low),high=len(high),K0=K0,K1=K1))
    bands=[];L=1
    while 36*L<n:
        targets={h for h in smooth(2*L) if h>=L}
        window={g for g in support if L<=g<12*L}
        assert len(targets)==1+max(b for b in range(n.bit_length()) if 3**b<2*L)
        for h in targets:
            a,b,_=factors(h);A=2**(a+1);Bgen=3**(b+1)
            g=next(g for g in w if not member(g,A,Bgen))
            assert g in window and 3*g<n
        cap=sum(len(service(factors(g)[2])) for g in window)
        assert len(targets)<=cap
        bands.append(dict(L=L,targets=len(targets),window_gaps=len(window),capacity=cap))
        L*=16
    return dict(n=n,word=w,scans=B,targets=len(P),explicit_small_smooth=actual_smooth,
                rough_interior_count=t,missing_targets=missing,
                sum_core_bit_lengths=bits,core_product=str(core_product),
                weighted_service_scan_bill=weighted,tails=tails,bands=bands)


def epoch_audit(n,bases):
    held={0};stages=[];w=[];m=n//2;forced=set();records=[]
    for q in bases:
        stage=[]
        for g in sorted((q*s for s in smooth(n) if q*s<n),reverse=True):
            if g in held:continue
            assert all(h>=n or h in held for h in (2*g,3*g))
            for i in range(g,n):
                if i-g in held:held.add(i)
            stage.append(g)
        assert q>=n or q in held
        if q<m:
            mandatory={q*s for s in smooth(m+1) if q*s<m}
            assert mandatory<=set(stage) and not mandatory&forced
            assert all(2*g<n for g in mandatory)
            forced|=mandatory
            records.append(dict(previous=m,base=q,mandatory=sorted(mandatory)))
            m=q
        stages.append(stage);w+=stage
    assert m==1 and 1 in held
    scans=sum(n-g for g in w);bill=sum(n-g for g in forced)
    assert scans>=bill and 2*bill>=n*len(forced)
    return dict(n=n,bases=bases,stages=stages,records=records,scans=scans,
                mandatory_bill=bill,mandatory_count=len(forced))


def main():
    rng=random.Random(1111);rows=[]
    for n in (64,128,256,512,1024):
        for cores in ((1,),(1,5,11),(1,5,7,11,13,17,19,25,35,55)):
            for _ in range(3):rows.append(audit(n,word(n,cores,rng)))
    epochs=[]
    for n in (32,64,128,256,512,1024):
        for bases in ([5,1],[11,5,1],[n//3,7,11,2,1],
                      [n-1,n//2,5,17,3,1],[16,8,4,2,1]):
            epochs.append(epoch_audit(n,bases))
    out=dict(status='PASS',cases=len(rows),rows=rows,epoch_cases=epochs,
             scope='Chronological support/scan audit; not an actual move lower.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(status='PASS',cases=len(rows),target_assignments=sum(r['targets'] for r in rows),
                         epoch_cases=len(epochs))))


if __name__=='__main__':main()
