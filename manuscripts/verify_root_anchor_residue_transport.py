"""Independent audit of §536 nondividing anchor transport."""
from fractions import Fraction as F
from itertools import permutations
from math import gcd
import json
from scratch_root_anchor_residue_transport import (
    anchor_transport_cap,anchor_transport_source,transport_frame_word_bound,
)
from scratch_root_nested_atom_rank_transport import atom_state


def rank_displacements(x,d):
    out=[0]*len(x)
    for r in range(min(d,len(x))):
        sites=list(range(r,len(x),d));rr={v:j for j,v in enumerate(sorted(x[i] for i in sites))}
        for j,i in enumerate(sites):out[i]=j-rr[x[i]]
    return out


def run(x,word):
    x=list(x);w=c=b=0
    for g in word:
        assert 1<=g<len(x)
        for i in range(g,len(x)):
            b+=1;key=x[i];j=i
            while j>=g:
                c+=1
                if x[j-g]<key:break
                x[j]=x[j-g];j-=g;w+=1
            x[j]=key
    return tuple(x),w,c,b


def le_sqrt(lhs,A,V):
    """Check lhs <= A+V+2 sqrt(A V), exactly over rationals."""
    z=lhs-A-V
    if z<=0:return True
    return z*z<=4*A*V


def main():
    out=dict(status='passed');inputs=pointwise=energychecks=discrepancy=0
    for n in range(1,8):
        for x in permutations(range(n)):
            for a in range(1,n+1):
                if any(x[i]>x[i+a] for i in range(n-a)):continue
                for d in range(1,n+1):
                    z=anchor_transport_cap(n,a,d);ed=F(atom_state(x,d)['energy'])
                    assert ed<=z['energy_upper'];inputs+=1;energychecks+=1
                    h=gcd(a,d);q=a//h;m=d//h;e=(q-1)*(m-1)
                    U=rank_displacements(x,h);u=rank_displacements(x,d)
                    assert all(abs(U[i]-m*u[i])<=e for i in range(n))
                    discrepancy+=n
                    A=F(atom_state(x,h)['energy']);V=F(h*n*e*e,2)
                    assert le_sqrt(F(m)*ed,A,V);pointwise+=1
    out.update(allSmallAnchorSortedInputs=inputs,exactEnergyUpperChecks=energychecks,
               rankResidueDiscrepancyChecks=discrepancy,pointwiseCases=pointwise)

    sources=histories=0
    for n in (1,2,7,12,25,48,91,160):
        for a,d in ((2,3),(3,4),(4,6),(5,8),(6,5),(8,12),(9,14)):
            z=anchor_transport_source(n,a,d)
            if z['status']=='UNKNOWN':continue
            x=z['input'];assert tuple(sorted(x))==tuple(range(n))
            assert all(x[i]<x[i+a] for i in range(n-a))
            ed=atom_state(x,d)['energy'];assert ed<=z['certificate']['energy_upper']
            sources+=1
            if d<n:
                y,w,c,b=run(x,(d,));assert c>=w and b==n-d;histories+=1
    out.update(ordinaryCentroidSources=sources,actualInsertionHistories=histories)

    words=strict=0
    for n in range(8,25):
        for word in ((n-1,1),(2,3,1),(3,5,2,1),(4,6,3,1),(5,2,7,1)):
            if any(g>=n for g in word):continue
            z=transport_frame_word_bound(n,word,max_size=100,max_passes=20,max_work=400000)
            assert z['status']!='UNKNOWN' and z['moves_upper']<=z['previous_upper']
            if z['moves_upper']<z['previous_upper']:strict+=1
            words+=1
    out.update(fixedWordTransportBounds=words,strictFiniteImprovements=strict)

    unknown=0
    for z in (anchor_transport_source(100,2,3,max_size=99),
              anchor_transport_source(100,2,3,max_work=1),
              transport_frame_word_bound(100,(80,40,1),max_size=20),
              transport_frame_word_bound(20,(19,18,17,1),max_work=1)):
        assert z['status']=='UNKNOWN';unknown+=1
    invalid=0
    for fn in (lambda:anchor_transport_cap(0,2,3),lambda:anchor_transport_source(10,0,2),
               lambda:transport_frame_word_bound(10,(10,1))):
        try:fn()
        except ValueError:invalid+=1
        else:raise AssertionError('invalid accepted')
    out.update(unknownBranches=unknown,invalidInputsRejected=invalid)
    with open('scratch-root-anchor-residue-transport-audit.json','w',encoding='utf8') as f:
        json.dump(out,f,ensure_ascii=False,indent=2)
    print(json.dumps(out,ensure_ascii=False))


if __name__=='__main__':main()
