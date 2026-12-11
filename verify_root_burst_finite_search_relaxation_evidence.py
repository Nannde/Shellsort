"""Cross-check finite witnesses and independent scalar relaxation DP."""
from pathlib import Path
import hashlib
import importlib.util
import json
import random

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('relax',ROOT/'scratch-root-burst-arithmetic-tail-relaxation.py')
r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)


def dp(n,Q):
    reachable=[False]*n;reachable[0]=True;total=0;rows=[]
    for q in Q:
        holes=[L for L in range(q,n,q) if not reachable[L]]
        cost=sum(n-L for L in holes);total+=cost
        for s in range(q,n):reachable[s]=reachable[s] or reachable[s-q]
        rows.append(dict(q=q,chargedLagCount=len(holes),charge=cost))
    return total,rows


def main():
    rng=random.Random(20261011341);DPchecks=0
    for n in range(2,129):
        Q,_=r.c.candidate(n)
        assert r.price(n,Q)==dp(n,Q);DPchecks+=1
        word=[rng.randrange(1,n+2) for _ in range(8)]+[1]
        assert r.price(n,word)==dp(n,word);DPchecks+=1
    groups=json.loads((ROOT/'scratch-root-burst-finite-adversary-search.json').read_text())['groups']
    witnessChecks=evaluations=0
    for group in groups:
        n=group['n'];Q,_=r.c.candidate(n);assert Q==group['gaps']
        records=r.c.run_batch(ROOT/'scratch_root_burst_gap_candidate_runner.exe',n,Q,
                              [(f'seed-{z["seed"]}',z['original']) for z in group['rows']])
        for z,checked in zip(group['rows'],records):
            assert sorted(z['original'])==list(range(n))
            assert (z['W'],z['C'],z['B'],z['passMoves'])==(checked['W'],checked['C'],checked['B'],checked['passMoves'])
            evaluations+=z['evaluations'];witnessChecks+=1
    fake=json.loads((ROOT/'scratch-root-burst-arithmetic-tail-relaxation.json').read_text())['rows']
    for z in fake:
        Q,_=r.c.candidate(z['n']);assert Q==z['gaps']
        cost,stages=r.price(z['n'],Q)
        assert cost==z['relaxedCharge'] and stages==z['stages']
        assert z['scans']==sum(z['n']-q for q in Q)
    names=['scratch_root_burst_finite_adversary_search.cpp',
           'scratch-root-burst-finite-adversary-search.py',
           'scratch-root-burst-finite-adversary-search.json',
           'scratch-root-burst-arithmetic-tail-relaxation.py',
           'scratch-root-burst-arithmetic-tail-relaxation.json',
           'scratch-root-burst-finite-search-and-tail-relaxation-update.md']
    result=dict(exactOriginalWitnessReplays=witnessChecks,wholeFitnessEvaluations=evaluations,
                independentSemigroupDPChecks=DPchecks,largePriceSnapshots=len(fake),
                hashes={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in names},
                scope='Heuristic finite witnesses exact; price is an unrealizable relaxation, not actual lower.')
    (ROOT/'scratch-root-burst-finite-search-relaxation-evidence-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='hashes'},indent=2))


if __name__=='__main__':main()
