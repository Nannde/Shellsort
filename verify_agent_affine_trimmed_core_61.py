"""Exact trimmed-core contraction/copying and faithful correct-anchor diagnostics."""
from fractions import Fraction as F
import json
from pathlib import Path
import random
from verify_agent_affine_closed_cost_61 import cycles_fold
from verify_agent_affine_nested_anchor_search_61 import reflection_source,allowed,unimodal
from verify_agent_affine_coset_band_energy_61 import registered_r


def arm(v):
    d=len(v);hi=max(v);lo=min(v)
    if hi==lo:return []
    a=next(a for a in range(d) if v[a]==hi and v[(a+1)%d]<hi)
    out=[]
    while v[a]!=lo:
        delta=v[(a+1)%d]-v[a]
        assert delta<=0
        out.append(delta);a=(a+1)%d
    return out


def core(v,p):return sum(p+x for x in arm(v)[1:-1])


def sublist(old,new):
    return any(old[j:j+len(new)]==new for j in range(len(old)-len(new)+1))


def rank_periodic(real):
    d=len(real);y=[F(a)+real[a] for a in range(d)]
    lifts=[z//d for z in y];res=[z-d*k for z,k in zip(y,lifts)]
    if len(set(res))<d:return None
    pi=[0]*d
    for j,a in enumerate(sorted(range(d),key=lambda a:res[a])):pi[a]=j
    return [d*lifts[a]+pi[a]-sum(lifts)-a for a in range(d)]


def symmetric_weights(rng,n):
    first=[rng.randrange(1,901) for _ in range(n//2)]
    return first+[rng.randrange(1,901)]+first[::-1]


def reflected_window(rng,d,p):
    C=d//2-1;L=rng.choice(list(range(1,d,2)));P=d-L
    down=[F((p-4*d)*x,1009) for x in symmetric_weights(rng,L)]
    R=sum(down);weights=symmetric_weights(rng,P)
    up=[R*x/sum(weights) for x in weights]
    start=(C+d-L)//2;real=[None]*d;value=R/2
    real[start%d]=value
    for j,z in enumerate(down):
        value-=z;real[(start+j+1)%d]=value
    for j,z in enumerate(up[:-1]):
        value+=z;real[(start+L+j+1)%d]=value
    v=rank_periodic(real)
    if v is not None:
        assert sum(v)==0 and all(v[a]+v[(C-a)%d]==0 for a in range(d))
    return v


def block_defect(v,q):
    # Entire minimal rising arm, including both shoulders and all internal plateaus.
    grads=[-x for x in arm([-a for a in v])]
    w=0;maximum=0;defect=0
    for z in grads:
        w+=2*z-q
        defect=max(defect,maximum-w);maximum=max(maximum,w)
    return defect/(2*q)


def run(k,d,mode):
    v=reflection_source(1<<k,d);p=(1<<k)+1;previous_cap=None
    passes=bands=resets=0;maxslack=0.;maxcore=0.;maxblock=0.
    for exponent in range(k,7,-1):
        m=1<<exponent;r=registered_r(m)
        if r<8*d or m<4*r*d:break
        oldcore=core(v,p);oldgrad=arm(v)[1:-1]
        out=cycles_fold(v,m-1)
        assert sublist(oldgrad,arm(out)[1:-1])
        assert core(out,p)<=oldcore
        v=out;entry=core(v,p);entry_p=p;delta_max=0
        maxblock=max(maxblock,block_defect(v,m-1))
        for j in range(r-1,-1,-1):
            first,n=allowed(m,r,d,j)
            ix=n//2 if mode=='midpoint' else 0 if j%2 else n-1
            q=first+d*ix;delta=p-q;delta_max=max(delta_max,delta)
            old=core(v,p);L=len(arm(v));out=cycles_fold(v,q)
            assert core(out,q)<=max(old-delta,L*delta)
            assert all(out[a]+out[(d//2-1-a)%d]==0 for a in range(d)) and unimodal(out)
            ed=arm(out);S=sum(q+x for x in ed)
            assert S<core(out,q)+2*q
            maxslack=max(maxslack,S/q);maxcore=max(maxcore,core(out,q)/q)
            v=out;p=q;passes+=1
        cap=d*delta_max;drop=entry_p-p
        assert core(v,p)<=max(entry-drop,cap)
        if previous_cap is not None and previous_cap<=drop+cap:
            assert core(v,p)<=cap;resets+=1
        assert core(v,p)<=cap
        previous_cap=cap;bands+=1
    return dict(k=k,d=d,mode=mode,correct_anchor_bands=bands,positive_passes=passes,
                verified_band_resets=resets,maximum_whole_slack_over_q=maxslack,
                maximum_core_over_q=maxcore,maximum_anchor_all_block_defect_over_q=maxblock)


def main():
    rng=random.Random(202610118)
    counts=dict(generic_reflected_positive=0,generic_opposite_core_copy=0,
                independent_negative_block_checks=0)
    for d in [4,8,16,32]:
        for trial in range(2000):
            q=d*rng.randrange(16,128)+1
            delta=d*rng.randrange(1,max(2,q//d));p=q+delta
            if p>=2*q:continue
            v=reflected_window(rng,d,p)
            if v is None or not unimodal(v):continue
            if any(v[a]-v[(a+1)%d]>=p for a in range(d)):continue
            out=cycles_fold(v,q)
            assert core(out,q)<=max(core(v,p)-delta,len(arm(v))*delta)
            counts['generic_reflected_positive']+=1
            negq=q-2
            if all(v[(a+1)%d]-v[a]<=2*negq for a in range(d)):
                new=cycles_fold(v,negq)
                assert sublist(arm(v)[1:-1],arm(new)[1:-1])
                assert core(new,p)<=core(v,p)
                counts['generic_opposite_core_copy']+=1
    orbits=[run(k,d,mode) for k,d in [(128,16),(256,32)]
            for mode in ['midpoint','alternating']]
    result=dict(all_checks_passed=True,counts=counts,orbits=orbits,seed=202610118,
                scope='exact local core contraction and band reset; block floor is diagnostic only')
    Path('scratch-agent-affine-trimmed-core-audit-61.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':main()
