"""Fresh exact carry moments, positive-path bounds and prefix envelopes for DM."""
from fractions import Fraction
from random import Random
from collections import Counter
from heapq import heappush,heappop
from pathlib import Path
import json


def radices(H,B):
    result=[]; d=1
    while d<H: result.append(min(B,H//d)); d*=B
    return result


def digits(u,H,B):
    return [(u//B**j)%b for j,b in enumerate(radices(H,B))]


def digit_sum(u,H,B): return sum(digits(u%H,H,B))


def support(u,H,B): return sum(x>0 for x in digits(u%H,H,B))


def carries(u,v,H,B):
    carry=0; total=0
    for first,second,b in zip(digits(u,H,B),digits(v,H,B),radices(H,B)):
        carry=(first+second+carry)//b
        assert carry in [0,1]
        total+=carry
    return total


def actual_prefix(H,B,R,depth,c_top):
    anchors=[H*R**k for k in range(depth,-1,-1)]
    units=[c_top%anchors[0]]
    for anchor in anchors[1:]:
        units.append(units[-1]*pow(2*R+3-B,-1,anchor)%anchor)
    old=[]
    for dep,(anchor,c) in enumerate(zip(anchors[:-1],units[:-1])):
        k=depth-dep; old.append((anchor,k,'anchor'))
        d=1
        while d<anchor:
            old.append((anchor+(c*d)%anchor,k,'offset')); d*=B
    return old,units[-1]


def lower_envelope(v,gaps):
    H=len(v); y=list(v); queue=[(value,i) for i,value in enumerate(y)]
    from heapq import heapify
    heapify(queue)
    while queue:
        value,at=heappop(queue)
        if value!=y[at]: continue
        for g in gaps:
            source=(at-g)%H; candidate=value+g
            if candidate<y[source]: y[source]=candidate; heappush(queue,(candidate,source))
    assert all(y[i]<=v[i] for i in range(H))
    assert all(y[i]<=g+y[(i+g)%H] for i in range(H) for g in gaps)
    return y


def main():
    rng=Random(281032); totals=Counter(); envelope_rows=[]
    for H,B in [(16,4),(64,4),(256,4),(32,8),(64,8),(128,8),(256,16)]:
        bs=radices(H,B); full=bs[-1]==B
        for beta in range(H):
            w=support(beta,H,B)
            for z in [2,3]:
                if z>=B: continue
                moment=Fraction(sum(z**carries(u,beta,H,B) for u in range(H)),H)
                bound=Fraction(z*(B-1),B-z)**w
                if not full: bound*=z
                assert moment<=bound
                totals['exact_carry_moments']+=1
            for u in range(H):
                C=carries(u,beta,H,B)
                loss=digit_sum(u,H,B)-digit_sum(u+beta,H,B)
                assert loss<=B*C
                totals['carry_loss_checks']+=1
        for _ in range(3000):
            u=rng.randrange(4*H); v=rng.randrange(4*H)
            assert support(u+v,H,B)<=support(u,H,B)+support(v,H,B)
            assert digit_sum(u+v,H,B)<=digit_sum(u,H,B)+digit_sum(v,H,B)
            totals['mixed_digit_subadditivity']+=1
    for H,B,R,depth,c_top in [(512,8,2,2,1),(4096,8,2,3,3),(4096,16,2,3,1),(65536,16,2,3,1)]:
        old,c=actual_prefix(H,B,R,depth,c_top); a=Fraction(R*H,B); inv=pow(c,-1,H)
        v=[int(a)*digit_sum(inv*i,H,B) for i in range(H)]
        allgaps=[H]+[g for g,k,kind in old]
        badgaps=[g for g,k,kind in old if k%2==0 and kind=='offset' and g%H]
        for g,k,kind in old:
            if k%2 or not g%H:
                assert all(v[i]<=g+v[(i+g)%H] for i in range(H))
                totals['held_generator_phase_checks']+=H
        y=lower_envelope(v,allgaps); reduced=lower_envelope(v,badgaps)
        assert y==reduced
        mass=sum(v[i]-y[i] for i in range(H)); changed=sum(v[i]!=y[i] for i in range(H))
        totals.update(exact_prefix_envelopes=1,envelope_phases=H,envelope_changed=changed,envelope_mass=mass)
        envelope_rows.append(dict(H=H,B=B,R=R,depth=depth,c_new=c,all_generators=len(allgaps),even_patch_generators=len(badgaps),changed=changed,defect_mass=mass))
    for t in range(8,65):
        B=1<<t
        for R in [64,128,256,512,1024]:
            if R>=B//2: continue
            m=16*B**4; L=R//16
            q=Fraction(4,B**(R//2-1))
            assert q<=Fraction(1,2) and 4*m*q<=1
            # Square both positive sides of DM11, retaining the exact sqrt(B) loss.
            left=Fraction(32*m*m,B**(R//2-1))
            target=Fraction(L+1,16*B)
            assert left*left*B<=target*target
            for k in [2,4,6,8,16,32,64]:
                assert R**(k-2)>=k//2
            totals['symbolic_mass_thresholds']+=1
    result=dict(scope='DM exact finite carry moment tests, mixed digit support/sum subadditivity, whole-prefix envelope equality after removing actually held generators, and exact symbolic production mass thresholds.',totals=dict(totals),envelopes=envelope_rows)
    Path('scratch-agent-oct28-lower-rotated-prefix-defect-mass-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(dict(totals=dict(totals),envelope_cases=len(envelope_rows))))


if __name__=='__main__': main()
