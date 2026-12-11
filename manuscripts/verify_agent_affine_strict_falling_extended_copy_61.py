"""Broad strict-falling invariant and extended-copy audit."""
import json,random
from pathlib import Path
from verify_agent_affine_long_anchor_orbit_61 import fold
from verify_agent_affine_nested_anchor_search_61 import unimodal
from verify_agent_affine_extended_rising_copy_61 import falling,coregrad,subset,coredefect2

def main():
    rng=random.Random(2026101165);rows=[];count=0;changed=0;zeros=0
    for d in (4,8,16,32,64):
        local=0;minfoldfall=d
        for _ in range(5000):
            H=rng.randrange(max(1,d//4));rem=d-2*H
            P=2*rng.randrange(rem//2)+1;L=rem-P
            hp=[rng.randrange(1,100000) for _ in range(P//2)]
            hn=[rng.randrange(1,100000) for _ in range(L//2)]
            pos=hp+[rng.randrange(1,100000)]+hp[::-1]
            neg=hn+[rng.randrange(1,100000)]+hn[::-1]
            S=sum(pos);T=sum(neg)
            rp=[d*T*w for w in pos];rn=[-d*S*w for w in neg]
            edges=[0]*H+rp+[0]*H+rn;R=sum(rp)
            v=[-R//2];value=v[0]
            for edge in edges[:-1]:value+=edge;v.append(value)
            assert sum(v)==0 and unimodal(v)
            assert all(v[b]<v[a] for a,b in zip(falling(v),falling(v)[1:]))
            # Strict slope cap, with arbitrary broad inherited core slack.
            q=(max(-x for x in rn)+2)//2;q+=(1-q)%d
            out=fold(v,q);assert unimodal(out) and max(out)>min(out)
            f=falling(out)
            assert all(out[b]<out[a] for a,b in zip(f,f[1:])),(v,q,out,f)
            assert subset(coregrad(out),coregrad(v)),(v,q,out,coregrad(v),coregrad(out))
            qa=max(1,(max(out[(a+1)%d]-out[a] for a in range(d))+1)//2);qa+=(d-1-qa)%d
            anchored=fold(out,qa);assert unimodal(anchored) and max(anchored)>min(anchored)
            f2=falling(anchored)
            assert all(anchored[b]<anchored[a] for a,b in zip(f2,f2[1:])),(out,qa,anchored,f2)
            eta=max(0,max(out[a]-out[(a+1)%d] for a in range(d))-qa)
            assert 2*coredefect2(anchored,qa)<=max(coredefect2(out,2*qa+1),12*qa+d*eta)
            count+=1;local+=1;changed+=out!=v;minfoldfall=min(minfoldfall,len(f)-1,len(f2)-1)
        rows.append(dict(d=d,windows=local,minimum_output_strict_falling_length=minfoldfall));print(rows[-1],flush=True)
    audit=dict(seed=2026101165,generic_not_source_orbit=True,windows=count,
               nontrivial_positive_folds=changed,positive_extended_copy_checks=count,
               strict_falling_preservation_checks=2*count,extended_anchor_cone_checks=count,rows=rows)
    Path('scratch-agent-affine-strict-falling-extended-copy-audit-61.json').write_text(json.dumps(audit,indent=2))
    print(json.dumps(audit,indent=2))

if __name__=='__main__':main()
