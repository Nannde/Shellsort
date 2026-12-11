"""Actual token traces, exact sparse-code lower bounds and collision probes.

The collision hypothesis is checked only on the saved finite cases.
"""
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path
import hashlib
import json
from scratch_root_oct28_rough_cutoff_transducer import words,transition


def traced_band(v,band):
    R=len(v);iv=pow(3,-1,R)
    lift=[]
    for i in range(R):
        z=i+3*v[(iv*i)%R]
        lift.append(z+R-1-2*((iv*z)%R)-i)
    initial=lift.copy();current=lift
    tokens=list(range(R));traces=[[] for _ in range(R)];distance=[0]*R
    fee=0
    for index,g in enumerate(band):
        starts=[i for i in range(R) if current[i]>g+current[(i+g)%R]]
        marked=set(starts)
        assert all((i+g)%R not in marked for i in starts)
        out=current.copy();newtokens=tokens.copy()
        for i in starts:
            j=(i+g)%R
            a,b=tokens[i],tokens[j]
            traces[a].append((index,1));traces[b].append((index,-1))
            distance[a]+=g;distance[b]-=g
            out[i]=current[j]+g;out[j]=current[i]-g
            newtokens[i],newtokens[j]=b,a
        current,tokens=out,newtokens;fee+=len(starts)
    for pos,token in enumerate(tokens):
        assert pos==(token+distance[token])%R
        assert current[pos]==initial[token]-distance[token]
    assert sum(map(len,traces))==2*fee
    direct,e=transition(v,band)
    assert current==direct and fee==e
    return current,fee,Counter(map(tuple,traces))


def volume(L,t):
    return sum(comb(L,j)*2**j for j in range(min(L,t)+1))


def main():
    counts=dict(actual_bands=0,actual_periodic_moves=0,exact_volume_bounds=0,
                finite_collision_hypotheses=0,constant_certificates=0)
    assert Fraction(65,64)**24<2
    assert Fraction(39,128)<Fraction(1,3)
    counts['constant_certificates']=2
    rows=[]
    for m in range(1,13):
        R=1<<m;band,_=words(m);L=len(band);v=[0]*R
        assert L<=3*(m+3)
        for k in range(1,m+1):
            v,fee,c=traced_band(v,band)
            f=max(c.values())
            hypothesis=max(2,1<<(m-k))
            assert f<=hypothesis
            bounds=[]
            for t in range(L+1):
                V=volume(L,t)
                low=sum(n for trace,n in c.items() if len(trace)<=t)
                assert low<=f*V
                lower=Fraction((t+1)*max(0,R-f*V),2)
                assert fee>=lower
                bounds.append(lower)
                counts['exact_volume_bounds']+=1
            encoded=sorted((list(trace),n) for trace,n in c.items())
            rows.append(dict(m=m,k=k,R=R,band_length=L,moves=fee,
                             distinct_traces=len(c),max_fiber=f,
                             tested_hypothesis=hypothesis,
                             exact_code_lower=str(max(bounds)),
                             weight_histogram=dict(sorted(Counter({j:sum(n for t,n in c.items() if len(t)==j)
                                 for j in set(map(len,c))}).items())),
                             trace_digest=hashlib.sha256(json.dumps(encoded).encode()).hexdigest()))
            counts['actual_bands']+=1
            counts['actual_periodic_moves']+=fee
            counts['finite_collision_hypotheses']+=1
    result=dict(status='PASS',counts=counts,cases=rows,
                scope='collision-to-move theorem plus finite collision checks; universal collision hypothesis NOT proved')
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',counts=counts,last_case=rows[-1])))


if __name__=='__main__':
    main()
