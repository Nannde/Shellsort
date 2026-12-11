"""Actual next-row high-field conditioning after the proved WF fold."""
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('wf','scratch-agent-oct28-algebra-global-exact-low-wave-fold-check.py')
wf=importlib.util.module_from_spec(spec);spec.loader.exec_module(wf)


def run(B,M,m,R,r,c,stats):
    H=B**m;P=M*B**(m-2);beta=H//4
    v=wf.field(P,B,M,c,[beta]*(m-1));ids=[0]*P
    Hn=H//R;cn=c*pow((1<<r)-1-B,-1,Hn)%Hn
    ds=[];d=1
    while d<Hn:ds.append(d);d*=B
    inv=pow(c,-1,P);inverse_map=[c*u%P for u in range(P)]
    records=[]
    range_budget=0
    for j in reversed(range(len(ds))):
        cut=B**(j+1)
        lookup={}
        for i in range(P):
            u=inv*i%P
            residual=v[i]+beta*sum((u//(B**l))%M for l in range(min(j+1,m-1)))
            high=u//cut
            if high in lookup:assert lookup[high]==residual
            lookup[high]=residual
            stats['exact_old_high_factor_values']+=1
        g=Hn+cn*ds[j]%Hn
        records.append(dict(j=j,gap=g,high_states=len(lookup),
                            high_span=max(lookup.values())-min(lookup.values()),
                            centered_variance_numerator=sum((x*len(lookup)-sum(lookup.values()))**2 for x in lookup.values()),
                            low_beta=beta))
        v,ids,w=wf.fullpass(v,ids,g)
        if j<m-1:range_budget+=g*(M-1)
        nextcut=B**j
        after={}
        for i in range(P):
            u=inv*i%P
            residual=v[i]+beta*sum((u//(B**l))%M for l in range(min(j,m-1)))
            high=u//nextcut
            if high in after:assert after[high]==residual
            after[high]=residual
        actual_span=max(after.values())-min(after.values())
        assert actual_span<=records[-1]['high_span']+(g*(M-1) if j<m-1 else 0)
        assert actual_span<=range_budget
        stats['exact_residual_range_contractions']+=1
        records[-1]['moves_per_period']=w
        records[-1]['after_high_span']=actual_span
        records[-1]['range_budget']=range_budget
        stats['actual_next_row_passes']+=1
        stats['actual_next_row_moves_per_period']+=w
    stats['actual_periodic_histories']+=1
    return dict(B=B,M=M,m=m,R=R,c=c,period=P,records=records)


def main():
    stats=dict(actual_periodic_histories=0,actual_next_row_passes=0,
               actual_next_row_moves_per_period=0,exact_old_high_factor_values=0,
               exact_residual_range_contractions=0)
    records=[]
    for B,M,m,R,r in ((16,2,4,2,3),(32,4,4,4,4),(64,8,4,8,5)):
        for c in (1,17):records.append(run(B,M,m,R,r,c,stats))
    result=dict(scope='Actual WF postrow field and exact OLD-high factorization through next rotated row; no independence or fee theorem',counts=stats,records=records)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print(json.dumps(result))


if __name__=='__main__':main()
