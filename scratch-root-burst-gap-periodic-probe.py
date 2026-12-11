"""Exact periodic orbits for the specified burst word, including every gap.

The independent protected-interior margin is checked separately. These are
source-specific lower certificates, never all-input upper certificates.
"""
from pathlib import Path
from fractions import Fraction
import importlib.util
import json

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('unregistered_burst_candidate',
    ROOT/'scratch-root-burst-gap-candidate-experiment.py')
candidate_module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate_module)


def source(m,d):
    h=[min(a,d-1-a) for a in range(d)]
    order=sorted(range(d),key=lambda a:(-h[a],a))
    pi=[0]*d
    for a,r in enumerate(order):pi[r]=a
    return [m*h[a]+pi[a]-a-(m//d)*sum(h) for a in range(d)]


def step(v,q):
    d=len(v)
    if max(v)-min(v)<=q:
        return v[:],0,0
    P=d*q;U=[0]*d;D=[0]*d;span=0
    for a in range(d):
        b=a
        for r in range(1,d):
            b=(b+q)%d
            A=v[a]-v[b]-r*q
            if A<=0:
                continue
            J=(A+P-1)//P
            U[a]+=J;D[b]+=J
            span+=J*A-P*J*(J-1)//2
    out=[None]*d
    for a in range(d):
        t=U[a]-D[a]
        dest=(a+q*t)%d
        assert out[dest] is None
        out[dest]=v[a]-q*t
    assert sum(out)==sum(v)==0
    assert len({(a+out[a])%d for a in range(d)})==d
    assert max(map(abs,out))<=max(map(abs,v))
    assert sum(a*a for a in v)-sum(a*a for a in out)==2*q*span
    return out,sum(U),span


def main():
    import sys
    growing='--growing' in sys.argv
    rows=[]
    for H in ([64,128] if growing else [64,128,256]):
        n=1<<H
        Q,params=candidate_module.candidate(n)
        B=Fraction(sum(n-q for q in Q),n)
        for d in ([H//2,H,2*H,4*H] if growing else [8,16,32,64]):
            exponent=H-(d*H**3-1).bit_length()
            m=1<<exponent
            assert m%d==0
            v=source(m,d);V=max(map(abs,v))
            assert 64*(len(Q)+1)*V<=n
            retained={}
            total=0;paid=0;worst=0;worstq=0
            for q in Q:
                v,L,S=step(v,q)
                retained[q%d]=min(q,retained.get(q%d,q))
                assert all(v[a]-v[(a+s)%d]<g
                           for s,g in retained.items() for a in range(d))
                total+=L
                paid+=L>0
                if L>worst:worst,worstq=L,q
            assert v==[0]*d
            density=Fraction(total,d)
            row=dict(H=H,d=d,sourceScaleExponent=exponent,
                     wordPasses=len(Q),parameters=params,
                     sourceCap=str(V),sourceMovesPerPeriod=total,
                     periodicMovesPerN=str(density),scansPerN=str(B),
                     periodicToScans=float(density/B),
                     certifiedFiniteMovesPerNLower=str(density/4),
                     protectedMargin=True,paidPeriodicPasses=paid,
                     worstPeriodicPassMoves=worst,worstGap=str(worstq))
            rows.append(row)
            print(json.dumps({k:v for k,v in row.items()
                              if k in ('H','d','wordPasses','periodicToScans',
                                       'paidPeriodicPasses','worstPeriodicPassMoves')}),flush=True)
    name='scratch-root-burst-gap-periodic-growing-probe.json' if growing else 'scratch-root-burst-gap-periodic-probe.json'
    (ROOT/name).write_text(
        json.dumps(dict(rows=rows,scope='Exact source-specific periodic trajectories plus checked finite margin; no uniform upper.'),indent=2),encoding='utf-8')


if __name__=='__main__':main()
