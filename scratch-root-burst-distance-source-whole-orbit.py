"""Replay one selected prefix-fixed distance source through each full word."""
from pathlib import Path
from fractions import Fraction
import importlib.util
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('source_probe',ROOT/'scratch-root-burst-prefix-distance-source.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)


def main():
    rows=[]
    probes=json.loads((ROOT/'scratch-root-burst-prefix-distance-source.json').read_text())['rows']
    for row in probes:
        H,d=row['H'],row['d'];n=1<<H
        Q,_=p.p.candidate_module.candidate(n);t=row['chosen']['index']
        D,_=p.distances(d,Q[:t]);total=sum(D);v=[d*a-total for a in D]
        V=max(map(abs,v));assert 64*(len(Q)+1)*V<=n
        B=Fraction(sum(n-q for q in Q),n)
        source=v[:];costs=[]
        for j,q in enumerate(Q):
            v,L,S=step(v,q)
            if j<t:assert v==source and L==0
            if j==t:assert L==row['chosen']['targetMoves']
            costs.append(L)
        assert v==[0]*d
        density=Fraction(sum(costs),d)
        result=dict(H=H,d=d,sourceIndex=t,sourceCap=str(V),
                    wholePeriodicMoves=sum(costs),periodicMovesPerN=str(density),
                    scansPerN=str(B),wholePeriodicToScans=float(density/B),
                    certifiedFiniteMovesPerNLower=str(density/4),
                    passMoves=costs)
        rows.append(result)
        print(json.dumps({k:v for k,v in result.items() if k in ('H','d','sourceIndex','wholePeriodicToScans')}),flush=True)
    (ROOT/'scratch-root-burst-distance-source-whole-orbit.json').write_text(
        json.dumps(dict(rows=rows,scope='One source per H/d, complete periodic orbit, conservative finite lower only.'),indent=2),encoding='utf-8')


if __name__=='__main__':main()
