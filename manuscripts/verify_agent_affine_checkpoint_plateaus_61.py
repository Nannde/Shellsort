"""Checkpoint plateau and rising-block diagnostics, with every actual anchor."""
import json,random
from pathlib import Path
from collections import Counter
from verify_agent_affine_long_anchor_orbit_61 import fold
from verify_agent_affine_nested_anchor_search_61 import reflection_source,allowed
from verify_agent_affine_coset_band_energy_61 import registered_r

def rising_path(v):
    d=len(v)
    start=next(a for a in range(d) if v[a]==min(v) and v[(a+1)%d]>v[a])
    path=[start]
    while v[path[-1]]!=max(v):path.append((path[-1]+1)%d)
    return path

def falling_path(v):
    d=len(v)
    start=next(a for a in range(d) if v[a]==max(v) and v[(a+1)%d]<v[a])
    path=[start]
    while v[path[-1]]!=min(v):path.append((path[-1]+1)%d)
    return path

def defect_twice(v,q):
    path=rising_path(v);running=best=0
    for a,b in zip(path,path[1:]):
        running=max(0,running+q-2*(v[b]-v[a]));best=max(best,running)
    return best

def run(k,d,seed):
    rng=random.Random(seed);v=reflection_source(1<<k,d);bands=[];midplateaus=0;maxplateau=1
    previous_positive=(1<<k)+1;max_defect=0;max_core_ratio=0;core_violations=anchor_core_violations=0
    for exponent in range(k,7,-1):
        m=1<<exponent;r=registered_r(m)
        if 8*d>r or m<4*r*d:break
        path=falling_path(v)
        oldcore=0 if len(path)<=3 else previous_positive*(len(path)-3)-v[path[1]]+v[path[-2]]
        v=fold(v,m-1);path=falling_path(v)
        newcore=0 if len(path)<=3 else previous_positive*(len(path)-3)-v[path[1]]+v[path[-2]]
        anchor_core_violations+=newcore>oldcore
        plateau_anchor=v.count(max(v));D=defect_twice(v,m-1)/(2*(m-1));max_defect=max(max_defect,D)
        maximum_delta=0
        for j in range(r-1,-1,-1):
            first,count=allowed(m,r,d,j);q=first+d*rng.randrange(count)
            maximum_delta=max(maximum_delta,previous_positive-q);v=fold(v,q);previous_positive=q
            size=v.count(max(v));maxplateau=max(maxplateau,size);midplateaus+=size>1
            path=falling_path(v)
            core=0 if len(path)<=3 else q*(len(path)-3)-v[path[1]]+v[path[-2]]
            max_core_ratio=max(max_core_ratio,core/(d*maximum_delta));core_violations+=core>d*maximum_delta
        P=len(rising_path(v))-1;L=len(falling_path(v))-1;R=max(v)-min(v);qnext=m//2-1
        bands.append(dict(exponent=exponent,r=r,anchor_extremum_multiplicity=plateau_anchor,
                          anchor_rising_block_defect_over_q=D,end_extremum_multiplicity=v.count(max(v)),
                          end_positive_edgespan=P,end_negative_edgespan=L,
                          next_anchor_endpoint_deficit=P-R/qnext))
    assert core_violations==anchor_core_violations==0
    return dict(k=k,d=d,seed=seed,finite_diagnostic_only=True,bands=bands,
                intermediate_extrema_plateau_stages=midplateaus,maximum_intermediate_extrema_multiplicity=maxplateau,
                maximum_anchor_rising_block_defect_over_q=max_defect,maximum_core_slack_over_d_maxdelta=max_core_ratio,
                regular_core_cap_violations=core_violations,anchor_core_copy_violations=anchor_core_violations)

def main():
    rows=[run(128,16,61),run(192,32,61),run(512,64,61)]
    Path('scratch-agent-affine-checkpoint-plateaus-audit-61.json').write_text(json.dumps(rows,indent=2))
    print(json.dumps([{k:v for k,v in z.items() if k!='bands'} for z in rows],indent=2))
    print('Checkpoint maxima:',[(z['d'],max(b['anchor_extremum_multiplicity'] for b in z['bands']),
                                  max(b['end_extremum_multiplicity'] for b in z['bands'])) for z in rows])

if __name__=='__main__':main()
