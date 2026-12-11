"""Exact same-source inversion lower from retained (-1)-edge saturation.

On a consecutive residue run with F[a]-F[a-1]=c and dc>q, q=-1 mod d,
every two vertices of that run form an inverted q-chain pair. Disjoint
runs give sum l(l+1)/2; no independent sources or rank span weights.
"""
from pathlib import Path
import importlib.util
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('probe',ROOT/'scratch-root-burst-prefix-distance-source.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)


def run_lengths(D,c):
    d=len(D);eq=[D[a]-D[(a-1)%d]==c for a in range(d)]
    if all(eq):
        assert c==0
        return [d-1]
    cut=eq.index(False);runs=[];length=0
    for j in range(1,d):
        if eq[(cut+j)%d]:length+=1
        else:runs.append(length);length=0
    runs.append(length)
    assert sum(a+1 for a in runs)==d
    return runs


def main():
    rows=[]
    probes=json.loads((ROOT/'scratch-root-burst-prefix-distance-source.json').read_text())['rows']
    for row in probes:
        H,d=row['H'],row['d'];Q,_=p.p.candidate_module.candidate(1<<H)
        t=row['chosen']['index'];q=Q[t]
        if q%d!=d-1:continue
        D,edges=p.distances(d,Q[:t]);c=edges[d-1]
        assert d*c>q
        runs=run_lengths(D,c)
        lower=sum(l*(l+1)//2 for l in runs)
        v=[d*a-sum(D) for a in D];after,L,S=step(v,q)
        assert lower<=L==row['chosen']['targetMoves']
        # Literal pair test, includes distance k along the original q-chain.
        eq=[D[a]-D[(a-1)%d]==c for a in range(d)]
        exact=0
        for a in range(d):
            for k in range(1,d):
                if not eq[(a-k+1)%d]:break
                assert v[a]-v[(a-k)%d]>k*q
                exact+=1
        assert exact==lower
        result=dict(H=H,d=d,q=str(q),targetMoves=L,
                    saturatedRunLower=lower,numberRuns=len(runs),
                    longestRun=max(runs),runLengths=runs)
        rows.append(result)
    (ROOT/'scratch-root-burst-distance-saturated-runs.json').write_text(
        json.dumps(dict(rows=rows,scope='One target per selected source, exact run lower; no temporal persistence theorem.'),indent=2),encoding='utf-8')
    print(json.dumps([{k:v for k,v in row.items() if k!='runLengths'} for row in rows],indent=2))


if __name__=='__main__':main()
