"""Exact lower-gap height constraints, dyadic alias reserve, and actual envelopes."""
import cmath
from fractions import Fraction
import itertools
import json
import math
from pathlib import Path
import random

from verify_agent_budget_guarded_extraction_61 import sortpass


def fourier(values):
    m = len(values)
    return [sum(v*cmath.exp(-2j*math.pi*t*r/m) for r,v in enumerate(values))/m
            for t in range(m)]


def heights(mask,n,m):
    return [sum(bool(mask>>i&1) for i in range(r,n,m)) for r in range(m)]


def variance(values):
    m = len(values)
    return Fraction(sum(v*v for v in values),m)-Fraction(sum(values),m)**2


def main():
    counts = dict(exact_smaller_gap_ideals=0,fourier_generator_cap_checks=0,
                  exact_anchor_alias_profiles=0,exact_quantization_reserves=0,
                  actual_temporal_states=0,actual_threshold_envelope_checks=0,
                  actual_mode_transport_bounds=0)
    for m in range(2,9):
        n = 2*m+1
        for g in range(1,m):
            for mask in range(1 << n):
                if (mask>>m)&~mask or (mask>>g)&~mask:
                    continue
                ell = heights(mask,n,m)
                grad = [ell[(r+g)%m]-ell[r] for r in range(m)]
                assert all(v<=int(r+g>=m) for r,v in enumerate(grad))
                assert sum(max(v,0) for v in grad)<=g
                assert sum(abs(v) for v in grad)<=2*g
                coeff = fourier(ell)
                for t in range(1,m):
                    if t*g%m:
                        assert m*abs(coeff[t])<=g/abs(math.sin(math.pi*t*g/m))+1e-10
                        counts['fourier_generator_cap_checks'] += 1
                counts['exact_smaller_gap_ideals'] += 1

    for m in [2,4,8]:
        for n in [2*m+1,2*m+3]:
            d = 1
            while d<m:
                h = m//d
                ranges = [range(len(range(s,n,d))+1) for s in range(d)]
                for L in itertools.product(*ranges):
                    mask = sum(1<<i for s,count in enumerate(L)
                               for i in list(range(s,n,d))[:count])
                    ell = heights(mask,n,m)
                    v = [value%h for value in L]
                    assert all(ell[s+k*d]==L[s]//h+int(k<v[s])
                               for s in range(d) for k in range(h))
                    reserve = sum(Fraction(rem*(h-rem),h*h) for rem in v)/d
                    assert 0<=reserve<=Fraction(1,4)
                    assert variance(ell)==variance(L)/(h*h)+reserve
                    cm,cd = fourier(ell),fourier(L)
                    nonalias = 0.
                    for t in range(1,m):
                        if t%h==0:
                            assert abs(cm[t]-cd[t//h]/h)<1e-10
                        else:
                            assert abs(cm[t])<=min(1.,1/(h*abs(math.sin(math.pi*t/h))))+1e-10
                            nonalias += abs(cm[t])**2
                    assert abs(nonalias-float(reserve))<1e-9
                    counts['exact_anchor_alias_profiles'] += 1
                    counts['exact_quantization_reserves'] += 1
                d *= 2

    rng = random.Random(202610114)
    for m in [4,8,16]:
        for n in [2*m+3,4*m+1]:
            for trial in range(4):
                x = list(range(n))
                rng.shuffle(x)
                x,_,_,_ = sortpass(x,m)
                word = set(rng.sample(range(1,m),min(m-1,6)))
                d = m//2
                while d:
                    word.add(d)
                    d //= 2
                caps = [float('inf')]*m
                for g in sorted(word,reverse=True):
                    before = list(x)
                    x,_,_,_ = sortpass(x,g)
                    assert all(x[i]<x[i+m] for i in range(n-m))
                    assert all(x[i]<x[i+g] for i in range(n-g))
                    for t in range(1,m):
                        if t*g%m:
                            caps[t] = min(caps[t],g/abs(math.sin(math.pi*t*g/m)))
                    for threshold in range(n):
                        mask_before = sum(1<<i for i,a in enumerate(before) if a<=threshold)
                        mask = sum(1<<i for i,a in enumerate(x) if a<=threshold)
                        ell = heights(mask,n,m)
                        coeff_before = fourier(heights(mask_before,n,m))
                        coeff = fourier(ell)
                        binary_moves = 0
                        for r in range(g):
                            high = 0
                            for i in range(r,n,g):
                                if before[i]>threshold:
                                    high += 1
                                else:
                                    binary_moves += high
                        moment_before = sum(i for i,a in enumerate(before) if a<=threshold)
                        moment_after = sum(i for i,a in enumerate(x) if a<=threshold)
                        assert moment_before-moment_after==g*binary_moves
                        for t in range(1,m):
                            assert m*abs(coeff[t])<=caps[t]+1e-8
                            assert m*abs(coeff[t]-coeff_before[t])<=2*abs(math.sin(math.pi*t*g/m))*binary_moves+1e-8
                            counts['actual_threshold_envelope_checks'] += 1
                            counts['actual_mode_transport_bounds'] += 1
                    counts['actual_temporal_states'] += 1
    result = dict(all_checks_passed=True,counts=counts,seed=202610114,
                  scope='mode-specific permanent caps and exact quantization reserve; no far upper')
    Path('scratch-agent-temporal-mode-envelope-audit-61.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':
    main()
