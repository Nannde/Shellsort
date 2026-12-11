"""Independent affine-band, primitive-convolution, and family diagnostics."""

from math import gcd
from verify_agent_pratt_static_eligible_inventory_61 import birth, pratt_word


def least_power_above(h, base):
    r=1
    while r<=h:
        r*=base
    return r


def affine_band(h, prefer=2):
    if h==1:
        return {1}
    p=prefer if h%prefer==0 else 6//prefer
    assert h%p==0
    r=least_power_above(h,6//p)
    return {p*v+t*r for v in affine_band(h//p,prefer) for t in range(p)}


def edges_from_birth(B):
    word,_,H=birth(B)
    edges=[(u-q,u,q,H[u]) for q in word for u in range(q,B)
           if H[u] and H[u]==H[u-q] and q>H[u]]
    return H,edges


def main():
    bands={h:affine_band(h) for h in pratt_word(256)}
    maximum=max(max(a) for a in bands.values())+1
    H,_=edges_from_birth(maximum)
    recursions=gap_checks=cut_checks=0
    for h,band in bands.items():
        assert band==affine_band(h,3)
        assert len(band)==h
        assert len({v%h for v in band})==h
        assert {u for u in range(maximum) if H[u]==h}==band
        for p in (2,3):
            if h%p:
                continue
            r=least_power_above(h,6//p)
            smaller=affine_band(h//p)
            assert band=={p*v+t*r for v in smaller for t in range(p)}
            recursions+=1
            for q in pratt_word(max(band)+1):
                if q<=h or q%p:
                    continue
                old=sum(v+q in band for v in band)
                reduced=sum(v+q//p in smaller for v in smaller)
                assert old==p*reduced
                gap_checks+=1
                for X in (h+1,max(band)//2+1,max(band)+1):
                    lhs=sum(v+q in band and v+q<X for v in band)
                    rhs=sum(v+q//p in smaller and
                            p*(v+q//p)+t*r<X
                            for t in range(p) for v in smaller)
                    assert lhs==rhs
                    cut_checks+=1
    normalized_checks=0
    run_checks=0
    for h,band in bands.items():
        direct=sum(sum(v+q in band for v in band)
                   for q in pratt_word(max(band)+1) if q>h)
        A=B=0
        remainder=h
        while remainder%2==0:
            A+=1
            remainder//=2
        while remainder%3==0:
            B+=1
            remainder//=3
        assert remainder==1
        reduced=0
        for p,exponent,ell in ((2,A,3),(3,B,2)):
            for a in range(1,exponent+1):
                hh=p**a
                smaller=affine_band(hh)
                q=1
                while q<=max(smaller):
                    if q>hh:
                        reduced+=(h//hh)*sum(v+q in smaller for v in smaller)
                    q*=ell
        assert direct==reduced
        normalized_checks+=1
    for p,ell in ((2,3),(3,2)):
        h=p
        while h<256:
            band=affine_band(h)
            q0=least_power_above(h,ell)
            runs={}
            for v in band:
                runs.setdefault(v%q0,[]).append(v)
            contribution=0
            for run in runs.values():
                run.sort()
                assert run==list(range(run[0],run[-1]+1,q0))
                distance=1
                while distance<len(run):
                    contribution+=len(run)-distance
                    distance*=ell
            direct=0
            q=q0
            while q<=max(band):
                direct+=sum(v+q in band for v in band)
                q*=ell
            assert contribution==direct
            run_checks+=1
            h*=p
    H,all_edges=edges_from_birth(4096)
    primitive=[e for e in all_edges if gcd(e[0],e[1])==1]
    smooth=pratt_word(4096)
    def count(edges,X):
        return sum(u<X for _,u,_,_ in edges)
    for X in list(range(2,129))+[256,512,1024,2048,4096]:
        E=count(all_edges,X)
        P=count(primitive,X)
        assert E==sum(count(primitive,X/d) for d in smooth)
        assert P==E-count(all_edges,X/2)-count(all_edges,X/3)+count(all_edges,X/6)
    e=[0]*4096
    pp=[0]*4096
    for v,u,q,h in all_edges:
        e[u]+=1
        if gcd(u,v)==1:
            pp[u]+=1
            if u%2==0:
                assert q%2!=0
            if u%3==0:
                assert q%3!=0
            assert u%6!=0
    for n in range(1,4096):
        assert e[n]==sum(pp[n//d] for d in smooth if n%d==0)
        inv=e[n]-(e[n//2] if n%2==0 else 0)-(e[n//3] if n%3==0 else 0)
        inv+=(e[n//6] if n%6==0 else 0)
        assert pp[n]==inv
    family=0
    h=3
    while True:
        q=least_power_above(h,2)
        v=h+q
        u=h+2*q
        if u>=4096:
            break
        assert gcd(u,v)==gcd(u,6)==gcd(v,6)==1
        assert H[u]==H[v]==h and h<q<2*h and u<5*h
        family+=1
        h*=3
    print(f'PASS: {len(bands)} full affine bands, {recursions} recursions, '
          f'{gap_checks} full-gap and {cut_checks} cutoff checks; '
          f'{normalized_checks} normalized inventory checks; '
          f'{run_checks} pure-power run checks; '
          f'{len(all_edges)} eligible / {len(primitive)} primitive edges; '
          f'{family} primitive linear-birth family members')
    print('No finite-rate extrapolation and no actual total-cost claim.')


if __name__=='__main__':
    main()
