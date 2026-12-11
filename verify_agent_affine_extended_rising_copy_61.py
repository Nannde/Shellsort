"""Plateau-aware exact extended-core copying and anchor cone audit."""
import json,random
from pathlib import Path
from verify_agent_affine_long_anchor_orbit_61 import fold
from verify_agent_affine_nested_anchor_search_61 import unimodal
from verify_agent_affine_block_ceiling_search_61 import extended_rising,defect2

def falling(v):
    d=len(v)
    if max(v)==min(v):return []
    start=next(a for a in range(d) if v[a]==max(v) and v[(a+1)%d]<v[a])
    path=[start]
    while v[path[-1]]!=min(v):path.append((path[-1]+1)%d)
    return path

def coregrad(v):
    path=extended_rising(v)[1:-1]
    return [v[b]-v[a] for a,b in zip(path,path[1:])]

def coredefect2(v,Q):
    running=best=0
    for edge in coregrad(v):running=max(0,running+Q-2*edge);best=max(best,running)
    return best

def subset(new,old):
    return not new or any(old[i:i+len(new)]==new for i in range(len(old)-len(new)+1))

def window(rng,d):
    H=rng.randrange(max(1,d//4));rem=d-2*H
    P=2*rng.randrange(rem//2)+1;L=rem-P
    weights=[rng.randrange(1,100000) for _ in range(P//2)]
    pos=weights+[rng.randrange(1,100000)]+weights[::-1];S=sum(pos)
    rp=[d*L*w for w in pos];rn=[-d*S]*L
    edges=[0]*H+rp+[0]*H+rn;R=sum(rp)
    v=[-R//2];value=v[0]
    for edge in edges[:-1]:value+=edge;v.append(value)
    C=2*H+P
    pi=list(range(d));allowed=set(range(H+1,H+P))|set(range(C+1,d))
    for a in range(d):
        b=(C-a)%d
        if a<b and a in allowed and b in allowed and rng.randrange(2):pi[a],pi[b]=pi[b],pi[a]
    v=[v[a]+pi[a]-a for a in range(d)]
    assert sum(v)==0 and unimodal(v) and all(v[a]+v[(C-a)%d]==0 for a in range(d))
    return v,H

def main():
    rng=random.Random(2026101164);rows=[];count=plateaus=nontrivial=0;anchorchecks=0
    for d in (8,16,32,64):
        local=0;maxplateau=0
        for _ in range(5000):
            v,H=window(rng,d);path=falling(v)
            p=max(v[a]-v[(a+1)%d] for a in range(d))+1;p+=(1-p)%d
            q=p-d*rng.randrange(1,4)
            if q<=0 or p>=2*q:continue
            phases=[q*j+v[a]-v[path[0]] for j,a in enumerate(path)]
            if len(path)>=4:
                assert max(phases[1:-1])-min(phases[1:-1])<q
            out=fold(v,q)
            assert unimodal(out)
            oldcore=coregrad(v);newcore=coregrad(out)
            assert subset(newcore,oldcore),(d,H,p,q,v,out,oldcore,newcore,phases)
            count+=1;local+=1;plateaus+=H>0;nontrivial+=out!=v;maxplateau=max(maxplateau,out.count(max(out)))
            # Anchor on the SAME resulting vector; no reinitialization.
            qa=max(1,(max(out[(a+1)%d]-out[a] for a in range(d))+1)//2);qa+=(d-1-qa)%d
            Q=2*qa+1;eta=max(0,max(out[a]-out[(a+1)%d] for a in range(d))-qa)
            anchored=fold(out,qa)
            oldD2=coredefect2(out,Q);newD2=coredefect2(anchored,qa)
            assert 2*newD2<=max(oldD2,12*qa+d*eta),(d,H,out,qa,anchored,oldD2,newD2,eta)
            anchorchecks+=1
        rows.append(dict(d=d,windows=local,maximum_post_positive_extremum_multiplicity=maxplateau))
        print(rows[-1],flush=True)
    audit=dict(seed=2026101164,generic_not_source_orbit=True,positive_copy_windows=count,
               input_plateau_windows=plateaus,nontrivial_positive_folds=nontrivial,
               subsequent_same_vector_anchor_cones=anchorchecks,rows=rows)
    Path('scratch-agent-affine-extended-rising-copy-audit-61.json').write_text(json.dumps(audit,indent=2))
    print(json.dumps(audit,indent=2))

if __name__=='__main__':main()
