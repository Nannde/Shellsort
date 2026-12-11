"""Scope-aware snapshot of the new candidate adversary experiments.

Registered proof/verifier/audit bytes read only. No broader upper inferred.
"""
from pathlib import Path
from fractions import Fraction
import hashlib
import importlib.util
import json

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('mutable_source_probe',ROOT/'scratch-root-burst-prefix-distance-source.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)


def direct_cost(v,q):
    d=len(v);P=d*q;L=0
    for a in range(d):
        for r in range(1,d):
            A=v[a]-v[(a+r*q)%d]-r*q
            L+=max(0,(A+P-1)//P)
    return L


def main():
    cone=json.loads((ROOT/'scratch-root-burst-prefix-distance-source.json').read_text())['rows']
    tent=json.loads((ROOT/'scratch-root-burst-retained-tent-search.json').read_text())['rows']
    whole=json.loads((ROOT/'scratch-root-burst-distance-source-whole-orbit.json').read_text())['rows']
    large=json.loads((ROOT/'scratch-root-burst-large-distance-source.json').read_text())['rows']
    runs=json.loads((ROOT/'scratch-root-burst-distance-saturated-runs.json').read_text())['rows']
    assert len(cone)==len(tent)==len(whole)==len(runs)==12 and len(large)==9
    independent=0
    for row in cone:
        H,d=row['H'],row['d'];Q,_=p.p.candidate_module.candidate(1<<H)
        chosen=row['chosen'];t=chosen['index'];q=Q[t]
        assert str(q)==chosen['q']
        D,edges=p.distances(d,Q[:t]);v=[d*a-sum(D) for a in D]
        assert int(chosen['V'])==max(map(abs,v))
        assert 64*(len(Q)+1)*max(map(abs,v))<=1<<H
        if d<=128:
            assert direct_cost(v,q)==chosen['targetMoves'];independent+=1
        z=next(a for a in whole if a['H']==H and a['d']==d)
        assert z['sourceIndex']==t and z['sourceCap']==chosen['V']
        assert len(z['passMoves'])==len(Q)
        assert sum(z['passMoves'][:t])==0
        assert z['passMoves'][t]==chosen['targetMoves']
        assert sum(z['passMoves'])==z['wholePeriodicMoves']
        assert Fraction(z['periodicMovesPerN'])==Fraction(sum(z['passMoves']),d)
        assert Fraction(z['certifiedFiniteMovesPerNLower'])==Fraction(z['periodicMovesPerN'])/4
        r=next(a for a in runs if a['H']==H and a['d']==d)
        assert r['saturatedRunLower']==sum(l*(l+1)//2 for l in r['runLengths'])
        assert sum(l+1 for l in r['runLengths'])==d
        assert r['saturatedRunLower']<=r['targetMoves']==chosen['targetMoves']
    for z in large:
        H,d=z['H'],z['d'];Q,_=p.p.candidate_module.candidate(1<<H);t=z['targetIndex']
        assert Q[t]==(1<<z['targetExponent'])-1
        assert len(z['passMoves'])==len(Q) and sum(z['passMoves'][:t])==0
        assert z['passMoves'][t]==z['targetMoves']
        assert Fraction(z['wholeMovesPerN'])==Fraction(sum(z['passMoves']),d)
        assert Fraction(z['finiteLowerMovesPerN'])==Fraction(z['wholeMovesPerN'])/4
        assert 64*(len(Q)+1)*int(z['sourceCap'])<=1<<H
        assert Fraction(z['scansPerN'])==Fraction(sum((1<<H)-q for q in Q),1<<H)
    names=['scratch-root-burst-retained-tent-search.py',
           'scratch-root-burst-retained-tent-search.json',
           'scratch-root-burst-prefix-distance-source.py',
           'scratch-root-burst-prefix-distance-source.json',
           'scratch-root-burst-distance-source-whole-orbit.py',
           'scratch-root-burst-distance-source-whole-orbit.json',
           'scratch-root-burst-large-distance-source.py',
           'scratch-root-burst-large-distance-source.json',
           'scratch-root-burst-distance-saturated-runs.py',
           'scratch-root-burst-distance-saturated-runs.json',
           'scratch-root-burst-distance-source-research-update.md',
           'scratch_root_prefix_distance_incremental.py']
    result=dict(exactTentTargets=sum(a['testedTargets'] for a in tent),
                exactDistanceTargets=sum(a['testedTargets'] for a in cone),
                independentlyRecountedSelectedTargets=independent,
                wholeOriginalSourceOrbits=len(whole)+len(large),
                saturatedRunLowerChecks=len(runs),
                maximumExploredWholePeriodicToScans=max(a['wholePeriodicToScans'] for a in whole+large),
                hashes={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in names},
                scope='Specific source evidence only; no uniform upper or super-budget theorem.')
    (ROOT/'scratch-root-burst-distance-source-evidence-audit.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='hashes'},indent=2))


if __name__=='__main__':main()
