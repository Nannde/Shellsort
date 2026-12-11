"""Put each costly state in an actual legal rank cycle, never sum maxima.

A cycle increments each original color once; its honest period-k affine
source executes the full word. Periodic density is a lower witness only.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('rank_probe',ROOT/'scratch-root-uniform-slack-marker-probe.py')
probe=importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)


def normalized(a):
    low=min(a)
    return tuple(z-low for z in a)


def source_for_cycle(a,colors):
    k=len(a)
    p=k+1
    assert sorted(colors)==list(range(k))
    order=[0]*k
    for j,color in enumerate(colors):
        order[color]=j
    v=[order[r]-r-k*a[r]+sum(a) for r in range(k)]
    assert sum(v)==0 and len({(r+v[r]) % k for r in range(k)})==k
    assert all(p+v[(r+p) % k]-v[r]>0 for r in range(k))
    return v


def main():
    samples=json.loads((ROOT/'scratch-root-slack-variance-adversary-search.json').read_text())
    output=[]
    for row in samples:
        k=row['k']
        a=tuple(row['state'])
        colors=list(range(k))
        counts=list(a)
        assert row['slack'][-1]>=1
        rank_fees=[]
        for color in colors:
            counts[color]+=1
            assert all(counts[(r+k+1) % k]<=counts[r]+(r+k+1)//k for r in range(k))
            counts[color]-=1
            fee,_=probe.fee(counts,color)
            rank_fees.append(fee)
            counts[color]+=1
        assert normalized(counts)==a
        v=source_for_cycle(a,colors)
        cap=max(map(abs,v))
        initial=v[:]
        stage=[]
        for q in range(k-1,0,-1):
            v,moves,energy=step(v,q)
            stage.append(moves)
        assert v==[0]*k
        assert sum(stage)==sum(rank_fees)
        cycle_density=F(sum(stage),k)
        r=dict(k=k,p=k+1,word=list(range(k-1,0,-1)),cycleColors=colors,
               originalRankState=a,initialAffineWindow=initial,sourceCap=cap,
               pointwiseFee=row['fee'],pointwiseVarianceResidual=row['bestVarianceResidual'],
               rankCycleFees=rank_fees,stagePeriodMoves=stage,
               cycleMoves=sum(stage),cycleLength=k,cycleMovesPerN=str(cycle_density),
               cycleDensityToK=str(cycle_density/k),
               scope='Specific honest closed rank orbit, no maximum or all-input upper.')
        output.append(r)
        (ROOT/'scratch-root-slack-marker-legal-cycle-probe.json').write_text(
            json.dumps(output,indent=2),encoding='utf-8')
        print(json.dumps({key:value for key,value in r.items() if key in
                          ['k','pointwiseFee','pointwiseVarianceResidual','cycleMovesPerN','cycleDensityToK']}),flush=True)


if __name__=='__main__':main()
