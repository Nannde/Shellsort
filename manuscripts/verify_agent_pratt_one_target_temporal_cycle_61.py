"""Finite exact checks for analytic one-target and temporal-cycle claims."""

from itertools import permutations
from math import log2
from verify_agent_pratt_primitive_affine_bands_61 import affine_band, least_power_above
from verify_agent_pratt_static_eligible_inventory_61 import pratt_word


def target(band,q):
    counts={}
    for u in band:
        counts[u%q]=counts.get(u%q,0)+1
    return sum(L//2 for L in counts.values())


def main():
    bands=0
    for h in pratt_word(256):
        if h==1:
            continue
        p=2 if h%2==0 else 3
        r=least_power_above(h,6//p)
        T=target(affine_band(h),r)
        assert 3*T>=h
        if p==2:
            assert 2*T==h
        bands+=1
    shells=0
    for B in (256,1024,4096,16384):
        X=B/(2*(1+4*log2(B)))
        selected=[]
        a=0
        while 2**a<=X:
            d=0
            while 2**a*3**(d+1)<=X:
                d+=1
            h=2**a*3**d
            assert X/3<h<=X
            assert max(affine_band(h))<B/2
            if h>1:
                p=2 if h%2==0 else 3
                r=least_power_above(h,6//p)
                assert r<B
                assert 3*target(affine_band(h),r)>=h
            selected.append(h)
            a+=1
        assert len(set(selected))==len(selected)
        shells+=1
    physical=[8,17,20,26,29,35,38,47]
    index={u:i for i,u in enumerate(physical)}
    edges=[[(index[v],index[v+q]) for v in physical if v+q in index]
           for q in (27,18,12,9)]
    maximum=forced=0
    for per in permutations(range(8)):
        x=list(per)
        costs=[]
        for ee in edges:
            c=0
            for i,j in ee:
                if x[i]>x[j]:
                    x[i],x[j]=x[j],x[i]
                    c+=1
            costs.append(c)
        maximum=max(maximum,sum(costs))
        assert costs!=[2,4,4,4]
        if costs[:3]==[2,4,4]:
            forced+=1
            assert costs[3]<=2
    witness=[5,7,2,3,6,4,0,1]
    costs=[]
    for ee in edges:
        c=0
        for i,j in ee:
            if witness[i]>witness[j]:
                witness[i],witness[j]=witness[j],witness[i]
                c+=1
        costs.append(c)
    assert costs==[2,4,4,2]
    assert maximum==12
    print(f'PASS: {bands} complete one-target bands, {shells} cutoff shells; '
          f'all 40320 h=8 inputs, {forced} full-three-stage prefixes, '
          f'conditional last cost <=2, witness {costs}, diagnostic maximum {maximum}')
    print('No full-band smooth-copy autonomy or aggregate cost fraction is assumed.')


if __name__=='__main__':
    main()
