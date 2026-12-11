"""Independent exact physical-set and literal-rank replay of sampled gaps.

No probe/old-map/optimizer imports. Establishes concrete counterexamples,
not an average-cost or all-word lower. The full goal remains open.
"""
from fractions import Fraction as F
from pathlib import Path
import json


def legal(a,p):
    k=len(a)
    return all(a[(r+p) % k]<=a[r]+(r+p)//k for r in range(k))


def physical_fee(a,color):
    k=len(a)
    low={r+k*j for r,count in enumerate(a) for j in range(count)}
    marker=color+k*a[color]
    rows=[]
    for q in range(k-1,0,-1):
        charge=sum(x>marker and x % q==marker % q for x in low)
        rows.append(charge)
        out=set()
        plus=set()
        for r in range(q):
            count=sum(x % q==r for x in low)
            out.update(r+q*j for j in range(count))
            plus.update(r+q*j for j in range(count+int(marker % q==r)))
        delta=plus-out
        assert out<=plus and len(delta)==1
        marker=next(iter(delta))
        low=out
    return sum(rows),rows


def original(a,color):
    k=len(a)
    low={r+k*j for r,count in enumerate(a) for j in range(count)}
    marker=color+k*a[color]
    n=max(low | {marker})+1
    x=[None]*n
    for rank,site in enumerate(sorted(low)):
        x[site]=rank
    markerrank=len(low)
    x[marker]=markerrank
    next_rank=markerrank+1
    for i in range(n):
        if x[i] is None:
            x[i]=next_rank
            next_rank+=1
    assert next_rank==n and sorted(x)==list(range(n))
    assert all(x[i]<x[i+q] for q in [k,k+1] for i in range(n-q))
    return x,markerrank


def literal_marker(x,markerrank,k):
    a=x[:]
    total=cost=0
    marker_rows=[]
    for q in range(k-1,0,-1):
        w=c=marker_fee=0
        for i in range(q,len(a)):
            key,j=a[i],i
            while j>=q:
                c+=1
                if a[j-q]<key:
                    break
                if a[j-q]==markerrank:
                    marker_fee+=1
                a[j]=a[j-q]
                j-=q
                w+=1
            a[j]=key
        assert all(a[i]<a[i+g] for g in [k,k+1] for i in range(len(a)-g))
        total+=w
        cost+=c
        marker_rows.append(marker_fee)
    assert a==list(range(len(a)))
    return total,cost,marker_rows


def main():
    root=Path(__file__).resolve().parent
    probes=json.loads((root/'scratch-root-uniform-slack-marker-probe.json').read_text())
    rows=[]
    for row in probes:
        k,p=row['k'],row['p']
        if k not in [24,64,96,128]:
            continue
        a=tuple(row['witness']['state'])
        color=row['witness']['color']
        assert legal(a,p)
        b=list(a)
        b[color]+=1
        assert legal(b,p)
        fee,stages=physical_fee(a,color)
        assert fee==row['witness']['fee'] and stages==row['witness']['stageFees']
        x,markerrank=original(a,color)
        moves,comparisons,marker_rows=literal_marker(x,markerrank,k)
        assert marker_rows==stages
        delta=F(sum(a),k)-a[color]-F(color,k)
        residual=fee-delta
        rows.append(dict(k=k,p=p,n=len(x),state=list(a),color=color,
                         markerRank=markerrank,exactMarkerFee=fee,stageMarkerFees=stages,
                         totalWholeInputMoves=moves,totalWholeInputComparisons=comparisons,
                         fullInputMoveDensity=str(F(moves,len(x))),
                         particles=p,feeExceedsParticleCount=fee>p,
                         quadraticPotentialIncrement=str(delta),
                         amortizedResidual=str(residual),
                         rejectsRateKVarianceGate=residual>k,
                         scope='One actual rank edge; not a graph cycle mean or global complexity lower.'))
    assert next(row for row in rows if row['k']==24)['feeExceedsParticleCount']
    assert next(row for row in rows if row['k']==64)['rejectsRateKVarianceGate']
    assert next(row for row in rows if row['k']==96)['rejectsRateKVarianceGate']
    out=dict(scope='Counterexamples to two proposed pointwise gates, no all-input cost upper or matching lower.',
             sourceFile='scratch-root-uniform-slack-marker-probe.json',rows=rows)
    (root/'scratch-root-slack-marker-cap-counterexamples-audit.json').write_text(
        json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps([{key:value for key,value in row.items() if key not in ['state','stageMarkerFees']}
                      for row in rows]))


if __name__=='__main__':main()
