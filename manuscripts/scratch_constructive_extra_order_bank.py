"""Paid nonmatching first-q pass followed by exact same-core band macros."""
from pathlib import Path
import json


def close(S,g,n):
    mask=(1<<n)-1
    while g<n:S=(S|S<<g)&mask;g*=2
    return S


def smooth(n):
    out=set();a=1
    while a<n:
        b=a
        while b<n:out.add(b);b*=3
        a*=2
    return out


def build(n,q,include_companions=True):
    S=close(1,q,n);word=[q];phases=[]
    k=0
    while 3*4**(k+1)+1<=n:k+=1
    targets=[4**j*3**(k-j)-3**k for j in range(2,k+1)] if include_companions else []
    targets.append(1);sm=smooth(n);mask=(1<<n)-1
    for target in targets:
        start=len(word);old=S
        # Every potential multiplier is present; current held checks omit
        # those beyond the actual subgroup Apéry threshold automatically.
        candidates=sorted((target*s for s in sm if target*s<n),key=lambda x:(-(x//target).bit_length(),x))
        for h in candidates:
            if S>>h&1:continue
            assert all(p>=n or S>>p&1 for p in(2*h,3*h))
            word.append(h);S=(S|S<<h)&mask
        assert S==close(old,target,n)
        phases.append(dict(target=target,word=word[start:],scans=sum(n-h for h in word[start:])))
    assert S==mask
    a,r=divmod(n,q);Iq=r*a*(a+1)//2+(q-r)*a*(a-1)//2
    B0=n-q;Brest=sum(n-h for h in word[1:])
    return dict(n=n,q=q,k=k,word=word,phases=phases,first_pass_max_moves=Iq,
                scans=B0+Brest,twice_comparison_upper=2*Iq+3*Brest,
                total_upper=2*Iq+B0+3*Brest,
                include_companions=include_companions)


def adjacent_build(n,a,q):
    """Three real direct passes, then genuinely matching target macros."""
    assert 2<=a<n and 1<=q<n
    S=1;direct=[a,a+1,q];prefix_bound=0;phases=[]
    for h in direct:
        if h>=n:continue
        holes=[t for t in range(h,n,h) if not S>>t&1]
        Wupper=sum(n-t for t in holes)
        aa,rr=divmod(n,h);pair=rr*aa*(aa+1)//2+(h-rr)*aa*(aa-1)//2
        Cupper=min(pair,Wupper+n-h)
        phases.append(dict(gap=h,move_upper=Wupper,comparison_upper=Cupper,scans=n-h))
        prefix_bound+=Cupper;S=close(S,h,n)
    word=list(direct);k=0
    while 3*4**(k+1)+1<=n:k+=1
    targets=[4**j*3**(k-j)-3**k for j in range(2,k+1)]+[1]
    for target in targets:
        for h in sorted((target*s for s in smooth(n) if target*s<n),key=lambda h:(-(h//target).bit_length(),h)):
            if S>>h&1:continue
            assert all(p>=n or S>>p&1 for p in(2*h,3*h))
            word.append(h);S=close(S,h,n)
    Bsuffix=sum(n-h for h in word[3:]);assert S==(1<<n)-1
    return dict(n=n,a=a,q=q,word=word,direct_phases=phases,
                twice_comparison_upper=2*prefix_bound+3*Bsuffix,
                scans=sum(max(0,n-h) for h in word),suffix_scans=Bsuffix)


if __name__=='__main__':
    rows=[]
    for n in(49,193,769):
        for include in(True,False):
            candidates=[build(n,q,include) for q in range(2,n)]
            best=min(candidates,key=lambda r:r['twice_comparison_upper'])
            pratt_B=sum(n-h for h in smooth(n))
            rows.append(dict(best=best,pratt_twice_comparison_upper=3*pratt_B,
                             summary=[{k:v for k,v in r.items() if k not in('word','phases')} for r in candidates]))
            print(dict(n=n,companions=include,q=best['q'],twice_C_upper=best['twice_comparison_upper'],
                       pratt=3*pratt_B,passes=len(best['word'])),flush=True)
            rough=[r for r in candidates if r['q'] not in smooth(n)]
            if rough:
                rb=min(rough,key=lambda r:r['twice_comparison_upper'])
                rows[-1]['best_nonsmooth']=rb
                print(dict(n=n,companions=include,best_nonsmooth_q=rb['q'],twice_C_upper=rb['twice_comparison_upper']),flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
