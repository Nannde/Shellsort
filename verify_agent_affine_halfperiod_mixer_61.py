"""Exact same-source half-period collapse; no worst-case upper inference."""
import json,random
from pathlib import Path
from verify_agent_affine_nested_anchor_search_61 import reflection_source,allowed,unimodal
from verify_agent_affine_coset_band_energy_61 import step,registered_r

def run(k,d):
    M=1<<k;r=registered_r(M);v=reflection_source(M,d);C=d//2-1;q=M-d//2
    assert M>=16*r*d and q>C*C
    anchored,L,_,_=step(v,M-1);assert anchored==v and L==0
    out,Lmix,S,_=step(v,q)
    assert Lmix==(d//4)*(d//4+1)
    for a in range(d//2):
        t=2*a-C;sgn=1 if t>0 else -1;J=(abs(t)+1)//2
        diff=(-1)**J*(-sgn*q+C*t)
        assert out[a]==(-t+diff)//2
        assert out[a+d//2]==(-t-diff)//2
    assert 2*max(map(abs,out))<=M-1
    amplitude=max(map(abs,out));v=out;total=0;rng=random.Random(61)
    for j in range(r-1,-1,-1):
        first,count=allowed(M,r,d,j);g=first+d*rng.randrange(count)
        assert g<q
        v,L,S,K=step(v,g);assert K<=1 and L<=d;total+=L
    for g in (3*M//4,M//2):assert step(v,g)[1]==0
    assert total<=r*d
    return dict(k=k,d=d,r=r,mixer_periodic_cost=Lmix,regular_periodic_cost=total,
                regular_cost_over_rd=total/(r*d),post_mixer_amplitude_over_M=amplitude/M,
                post_mixer_unimodal=unimodal(out),source_specific_only=True,
                subperiod_d_over_two_mixer_inert=q%(d//2)==0)

def main():
    rows=[run(k,d) for k in (64,128) for d in (8,16,32,64,128)]
    Path('scratch-agent-affine-halfperiod-mixer-audit-61.json').write_text(json.dumps(rows,indent=2))
    print(json.dumps(rows,indent=2))

if __name__=='__main__':main()
