"""Generic reflected cone search; no source-orbit inference is made."""
import json,random,time
from pathlib import Path
from verify_agent_affine_long_anchor_orbit_61 import fold

def extended_rising(v):
    d=len(v)
    if max(v)==min(v):return list(range(d))+[0]
    start=next(a for a in range(d) if v[a]==max(v) and v[(a+1)%d]<v[a])
    a=start
    while v[a]!=min(v):a=(a+1)%d
    path=[a]
    while path[-1]!=start:path.append((path[-1]+1)%d)
    return path

def defect2(v,normalization):
    running=best=0
    path=extended_rising(v)
    for a,b in zip(path,path[1:]):
        running=max(0,running+normalization-2*(v[b]-v[a]))
        best=max(best,running)
    return best

def main():
    rng=random.Random(2026101161);rows=[];worst=None;checked=0;fails=0
    for d in (16,32,64,128):
        maxnew=0;maxexcess=-1;localchecked=0
        for _ in range(30000):
            P=rng.randrange(d//6,d//2)*2+1
            if P>=d:continue
            L=d-P
            weights=[rng.randrange(1,100000) for _ in range(P//2)]
            pos=weights+[rng.randrange(1,100000)]+weights[::-1]
            S=sum(pos)
            if max(pos)*L>=2*S:continue
            rising=[d*L*w for w in pos];falling=[-d*S]*L
            R=sum(rising);v=[-R//2];value=v[0]
            for edge in (rising+falling)[:-1]:value+=edge;v.append(value)
            assert sum(v)==0 and all(v[a]+v[(P-a)%d]==0 for a in range(d))
            q=d*S-1;Q=2*q+1
            assert all(v[(a+1)%d]-v[a]<=2*q for a in range(d))
            old=defect2(v,Q)/(2*Q)
            out=fold(v,q);new=defect2(out,q)/(2*q)
            excess=new-max(old,1)
            maxnew=max(maxnew,new);maxexcess=max(maxexcess,excess)
            checked+=1;localchecked+=1
            if excess>0:
                fails+=1
                if worst is None or excess>worst['excess']:
                    worst=dict(d=d,P=P,L=L,q=q,Q=Q,v=v,out=out,old=old,new=new,excess=excess)
        rows.append(dict(d=d,checked=localchecked,maxnew=maxnew,maxexcess=maxexcess))
        print(rows[-1],flush=True)
    audit=dict(generic_not_source_orbit=True,seed=2026101161,checked=checked,
               failures_of_max_one_ceiling=fails,rows=rows,worst=worst)
    Path('scratch-agent-affine-block-ceiling-search-audit-61.json').write_text(json.dumps(audit,indent=2))
    print(json.dumps({k:v for k,v in audit.items() if k not in ('worst','rows')},indent=2))

if __name__=='__main__':main()
