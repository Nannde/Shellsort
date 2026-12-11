"""All-runner row restriction, conserved coarse charges and exact variance split."""
from fractions import Fraction
from pathlib import Path
import json
from scratch_root_oct28_rough_core_history_probe import source_displacements,requests
from scratch_root_oct28_rough_cutoff_transducer import execute


def value(i,R,rows):
    for q,phi,d in rows:
        i+=d+q*(R-1)-2*q*((pow(3*q,-1,R)*i+phi)%R)
    return i


def restrict(R,D,rows,c):
    child=[]
    for q,phi,d in rows:
        I=pow(3*q,-1,R)
        eta=(I*c+phi)%D
        raw=c+d+q*(D-1)-2*q*eta
        out=raw%D
        child.append((q,((I*c+phi-eta)//D)%(R//D),(raw-out)//D))
        c=out
    return child,c


def split(v,D):
    R=len(v);L=R//D
    means=[Fraction(sum(v[c::D]),L) for c in range(D)]
    coarse=L*sum(mu*mu for mu in means)
    centered=sum((v[i]-means[i%D])**2 for i in range(R))
    assert coarse+centered==sum(x*x for x in v)
    return means,coarse,centered


def main():
    counts=dict(signed_restrictions=0,coarse_originals=0,actual_prefix_passes=0,
                charge_conservation=0,variance_identities=0,child_fee_sums=0,
                orthogonal_increments=0)
    records=[]
    for m in range(2,8):
        R=1<<m
        for k in range(1,6):
            rows=[(3**b,0,0) for b in range(k-1,-1,-1)]
            initial=source_displacements(m,k)
            previous_means=[Fraction(0)]*R;previous_bank=0
            for level in range(1,m+1):
                means,bank,_=split(initial,1<<level)
                expanded=[means[i%(1<<level)] for i in range(R)]
                assert bank-previous_bank==sum((a-b)**2 for a,b in zip(expanded,previous_means))
                previous_means,previous_bank=expanded,bank
                counts['orthogonal_increments']+=1
            assert previous_bank==sum(x*x for x in initial)
            for s in range(1,m):
                D=1<<s;L=R//D;children=[];offsets=[]
                for c in range(D):
                    desc,e=restrict(R,D,rows,c)
                    w=[value(t,L,desc)-t for t in range(L)]
                    assert sum(w)==L*sum(d for q,phi,d in desc)
                    for t in range(-L,2*L):
                        assert value(D*t+c,R,rows)==D*value(t,L,desc)+e
                        counts['signed_restrictions']+=1
                    children.append(w);offsets.append(e)
                mu,coarse,centered=split(initial,D)
                assert mu==source_displacements(s,k)
                counts['coarse_originals']+=1
                cutoff=11*4**(s-1)*9**(k-1)
                parent=initial.copy();total=0
                for g,core in requests(2*max(map(abs,parent))+2,[1,5,11]):
                    if core*(g//core)**2<=cutoff:continue
                    if g%D:
                        assert g%(3**k)==0
                        out,fee=execute(parent,[g]);assert out==parent and fee==0
                    else:
                        parent,fee=execute(parent,[g]);childfee=0
                        for c in range(D):
                            children[c],e=execute(children[c],[g//D]);childfee+=e
                            for t in range(L):
                                assert D*t+c+parent[D*t+c]==D*(t+children[c][t])+offsets[c]
                        assert fee==childfee
                        counts['child_fee_sums']+=1
                    after,bank,internal=split(parent,D)
                    assert after==mu and bank==coarse
                    assert internal<=centered
                    centered=internal;total+=fee
                    counts['actual_prefix_passes']+=1
                    counts['charge_conservation']+=D
                    counts['variance_identities']+=1
                if m==6 and k==4:
                    records.append(dict(m=m,k=k,s=s,means=[int(x) for x in mu],
                                        conserved_coarse_energy=int(coarse),
                                        remaining_internal_energy=int(centered),prefix_moves=total))
    # Subtracting each runner charge silently destroys inter-runner order.
    v=[3,-3,3,-3]
    means,bank,internal=split(v,2)
    normalized=[v[i]-means[i%2] for i in range(4)]
    assert v[0]>1+v[1] and not normalized[0]>1+normalized[1]
    result=dict(status='PASS',counts=counts,examples=records,
                charge_erasure_counterexample=dict(displacements=v,means=list(map(int,means)),
                                                   erased=list(map(int,normalized))),
                scope='raw affine charge conservation and multi-runner exact splitting; no diagonal lower')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',counts=counts,example=records[-1])))


if __name__=='__main__':
    main()
