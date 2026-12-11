"""Exact one-pass obstruction; not asserted to occur on the triangle orbit."""
import json
from pathlib import Path
from verify_agent_affine_coset_band_energy_61 import step
from verify_agent_affine_nested_anchor_search_61 import unimodal

def main():
    rows=[];d=16
    for H in (10,100,1000,1000000):
        pos=[1,H,H,H,H,H,1];neg=[2*H,1,1,1,H-4,1,1,1,2*H]
        R=16*sum(pos);base=[0]*d;value=-R//2;base[0]=value
        for a,w in enumerate(pos+[-x for x in neg]):value+=16*w;base[(a+1)%d]=value
        pi=[7-a if a<8 else a for a in range(d)];v=[base[a]+pi[a]-a for a in range(d)]
        p=32*H+1;q=p-32
        assert sum(v)==0 and unimodal(v) and all(v[a]+v[(7-a)%d]==0 for a in range(d))
        assert all(v[a]-v[(a+1)%d]<p for a in range(d))
        out,L,S,K=step(v,q)
        assert L==2 and S==48 and unimodal(out)
        falling=sum(v[(a+1)%d]<v[a] for a in range(d));falling_new=sum(out[(a+1)%d]<out[a] for a in range(d))
        R0=max(v)-min(v);R1=max(out)-min(out);slack0=p*falling-R0;slack1=q*falling_new-R1
        assert (falling,falling_new,R0,R1,slack0,slack1)==(9,11,80*H+18,80*H-10,208*H-9,272*H-331)
        assert sum(x*x for x in v)-sum(x*x for x in out)==96*q
        rows.append(dict(H=H,p=p,q=q,periodic_cost=L,span=S,range_before=R0,range_after=R1,
                         strict_falling_before=falling,strict_falling_after=falling_new,
                         slack_before=slack0,slack_after=slack1,
                         violates_generic_max_slack=slack1>max(slack0,2*q+d*(p-q))))
    Path('scratch-agent-unimodal-slack-growth-obstruction-audit-61.json').write_text(json.dumps(rows,indent=2))
    print(json.dumps(rows,indent=2))

if __name__=='__main__':main()
