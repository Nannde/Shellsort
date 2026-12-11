"""Exact far-cut positive variation, anchored radius births, and one-anchor obstruction."""
from fractions import Fraction
import itertools
import json
import math
from pathlib import Path
import random

from verify_agent_budget_guarded_extraction_61 import sortpass
from verify_agent_actual_birth_traffic_ledger_61 import positions


def clipped_components(p,q):
    return [(max(v-a-q,0),max(a-v-q,0)) for a,v in enumerate(p)]


def tail(p,q):
    return sum(u+v for u,v in clipped_components(p,q))


def variations(before,after,q):
    x = clipped_components(before,q)
    y = clipped_components(after,q)
    positive = sum(max(v-u,0) for pair,other in zip(x,y) for u,v in zip(pair,other))
    negative = sum(max(u-v,0) for pair,other in zip(x,y) for u,v in zip(pair,other))
    beta = near = 0
    for a,(u,v) in enumerate(zip(before,after)):
        beta += (abs(v-a)+abs(v-u)-abs(u-a))//2
        if v<u:
            near += max(0,min(u,a)-max(v,a-q))
        elif v>u:
            near += max(0,min(v,a+q)-max(u,a))
    assert positive==beta-near
    assert negative-positive==tail(before,q)-tail(after,q)>=0
    return positive,negative


def source(n,q):
    ell = len(range(0,n,q))
    h = n//(4*q)
    assert h>=1 and 2*h<=ell
    x = [0]*n
    base = 0
    for r in range(1,q):
        for k,pos in enumerate(range(r,n,q)):
            x[pos] = base+k
        base += len(range(r,n,q))
    assert base==n-ell
    local = [h+k//2 if k%2==0 else k//2 for k in range(2*h)]
    local += list(range(2*h,ell))
    for pos,value in zip(range(0,n,q),local):
        x[pos] = base+value
    return x,h,ell


def main():
    counts = dict(exhaustive_actual_far_variations=0,
                  fixed_tail_monotonicity_checks=0,
                  anchored_actual_radius_orbits=0,
                  exact_oneanchor_far_only_sources=0,
                  elementary_far_stall_checks=0,
                  binary_prefix_far_only_embeddings=0)
    for n in range(2,8):
        for x in itertools.permutations(range(n)):
            before = positions(x)
            for i in range(n):
                for j in range(i+1,n):
                    a,b = x[i],x[j]
                    if a<=b:
                        continue
                    q = j-i
                    y = list(x)
                    y[i],y[j] = y[j],y[i]
                    positive,_ = variations(before,positions(y),q)
                    score = min(q,max(i-a,0))+min(q,max(b-j,0))
                    assert positive==score
                    if score:
                        assert a<i or b>j
                        assert sum(abs(k-v) for k,v in enumerate(x))==sum(abs(k-v) for k,v in enumerate(y))
                    counts['elementary_far_stall_checks'] += 1
            for q in range(1,n):
                y,_,_,_ = sortpass(x,q)
                after = positions(y)
                variations(before,after,q)
                counts['exhaustive_actual_far_variations'] += 1
                for rho in range(n):
                    assert tail(before,rho)>=tail(after,rho)
                    counts['fixed_tail_monotonicity_checks'] += 1
    rng = random.Random(202610113)
    for n in range(2,65):
        anchors = {n-1,1}
        power = 1
        while power<n:
            anchors.add(power)
            power *= 2
        for trial in range(4):
            word = sorted(anchors|set(rng.sample(range(1,n),min(n-1,8))),reverse=True)
            assert all(a<=2*b for a,b in zip([n-1]+word,word))
            x = list(range(n))
            rng.shuffle(x)
            qprev = n-1
            Sprev = tail(positions(x),qprev)
            assert Sprev==0
            birthsum = depletion = Fraction(0)
            checkpoints = []
            for q in word:
                before = positions(x)
                A = tail(before,q)-tail(before,qprev)
                assert 0<=A<=n*(qprev-q)
                x,_,_,_ = sortpass(x,q)
                after = positions(x)
                beta_far,R = variations(before,after,q)
                S = tail(after,q)
                assert S==Sprev+A+beta_far-R
                birthsum += Fraction(A,q)
                depletion += Fraction(R-beta_far,q)
                checkpoints.append((q,S))
                qprev,Sprev = q,S
            assert x==list(range(n)) and Sprev==0
            rhs = birthsum+sum(Fraction(S)*(Fraction(1,r)-Fraction(1,q))
                              for (q,S),(r,_) in zip(checkpoints,checkpoints[1:]))
            assert depletion==rhs
            assert float(birthsum)<=2*n*math.log(max(1,n-1))+1e-9
            counts['anchored_actual_radius_orbits'] += 1
    counterexamples = []
    for n in [64,128,256,512,1024,2048]:
        for q in range(4,n//16+1,4):
            x,h,ell = source(n,q)
            assert sorted(x)==list(range(n))
            assert all(x[i]<x[i+2*q] for i in range(n-2*q))
            old,_,oldmoves,_ = sortpass(x,2*q)
            assert old==x and oldmoves==0
            if q&(q-1)==0:
                g = 2*q
                while g<n:
                    assert all(x[i]<x[i+g] for i in range(n-g))
                    g *= 2
                counts['binary_prefix_far_only_embeddings'] += 1
            y,_,moves,_ = sortpass(x,q)
            before,after = positions(x),positions(y)
            beta_far,R = variations(before,after,q)
            assert moves==h*(h+1)//2
            assert sum(abs(p-a) for a,p in enumerate(before))==sum(abs(p-a) for a,p in enumerate(after))
            assert beta_far==q*moves and R==beta_far
            changed = [a for a in range(n) if before[a]!=after[a]]
            assert all(min(a-before[a],a-after[a])>q for a in changed)
            d0 = n-ell-(2*h-1)*q
            assert d0>q
            for rho in [0,q,d0]:
                assert tail(before,rho)==tail(after,rho)
            counterexamples.append(dict(n=n,q=q,h=h,active_chain_length=ell,
                                        moves=moves,Fdrop=0,
                                        normalized_far_birth=moves,
                                        unchanged_tail_radii=[0,q,d0],
                                        prefix=[2*q],prefix_moves=0))
            counts['exact_oneanchor_far_only_sources'] += 1
    result = dict(all_checks_passed=True,counts=counts,seed=202610113,
                  oneanchor_far_only_cases=counterexamples,
                  scope='exact interfaces and obstruction; no candidate far upper')
    Path('scratch-agent-far-clipped-radius-ledger-audit-61.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps({key:value for key,value in result.items()
                      if key!='oneanchor_far_only_cases'}))


if __name__=='__main__':
    main()
