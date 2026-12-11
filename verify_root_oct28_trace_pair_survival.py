"""Exact actual-token pair-survival refinement; no cross-layer contraction assumed."""
from collections import Counter,defaultdict
from math import isqrt
from pathlib import Path
import json
from scratch_root_oct28_rough_cutoff_transducer import words,transition
from verify_root_oct28_band_trace_collisions import volume


def band_run(v,band):
    R=len(v);inv3=pow(3,-1,R)
    current=[]
    for i in range(R):
        z=i+3*v[(inv3*i)%R]
        current.append(z+R-1-2*((inv3*z)%R)-i)
    tokens=list(range(R));classes=[0]*R;fee=0;curve=[R*R]
    splits=[]
    for step,g in enumerate(band):
        starts=[i for i in range(R) if current[i]>g+current[(i+g)%R]]
        marked=set(starts)
        assert all((i+g)%R not in marked for i in starts)
        status=[0]*R;out=current.copy();newtokens=tokens.copy()
        for i in starts:
            j=(i+g)%R
            status[tokens[i]]=1;status[tokens[j]]=-1
            out[i]=current[j]+g;out[j]=current[i]-g
            newtokens[i],newtokens[j]=tokens[j],tokens[i]
        cells=defaultdict(Counter)
        for token in range(R):cells[classes[token]][status[token]]+=1
        lost=2*sum(n[-1]*n[0]+n[-1]*n[1]+n[0]*n[1] for n in cells.values())
        labels={};newclasses=[]
        for token in range(R):
            key=(classes[token],status[token])
            if key not in labels:labels[key]=len(labels)
            newclasses.append(labels[key])
        frequencies=Counter(newclasses);collision=sum(n*n for n in frequencies.values())
        assert curve[-1]-collision==lost>=0
        moved=sum(status[t]!=0 for t in range(R))
        assert moved==2*len(starts)
        splits.append(dict(g=g,moves=len(starts),lost_pairs=lost))
        curve.append(collision);classes=newclasses
        current,tokens=out,newtokens;fee+=len(starts)
    direct,directfee=transition(v,band)
    assert current==direct and directfee==fee
    fibers=defaultdict(list)
    for token,c in enumerate(classes):fibers[c].append(token)
    return current,fee,curve,splits,list(fibers.values())


def main():
    counts=dict(actual_bands=0,pair_refinements=0,volume_pair_bounds=0,
                actual_moves=0,finite_second_moment_conditions=0)
    cases=[]
    for m in range(1,13):
        R=1<<m;band,_=words(m);v=[0]*R
        for k in range(1,m+1):
            v,fee,curve,splits,fibers=band_run(v,band)
            C=curve[-1];f=max(map(len,fibers));bounds=[]
            for t in range(len(band)+1):
                # Integer rounding weakens the real Cauchy lower safely.
                x=volume(len(band),t)*C
                ceiling=isqrt(x)+(isqrt(x)**2<x)
                lower=(t+1)*max(0,R-ceiling)
                assert 2*fee>=lower
                counts['volume_pair_bounds']+=1
                bounds.append(lower)
            if m>=2 and k>=(m+1)//2:
                assert C*C*2**m<=R**4  # C<=R^2*2^(-m/2), no floats
                counts['finite_second_moment_conditions']+=1
            cases.append(dict(m=m,k=k,moves=fee,collision_pairs=C,max_fiber=f,
                              pair_survival_curve=curve,splits=splits,
                              exact_twice_move_lower=max(bounds),
                              largest_fiber=max(fibers,key=len)))
            counts['actual_bands']+=1;counts['pair_refinements']+=len(splits)
            counts['actual_moves']+=fee
    lookup={(r['m'],r['k']):r for r in cases}
    assert lookup[12,5]['max_fiber']==lookup[12,6]['max_fiber']==16
    assert lookup[8,5]['collision_pairs']==256 and lookup[8,6]['collision_pairs']==262
    assert lookup[12,8]['collision_pairs']==4454 and lookup[12,9]['collision_pairs']==4522
    # Even the largest real fiber need not have a fixed physical parity.
    fiber=lookup[5,2]['largest_fiber']
    assert len({i%2 for i in fiber})==2
    result=dict(status='PASS',counts=counts,cases=cases,
                counterexamples=dict(halving=[lookup[12,k]['max_fiber'] for k in [5,6]],
                    cross_layer_increase=[lookup[8,k]['collision_pairs'] for k in [5,6]],
                    mixed_parity_fiber=fiber),
                scope='exact within-band refinement; uniform across-layer second-moment bound remains unproved')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ['status','counts','counterexamples']}))


if __name__=='__main__':main()
