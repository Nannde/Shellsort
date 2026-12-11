"""Track normalized steep runs on actual selected source orbits.

Rank residue labels are retained in every output. No replacement by a new
shortest-distance source after the initial checkpoint.
"""
from pathlib import Path
import importlib.util
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('source_probe',ROOT/'scratch-root-burst-prefix-distance-source.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)


def runs(v,q):
    d=len(v)
    steep=[v[a]-v[(a-1)%d]>q for a in range(d)]
    assert not all(steep)
    cut=steep.index(False);length=0;ls=[]
    for j in range(1,d):
        if steep[(cut+j)%d]:length+=1
        else:ls.append(length);length=0
    ls.append(length)
    assert sum(l+1 for l in ls)==d
    return sum(l*(l+1)//2 for l in ls),max(ls),sum(steep)


def stoploss(v,q):
    return sum(max(v[a]-v[(a-1)%len(v)]-q,0) for a in range(len(v)))


def main():
    selected=json.loads((ROOT/'scratch-root-burst-prefix-distance-source.json').read_text())['rows']
    rows=[]
    for record in selected:
        H,d=record['H'],record['d'];Q,params=p.p.candidate_module.candidate(1<<H)
        t=record['chosen']['index'];D,_=p.distances(d,Q[:t]);v=[d*a-sum(D) for a in D]
        stages=[]
        last=None;births=0;previous=None;previousq=None
        scaleBirths=actualPositive=actualNegative=0
        for j,q in enumerate(Q):
            if q%d==d-1:
                before,maxrun,count=runs(v,q)
                atOld=0 if previous is None else runs(previous,q)[0]
                oldStop=None if previous is None else stoploss(previous,q)
                beforeStop=stoploss(v,q)
                if oldStop is not None:
                    assert beforeStop<=oldStop
                    assert beforeStop<=d*(previousq-q)
                scaleBirths+=atOld
                change=before-atOld
                actualPositive+=max(change,0);actualNegative+=max(-change,0)
                if last is not None and before>last:births+=before-last
                new,L,S=step(v,q)
                after,_,_=runs(new,q)
                assert after==0 and before<=L
                stages.append(dict(index=j,q=str(q),beforeSteepRunPairs=before,
                                   afterSteepRunPairs=after,longestRun=maxrun,
                                   steepEdges=count,actualMoves=L))
                stages[-1].update(scaleOnlyActivation=atOld,
                                  interveningActualChange=change,
                                  oldCheckpointStopLossAtNextScale=None if oldStop is None else str(oldStop),
                                  actualEntryStopLoss=str(beforeStop),
                                  previousNegativeGap=None if previousq is None else str(previousq))
                last=after;v=new;previous=new[:];previousq=q
            else:v,L,S=step(v,q)
        assert v==[0]*d
        row=dict(H=H,d=d,sourceIndex=t,negativeAnchors=stages,
                 grossNormalizedSteepPairBirths=births,
                 scaleOnlyActivation=scaleBirths,
                 interveningPositive=actualPositive,interveningNegative=actualNegative,
                 sourceMoves=sum(z['actualMoves'] for z in stages))
        rows.append(row)
        print(json.dumps({k:v for k,v in row.items() if k!='negativeAnchors'}),flush=True)
    (ROOT/'scratch-root-burst-slope-rebirth-probe.json').write_text(
        json.dumps(dict(rows=rows,scope='True orbit steep-run activation at changing scales, not a monotone potential.'),indent=2),encoding='utf-8')


if __name__=='__main__':main()
