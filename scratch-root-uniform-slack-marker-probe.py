"""Parameter-uniform state construction and exact marked binary traffic.

Exploration only: sample feasible slack states, never infer an all-state
upper from samples. Uses no saved graph/optimizer or old transition import.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import random


def state_from_slack(k,p,slack):
    assert gcd(k,p)==1 and len(slack)==k and sum(slack)==p and min(slack)>=0
    counts=[None]*k
    counts[0]=0
    r=0
    for _ in range(k):
        s=(r+p) % k
        value=counts[r]+(r+p)//k-slack[r]
        if s==0:
            assert value==0
        else:
            assert counts[s] is None
            counts[s]=value
        r=s
    low=min(counts)
    counts=tuple(a-low for a in counts)
    assert all(slack[r]==(r+p)//k+counts[r]-counts[(r+p) % k] for r in range(k))
    return counts


def stride(q,count):
    return 0 if not count else ((1<<(q*count))-1)//((1<<q)-1)


def fee(a,color,word=None):
    k=len(a)
    if word is None:
        word=range(k-1,0,-1)
    low=sum(stride(k,count)<<r for r,count in enumerate(a))
    marker=color+k*a[color]
    stage=[]
    for q in word:
        length=max(low.bit_length(),marker+1)
        base=stride(q,(length+q-1)//q)
        counts=[(low&(base<<r)).bit_count() for r in range(q)]
        after_marker=~((1<<(marker+1))-1)
        charge=(low&(base<<(marker % q))&after_marker).bit_count()
        stage.append(charge)
        marker=marker % q+q*counts[marker % q]
        low=0
        for r,count in enumerate(counts):
            low|=stride(q,count)<<r
        assert not(low>>marker&1)
    return sum(stage),stage


def random_composition(total,parts,rng):
    cuts=[-1]+sorted(rng.sample(range(total+parts-1),parts-1))+[total+parts-1]
    return [b-a-1 for a,b in zip(cuts,cuts[1:])]


def main():
    rng=random.Random(20261014341)
    rows=[]
    for k in [3,4,5,6,7,8,9,12,16,24,32,48,64,96,128]:
        p=k+1
        states=[]
        concentrated=[p]+[0]*(k-1)
        states.append(('one-clump',concentrated))
        for count in sorted({min(k,c) for c in [2,3,4]}):
            values=[0]*k
            for j in range(count):
                values[j*k//count]=p//count+int(j<p % count)
            states.append((f'{count}-clumps',values))
        for i in range(12):
            states.append((f'random-{i}',random_composition(p,k,rng)))
        best=None
        tested=0
        for name,slack in states:
            a=state_from_slack(k,p,slack)
            candidates=[r for r in range(k) if slack[(r-p) % k]>0]
            if len(candidates)>6:
                candidates=rng.sample(candidates,6)
            for color in candidates:
                w,stages=fee(a,color)
                tested+=1
                if best is None or w>best['fee']:
                    best=dict(kind=name,slack=slack,state=a,color=color,fee=w,stageFees=stages)
        row=dict(k=k,p=p,probedEdges=tested,maximumObserved=best['fee'],
                 feeToParticles=str(F(best['fee'],p)),witness=best,
                 scope='Specific exact edges, no maximum or uniform bound claim.')
        rows.append(row)
        (Path(__file__).resolve().parent/'scratch-root-uniform-slack-marker-probe.json').write_text(
            json.dumps(rows,indent=2),encoding='utf-8')
        print(json.dumps({key:value for key,value in row.items() if key!='witness'}),flush=True)


if __name__=='__main__':main()
