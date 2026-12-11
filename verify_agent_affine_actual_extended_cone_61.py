"""Faithful same-orbit extended-cone proof-interface diagnostics."""
import json,random,time
from pathlib import Path
from verify_agent_affine_long_anchor_orbit_61 import fold
from verify_agent_affine_nested_anchor_search_61 import reflection_source,allowed
from verify_agent_affine_coset_band_energy_61 import registered_r
from verify_agent_affine_extended_rising_copy_61 import falling,coregrad,subset,coredefect2

def strict(v):
    path=falling(v)
    return bool(path) and all(v[b]<v[a] for a,b in zip(path,path[1:]))

def run(k,d,seed):
    rng=random.Random(seed);v=reflection_source(1<<k,d);p=(1<<k)+1
    bands=[];passes=0;maxC=0;minL=d;oldQ=None;maxratio=0;start=time.time()
    for exponent in range(k,7,-1):
        m=1<<exponent;r=registered_r(m)
        if 8*d>r or m<4*r*d:break
        q=m-1
        if oldQ is not None:
            assert oldQ==2*q+1
            oldD2=coredefect2(v,oldQ);eta=max(0,p-q)
        anchored=fold(v,q)
        assert strict(anchored)
        newD2=coredefect2(anchored,q)
        if oldQ is not None:assert 2*newD2<=max(oldD2,12*q+d*eta)
        v=anchored;C=newD2/(2*q);maxC=max(maxC,C)
        L=len(falling(v))-1;minL=min(minL,L)
        # Exact range/core arm-floor interface, clearing half-units.
        assert (2*p+q)*L>=q*(d-2)-newD2
        maxratio=max(maxratio,p/q)
        band=dict(exponent=exponent,r=r,entry_falling_length=L,entry_extended_defect_over_q=C,
                  retained_positive_over_anchor=p/q)
        for j in range(r-1,-1,-1):
            first,count=allowed(m,r,d,j);g=first+d*rng.randrange(count)
            assert p<2*g
            oldcore=coregrad(v);D2=coredefect2(v,q)
            out=fold(v,g)
            assert strict(out)
            assert subset(coregrad(out),oldcore)
            assert coredefect2(out,q)<=D2
            v=out;p=g;passes+=1
        oldQ=q;bands.append(band)
    return dict(k=k,d=d,seed=seed,finite_diagnostic_only=True,exact_registered_r=True,
                every_negative_anchor=True,unchanged_state_between_bands=True,bands=bands,
                regular_passes=passes,maximum_extended_defect_over_anchor=maxC,
                minimum_entry_falling_length=minL,maximum_retained_positive_over_anchor=maxratio,
                elapsed_seconds=time.time()-start)

def main():
    rows=[]
    for k,d in ((128,16),(192,32),(512,64)):
        z=run(k,d,61);rows.append(z);print({a:b for a,b in z.items() if a!='bands'},flush=True)
    Path('scratch-agent-affine-actual-extended-cone-audit-61.json').write_text(json.dumps(rows,indent=2))

if __name__=='__main__':main()
