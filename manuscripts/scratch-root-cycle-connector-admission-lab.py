"""Admission guards and fully paid connector trajectories for §341 source.

Source initialized once. Extra q executes before the unchanged whole suffix;
the connector's actual moves are included. No all-input upper is inferred.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('direct_reference',ROOT/'verify_root_burst_prefix_envelope_evidence.py')
reference=importlib.util.module_from_spec(spec)
spec.loader.exec_module(reference)


def main():
    source=json.loads((ROOT/'scratch-root-arity256-cycle-witness.json').read_text())
    k=source['k']
    a=source['originalRankState']
    v=source['initialAffineWindow']
    sigma=[1+int(r==k-1)+a[r]-a[(r+1) % k] for r in range(k)]
    sums=[0]
    for z in sigma+sigma:
        sums.append(sums[-1]+z)
    rows=[]
    for q in [2*k-1,2*k-3,k+k//2,3*k-1,k+2,k+3,k+5,2*(k+1)-1]:
        quotient,length=divmod(q,k)
        weak=[]
        tight=[]
        for r in range(k):
            mass=sums[r+length]-sums[r]
            if mass<length-quotient:
                weak.append(r)
            if length and mass<length+(r+length)//k-quotient:
                tight.append(r)
        fixed=all(q+v[(r+q) % k]-v[r]>0 for r in range(k))
        assert fixed==(not tight)
        semigroup=quotient>=length
        if semigroup:
            assert fixed and not weak
        after,connector,energy=step(v,q)
        direct,paid=reference.direct_step(v,q)
        assert (after,connector)==(direct,paid)
        assert all(g+after[(r+g) % k]-after[r]>0 for g in [k,k+1,q] for r in range(k))
        suffix_moves=[]
        direct_state=direct[:]
        for g in source['word']:
            after,w,energy=step(after,g)
            direct_state,check=reference.direct_step(direct_state,g)
            assert (after,w)==(direct_state,check)
            suffix_moves.append(w)
        assert after==direct_state==[0]*k
        total=connector+sum(suffix_moves)
        row=dict(k=k,connectorGap=q,inOldTwoAnchorSemigroup=semigroup,
                 weakGuardViolations=len(weak),wholeCycleGuardViolations=len(tight),
                 firstViolatingArcs=tight[:8],sourceInitiallyFixed=fixed,
                 paidConnectorPeriodMoves=connector,paidSuffixPeriodMoves=sum(suffix_moves),
                 fullPaidPeriodMoves=total,fullMoveDensity=str(F(total,k)),
                 ratioToOriginal=str(F(total,source['cycleMoves'])),
                 sourceCycleMeanBefore=str(F(source['cycleMoves'],k)),
                 suffixPassMoves=suffix_moves,
                 scope='Same specific source only; entire connector and suffix charged.')
        rows.append(row)
        (ROOT/'scratch-root-cycle-connector-admission-lab.json').write_text(
            json.dumps(rows,indent=2),encoding='utf-8')
        print(json.dumps({key:value for key,value in row.items() if key not in
                          ['suffixPassMoves','firstViolatingArcs','scope']}),flush=True)


if __name__=='__main__':main()
