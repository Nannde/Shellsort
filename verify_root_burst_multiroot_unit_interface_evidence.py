"""Check saved multi-root whole costs and boundary scope snapshots."""
from pathlib import Path
from fractions import Fraction
import hashlib
import importlib.util
import json

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('source_probe',ROOT/'scratch-root-burst-prefix-distance-source.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)


def main():
    groups=json.loads((ROOT/'scratch-root-burst-multiroot-source-probe.json').read_text())['rows']
    assert len(groups)==4
    count=prefixchecks=0
    for group in groups:
        H,d=group['H'],group['d'];n=1<<H
        Q,_=p.p.candidate_module.candidate(n);t=group['sourceIndex']
        assert Q[t]==(1<<group['targetExponent'])-1
        D,edges=p.distances(d,Q[:t]);B=Fraction(sum(n-g for g in Q),n)
        assert Fraction(group['scansPerN'])==B
        for z in group['rows']:
            roots=z['roots'];offsets=list(map(int,z['offsets']))
            assert len(roots)==len(offsets)==z['rootCount']
            F=[min(D[(a-b)%d]+c for b,c in zip(roots,offsets)) for a in range(d)]
            v=[d*a-sum(F) for a in F]
            assert max(map(abs,v))==int(z['cap'])
            assert 64*(len(Q)+1)*int(z['cap'])<=n
            assert all(g+v[(a+g)%d]-v[a]>0 for g in Q[:t] for a in range(d))
            assert sum(z['passMoves'][:t])==0
            assert len(z['passMoves'])==len(Q)
            density=Fraction(sum(z['passMoves']),d)
            assert Fraction(z['periodicMovesPerN'])==density
            assert z['wholePeriodicToScans']==float(density/B)
            count+=1;prefixchecks+=t*d
    finite=json.loads((ROOT/'scratch-root-finite-window-affine-coupling-lab-audit.json').read_text())
    assert finite['actualFinitePeriodicPassChecks']==7012
    names=['scratch-root-burst-multiroot-source-probe.py',
           'scratch-root-burst-multiroot-source-probe.json',
           'scratch-root-burst-multiroot-unit-interface-update.md',
           'scratch-root-finite-window-affine-coupling-lab.md',
           'verify_root_finite_window_affine_coupling_lab.py',
           'scratch-root-finite-window-affine-coupling-lab-audit.json']
    result=dict(multiRootCompleteOriginalOrbits=count,retainedPrefixCoordinateChecks=prefixchecks,
                finitePeriodicExactCouplings=finite['actualFinitePeriodicPassChecks'],
                hashes={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in names},
                scope='Candidate-source evidence only; no all-input complexity upper.')
    (ROOT/'scratch-root-burst-multiroot-unit-interface-evidence-audit.json').write_text(
        json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='hashes'},indent=2))


if __name__=='__main__':main()
