"""Audit the unregistered candidate's scan theorem and saved evidence scope.

Checks exact deterministic words for arbitrary sizes, independent small
principal ideals, and cross-file actual orbit records. Does not claim a
uniform moves/comparisons bound.
"""
from pathlib import Path
import hashlib
import importlib.util
import json
import random
from fractions import Fraction

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate',ROOT/'scratch-root-burst-gap-candidate-experiment.py')
c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)


def main():
    rng=random.Random(20261011332)
    wordchecks=lowerchecks=0
    for H in list(range(2,65))+[96,128,192,256,384,512,768,1024]:
        for n in [(1<<H), (1<<H)-rng.randrange(1,1<<(H-1))]:
            Q,params=c.candidate(n)
            actualH=(n-1).bit_length()
            assert actualH==H
            K,R=params['K'],params['R']
            assert (1<<(K-1))<H+2<=1<<K
            assert R==(H+K-1)//K
            assert len(Q)==len(set(Q)) and Q[-1]==1
            assert all(0<q<n for q in Q)
            assert len(Q)<=2*H+R*R+1
            B=sum(n-q for q in Q)
            assert B<=n*(2*H+R*R+1)
            if H>=64:
                eligible=[j for j in range(H//3+1,H) if j%K==0
                          and (1<<(H-j))>=8*R]
                selected=[q for q in params['denseGaps']
                          if any((1<<(H-j-1))<=q<(1<<(H-j)) for j in eligible)]
                assert len(selected)==len(eligible)*R
                assert all(q<=n//2 for q in selected)
                # Count burst selections directly; anchor collisions need
                # not be deleted because these distinct selected q exist.
                assert B>=sum(n-q for q in selected)
                assert B>=Fraction(n*H*H,32*K*K)
                lowerchecks+=1
            wordchecks+=1
    principalchecks=0
    for n in range(4,65):
        Q,_=c.candidate(n)
        for target,q in enumerate(Q):
            reach=[False]*n;reach[0]=True
            for s in range(1,n):reach[s]=any(s>=g and reach[s-g] for g in Q[:target])
            inv=0;zeros=[0]*q
            for s in range(n):
                if reach[s]:zeros[s%q]+=1
                else:inv+=zeros[s%q]
                l=s+1
                I={i for i in range(l) if reach[l-1-i]}
                pattern=sorted(I)+sorted(set(range(l))-I)
                x=[0]*l
                for rank,i in enumerate(pattern):x[i]=rank
                assert all(x[i]<x[i+g] for g in Q[:target] for i in range(max(0,l-g)))
                actual=sum(x[i]>x[j] for i in range(l) for j in range(i+q,l,q))
                assert inv==actual
                principalchecks+=1
    ordinary=json.loads((ROOT/'scratch-root-burst-gap-candidate-experiment.json').read_text())
    growing=json.loads((ROOT/'scratch-root-burst-gap-growing-period-sweep.json').read_text())
    principal=json.loads((ROOT/'scratch-root-burst-prefix-ideal-probe.json').read_text())
    wholeorbits=0
    for group in [ordinary['sweep'],growing['rows']]:
        for row in group:
            n=row['n'];Q,_=c.candidate(n);assert Q==row['gaps']
            B=sum(n-q for q in Q)
            for z in row['rows']:
                assert z['B']==B and z['W']==sum(z['passMoves'])
                assert z['W']<=z['C']<=z['W']+B and z['C']>=B
                wholeorbits+=1
    for row in principal['rows']:
        z=row['completeOrbit'];best=row['selectedSource'];t=best['targetIndex']
        assert sum(z['passMoves'][:t])==0
        assert z['passMoves'][t]==best['moves']
        assert best==max(row['targets'],key=lambda z:z['moves'])
        wholeorbits+=1
    periodicchecks=0
    for name in ['scratch-root-burst-gap-periodic-probe.json',
                 'scratch-root-burst-gap-periodic-growing-probe.json']:
        for row in json.loads((ROOT/name).read_text())['rows']:
            Q,_=c.candidate(1<<row['H']);assert len(Q)==row['wordPasses']
            assert 64*(len(Q)+1)*int(row['sourceCap'])<=1<<row['H']
            assert Fraction(row['certifiedFiniteMovesPerNLower'])==Fraction(row['periodicMovesPerN'])/4
            periodicchecks+=1
    names=['scratch-root-burst-gap-candidate.md',
           'scratch-root-burst-gap-candidate-experiment.py',
           'scratch_root_burst_gap_candidate_runner.cpp',
           'scratch-root-burst-gap-candidate-experiment.json',
           'scratch-root-burst-gap-growing-period-sweep.py',
           'scratch-root-burst-gap-growing-period-sweep.json',
           'scratch_root_burst_prefix_ideal_probe.cpp',
           'scratch-root-burst-prefix-ideal-probe.py',
           'scratch-root-burst-prefix-ideal-probe.json',
           'scratch-root-burst-gap-periodic-probe.py',
           'scratch-root-burst-gap-periodic-probe.json',
           'scratch-root-burst-gap-periodic-growing-probe.json',
           'scratch-root-retained-long-span-search.py',
           'scratch-root-retained-long-span-search.json']
    audit=dict(exactWords=wordchecks,largeScanLowerChecks=lowerchecks,
               smallPrincipalPrefixAndCostChecks=principalchecks,
               smallLiteralActualOrbits=ordinary['smallLiteralOrbits'],
               savedNumericalWholeOrbits=wholeorbits,
               exactPeriodicMarginChecks=periodicchecks,
               hashes={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in names},
               scope='Scan order proved; finite source evidence only; no uniform cost upper.')
    (ROOT/'scratch-root-burst-gap-candidate-evidence-audit.json').write_text(
        json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='hashes'},indent=2))


if __name__=='__main__':main()
