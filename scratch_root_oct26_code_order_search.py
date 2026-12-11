"""Exact full-history order mutations of circular-code requests.

All prices are recomputed after each mutation; no reuse of incompatible
parent costs. Finite local search only, not an asymptotic or optimum claim.
"""
from fractions import Fraction as F
from math import lcm
import argparse
import json
import time
from scratch_root_oct26_integer_scaled_profile import IntProfile
from scratch_root_oct26_circular_code_certificate import build,check


def replay(points,save_rows=False):
    points=list(map(F,points))
    D=lcm(*(x.denominator for x in points)) if points else 1
    state=IntProfile(D)
    rows=[]
    actions=0
    for x in points:
        big=state.scaled(6)
        r=int(x*big.D)
        assert F(r,big.D)==x
        h=min(big.value(2*r)//2,big.value(3*r)//3)
        assert big.value(2*r)%2==big.value(3*r)%3==0
        if h<=big.value(r):
            continue
        state=big.acquire(r,h)
        actions+=1
        if save_rows:
            C,mass=state.stats()
            rows.append(dict(x=str(x),h=str(F(h,big.D)),gap_scale=str(F(r-h,big.D)),
                             conductor_scale=str(F(C,big.D)),genus_scale=str(F(mass,2*big.D**2))))
    C,mass=state.stats()
    return (F(C,state.D),actions,F(mass,2*state.D**2)),rows


def search(code,replace=False):
    check(code)
    points=code['points']
    baseline,_=replay(points)
    assert baseline[0]<=F(code['C'])
    best=baseline
    bestpoints=points
    changes=[]
    trials=0
    start=time.monotonic()
    # Single deletion and all single transpositions; every word replayed fully.
    candidates=[('delete',i,None) for i in range(len(points))]
    candidates += [('swap',i,j) for i in range(len(points)) for j in range(i+1,len(points))]
    if replace:
        for i in range(len(points)):
            choices={(F(points[j])+c)/k for j in range(i) for k in (2,3) for c in range(k)}
            for x in sorted(choices):
                if 0<x<1 and x!=F(points[i]):
                    candidates.append(('replace',i,str(x)))
    for kind,i,j in candidates:
        trial=points[:]
        if kind=='delete':
            del trial[i]
        elif kind=='swap':
            trial[i],trial[j]=trial[j],trial[i]
        else:
            trial[i]=j
        score,_=replay(trial)
        trials+=1
        if score<best:
            best,bestpoints=score,trial
            row=dict(kind=kind,i=i,j=j,C=str(score[0]),actions=score[1],
                     genus=str(score[2]),trial=trials)
            changes.append(row)
            print(json.dumps(row),flush=True)
        if trials%100==0:
            print(json.dumps(dict(trials=trials,seconds=time.monotonic()-start)),flush=True)
    score,rows=replay(bestpoints,True)
    assert score==best
    certificate=build(rows)
    check(certificate)
    assert F(certificate['C'])==score[0]
    return dict(trials=trials,baseline_C=str(baseline[0]),C=str(best[0]),actions=best[1],
                improvements=changes,certificate=certificate,seconds=time.monotonic()-start,
                scope='exhausted listed finite local mutations only, no global optimality')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('input')
    p.add_argument('output')
    p.add_argument('--replace',action='store_true')
    args=p.parse_args()
    data=json.load(open(args.input,encoding='utf-8'))
    code=data.get('certificate',data)
    result=search(code,args.replace)
    with open(args.output,'w',encoding='utf-8') as f:
        json.dump(result,f,indent=2)
    print(json.dumps({k:v for k,v in result.items() if k not in ('certificate','improvements')}))
