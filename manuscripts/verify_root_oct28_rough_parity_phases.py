"""Exact phase-bearing binary restriction, with actual even-prefix fees."""
from pathlib import Path
import json
from scratch_root_oct28_rough_core_history_probe import requests,source_displacements
from scratch_root_oct28_rough_cutoff_transducer import execute


def value(i,R,rows):
    z=i
    for q,phi,drift in rows:
        z+=drift+q*(R-1)-2*q*((pow(3*q,-1,R)*z+phi)%R)
    return z


def restrict(R,rows,c):
    small=[];parity=c
    for q,phi,drift in rows:
        inverse=pow(3*q,-1,R)
        eta=(parity+phi)%2
        output=(parity+drift+q*(R-1))%2
        newphi=((inverse*parity+phi-eta)//2)%(R//2)
        newdrift=(parity+drift+q-2*q*eta-output)//2
        small.append((q,newphi,newdrift))
        parity=output
    return small,parity


def main():
    counts=dict(signed_source_identities=0,charged_child_means=0,
                even_prefix_passes=0,evolved_raw_identities=0,inert_odd_passes=0)
    cases=[]
    for m in range(2,8):
        R=1<<m;smallR=R//2
        for k in range(1,7):
            rows=[(3**b,0,0) for b in range(k-1,-1,-1)]
            parent=source_displacements(m,k)
            children=[];outputs=[];descriptors=[]
            for c in [0,1]:
                childrows,out=restrict(R,rows,c)
                descriptors.append(childrows);outputs.append(out)
                for t in range(-R,2*R):
                    assert value(2*t+c,R,rows)==2*value(t,smallR,childrows)+out
                    counts['signed_source_identities']+=1
                rawchild=[value(t,smallR,childrows)-t for t in range(smallR)]
                charge=sum(d for q,p,d in childrows)
                assert sum(rawchild)==charge*smallR
                assert len({(t+rawchild[t])%smallR for t in range(smallR)})==smallR
                counts['charged_child_means']+=1
                children.append(rawchild)
            cutoff=11*9**(k-1)
            U=2*max(map(abs,parent))+2
            fees=[0,0];parentfee=0
            for g,core in requests(U,[1,5,11]):
                pi=core*(g//core)**2
                if pi<=cutoff:
                    continue
                if g%2:
                    assert g%(3**k)==0
                    out,fee=execute(parent,[g]);assert out==parent and fee==0
                    counts['inert_odd_passes']+=1
                else:
                    parent,fee=execute(parent,[g])
                    e=[]
                    for c in [0,1]:
                        children[c],f=execute(children[c],[g//2]);fees[c]+=f;e.append(f)
                    assert fee==sum(e);parentfee+=fee
                    for c in [0,1]:
                        for t in range(smallR):
                            assert 2*t+c+parent[(2*t+c)%R]==2*(t+children[c][t])+outputs[c]
                            counts['evolved_raw_identities']+=1
                    counts['even_prefix_passes']+=1
            assert parentfee==sum(fees)
            cases.append(dict(m=m,k=k,priority_cutoff=cutoff,child_rows=descriptors,
                              output_parities=outputs,parent_fee=parentfee,child_fees=fees))
    # A complete finite disproof of the naive translation-only child form.
    R=8;k=2;v=source_displacements(3,k);u=source_displacements(2,k)
    candidates=[]
    for shift in range(4):
        differences=[2*t+1+v[(2*t+1)%8]-2*(t+shift+u[(t+shift)%4]) for t in range(4)]
        assert len(set(differences))>1
        candidates.append(dict(shift=shift,differences=differences))
    result=dict(status='PASS',counts=counts,cases=cases,
                naive_child_counterexample=dict(m=3,k=2,runner=1,candidates=candidates),
                scope='phase-retaining exact binary restriction; no uniform total-move lower')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:result[key] for key in ['status','counts','naive_child_counterexample']}))


if __name__=='__main__':
    main()
