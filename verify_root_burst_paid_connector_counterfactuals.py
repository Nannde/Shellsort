"""Independent direct pair/weighted-span replay of paid source diagnostics.

No candidate constructor, fast kernel, search, or optimizer imported. This
only validates the saved specific source; it gives no all-input upper.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import hashlib
import json


def step(v,q):
    d=len(v)
    if all(q+v[(r+q) % d]-v[r]>0 for r in range(d)):
        return v[:],0,0
    g=gcd(d,q)
    length=d//g
    period=length*q
    output=[None]*d
    moves=span=0
    for root in range(g):
        phases=[(root+j*q) % d for j in range(length)]
        values=[v[a]+j*q for j,a in enumerate(phases)]
        for i in range(length):
            for j in range(i+1,length):
                delta=values[i]-values[j]
                forward=max(0,(delta+period-1)//period)
                backward=max(0,(-delta-1)//period)
                moves+=forward+backward
                span+=forward*delta-period*forward*(forward-1)//2
                span+=backward*(-delta)-period*backward*(backward+1)//2
        residues=sorted(z % period for z in values)
        assert len(set(residues))==length
        mass=sum(values)-sum(residues)
        assert mass % period==0
        offset,rotation=divmod(mass//period,length)
        sorted_values=residues[rotation:]+[z+period for z in residues[:rotation]]
        for j,a in enumerate(phases):
            output[a]=sorted_values[j]+offset*period-j*q
    assert sum(output)==sum(v)==0
    assert all(q+output[(a+q) % d]-output[a]>0 for a in range(d))
    assert span>=moves
    # This is a second exact span check, not the formula used to obtain it.
    assert sum(z*z for z in v)-sum(z*z for z in output)==2*q*span
    return output,moves,span


def cost(v,word):
    total=0
    for q in word:
        v,w,_=step(v,q)
        total+=w
    if 1 in word:
        assert v==[0]*len(v)
    return total


def main():
    root=Path(__file__).resolve().parent
    data_path=root/'scratch-root-burst-paid-connector-counterfactuals.json'
    data=json.loads(data_path.read_text())
    source=json.loads((root/'scratch-root-arity256-cycle-witness.json').read_text())
    histories=counterfactuals=0
    summaries=[]
    for config in data:
        word=list(map(int,config['gaps']))
        n=1<<config['H']
        assert word==sorted(set(word),reverse=True) and word[-1]==1
        assert all(0<q<n for q in word)
        assert F(sum(n-q for q in word),n)==F(config['scansPerN'])
        rows={row['index']:row for row in config['rows']}
        v=source['initialAffineWindow'][:]
        checkpoints=[]
        fees=[]
        for j,q in enumerate(word):
            checkpoints.append(v[:])
            v,w,span=step(v,q)
            fees.append(w)
            histories+=1
            if w:
                row=rows[j]
                assert row['q']==str(q) and (w,span)==(row['passMoves'],row['passRankSpanSum'])
            else:
                assert j not in rows
        assert v==[0]*len(v) and sum(fees)==config['wholePeriodMoves']
        for j,row in rows.items():
            skipped=cost(checkpoints[j][:],word[j+1:])
            paid=sum(fees[j:])
            assert skipped==row['suffixIfSkipped'] and paid==row['paidPassAndSuffix']
            saving=skipped-paid
            capacity=2*(row['passRankSpanSum']-row['passMoves'])
            assert saving==row['actualPaidSaving'] and capacity==row['rankSpanSavingCapacity']
            assert saving<=capacity
            if row['allNumericalAdjacent']:
                assert row['passRankSpanSum']==row['passMoves'] and saving<=0
            counterfactuals+=1
        beneficial=sorted((row for row in rows.values() if row['actualPaidSaving']>0),
                          key=lambda row:row['actualPaidSaving'],reverse=True)
        harmful=[row for row in rows.values() if row['actualPaidSaving']<0]
        neutral=[row for row in rows.values() if row['actualPaidSaving']==0]
        assert (len(beneficial),len(harmful),len(neutral))==(
            config['beneficialPassCount'],config['harmfulPassCount'],config['neutralPassCount'])
        summaries.append(dict(H=config['H'],wholePeriodMoves=sum(fees),
                              wholeMovesPerN=str(F(sum(fees),len(v))),
                              beneficial=len(beneficial),harmful=len(harmful),neutral=len(neutral),
                              bestIndividualDeletionComparisons=beneficial[:3],
                              scope='Deletion effects are evaluated separately and cannot be added.'))
        print(json.dumps({k:v for k,v in summaries[-1].items()
                          if k!='bestIndividualDeletionComparisons'}),flush=True)
    audit=dict(scope='Exact periodic source diagnostics, no finite-array/all-input upper.',
               directActualCheckpointPasses=histories,independentDeleteOneTests=counterfactuals,
               weightedRankSpanChecks='Direct positive arithmetic sums and independent energy equality',
               sourceDataSHA256=hashlib.sha256(data_path.read_bytes()).hexdigest(),summaries=summaries)
    (root/'scratch-root-burst-paid-connector-counterfactuals-audit.json').write_text(
        json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='summaries'}))


if __name__=='__main__':main()
