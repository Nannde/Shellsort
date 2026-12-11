"""Exact source-specific paid delete-one-pass diagnostics for the burst word.

Each comparison starts at the same checkpoint from an honest whole word.
Different single-pass deletions are not summed into a modified-word bound.
Periodic densities are not finite-array uppers or all-input statements.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('candidate_readonly',ROOT/'scratch-root-burst-gap-candidate-experiment.py')
candidate=importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)


def cost(v,word):
    total=0
    for q in word:
        v,w,span=step(v,q)
        total+=w
    if 1 in word:
        assert v==[0]*len(v)
    return total


def main():
    source=json.loads((ROOT/'scratch-root-arity256-cycle-witness.json').read_text())
    results=[]
    for H in [64,128,256]:
        n=1<<H
        word,params=candidate.candidate(n)
        v=source['initialAffineWindow'][:]
        d=len(v)
        assert 64*(len(word)+1)*max(map(abs,v))<=n
        checkpoints=[]
        fees=[]
        spans=[]
        for q in word:
            checkpoints.append(v[:])
            v,w,a=step(v,q)
            assert a>=w
            fees.append(w)
            spans.append(a)
        assert v==[0]*d
        suffix=[0]*(len(word)+1)
        for i in range(len(word)-1,-1,-1):
            suffix[i]=suffix[i+1]+fees[i]
        rows=[]
        for j,q in enumerate(word):
            if not fees[j]:
                continue
            baseline_without=cost(checkpoints[j][:],word[j+1:])
            paid_with=fees[j]+suffix[j+1]
            saving=baseline_without-paid_with
            capacity=2*(spans[j]-fees[j])
            assert saving<=capacity
            if spans[j]==fees[j]:
                assert saving<=0
            row=dict(index=j,q=str(q),passMoves=fees[j],passRankSpanSum=spans[j],
                     suffixIfSkipped=baseline_without,paidPassAndSuffix=paid_with,
                     actualPaidSaving=saving,rankSpanSavingCapacity=capacity,
                     allNumericalAdjacent=spans[j]==fees[j],
                     positiveSavingFraction=None if capacity==0 else str(F(max(0,saving),capacity)))
            rows.append(row)
        result=dict(H=H,period=d,wordPasses=len(word),wholePeriodMoves=sum(fees),
                    wholeMovesPerN=str(F(sum(fees),d)),
                    scansPerN=str(F(sum(n-q for q in word),n)),gaps=list(map(str,word)),
                    rows=rows,beneficialPassCount=sum(r['actualPaidSaving']>0 for r in rows),
                    harmfulPassCount=sum(r['actualPaidSaving']<0 for r in rows),
                    neutralPassCount=sum(r['actualPaidSaving']==0 for r in rows),
                    allAdjacentPassCount=sum(r['allNumericalAdjacent'] for r in rows),
                    scope='Each delete-one test uses same actual prestate; do not sum independent savings.')
        results.append(result)
        (ROOT/'scratch-root-burst-paid-connector-counterfactuals.json').write_text(
            json.dumps(results,indent=2),encoding='utf-8')
        print(json.dumps({key:value for key,value in result.items() if key not in ['gaps','rows','scansPerN']}),flush=True)


if __name__=='__main__':main()
