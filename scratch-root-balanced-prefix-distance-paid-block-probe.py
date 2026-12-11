"""One prefix-fixed nonlinear source through a full actual paid block.

Frozen constructor/kernel imported read-only. This is a source diagnostic,
not an all-input block upper, static stage-price lower, or final theorem.
"""
from pathlib import Path
from fractions import Fraction as F
import importlib.util
import heapq
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('balanced_readonly',ROOT/'scratch-root-balanced-burst-candidate.py')
balanced=importlib.util.module_from_spec(spec);spec.loader.exec_module(balanced)


def distance(d,old):
    edges={}
    for g in old:
        s=g%d
        if s:edges[s]=min((g-1)//d,edges.get(s,(g-1)//d))
    D=[None]*d;D[0]=0;todo=[(0,0)]
    while todo:
        cost,r=heapq.heappop(todo)
        if D[r]!=cost:continue
        for s,w in edges.items():
            z=(r-s)%d;new=cost+w
            if D[z] is None or new<D[z]:D[z]=new;heapq.heappush(todo,(new,z))
    assert None not in D
    return D,edges


def main():
    outputs=[]
    for H,b in [(64,12),(64,16),(128,12),(128,16),(256,11),(256,16),(512,14),(1024,16)]:
        n=1<<H;word,params=balanced.candidate(n);K,R=params['K'],params['R']
        assert (H-b)%K==0
        q=(1<<b)-1;d=1<<(b-1);start=word.index(q)
        end=word.index((1<<(b-K))-1) if b>K else len(word)
        D,edges=distance(d,word[:start]);S=sum(D)
        source=[d*f-S for f in D]
        assert max(map(abs,source))<=n//8
        for g in word[:start]:
            assert all(g+source[(r+g)%d]-source[r]>0 for r in range(d))
        v=source[:];fees=[];spanfees=[]
        for g in word:
            v,w,a=step(v,g);fees.append(w);spanfees.append(a)
        assert v==[0]*d and all(w==0 for w in fees[:start])
        paid=sum(fees[start:end]);target=fees[start];whole=sum(fees)
        row=dict(H=H,b=b,d=d,parameters=params,word=list(map(str,word)),start=start,end=end,
                 sourceF=list(map(str,D)),edges=[[s,str(w)] for s,w in edges.items()],
                 sourceCap=str(max(map(abs,source))),periodicFees=list(map(str,fees)),
                 periodicRankSpanFees=list(map(str,spanfees)),blockPasses=end-start,
                 actualTargetDensity=str(F(target,d)),actualBlockDensity=str(F(paid,d)),
                 actualWholeDensity=str(F(whole,d)),blockDensityToR=str(F(paid,d*R)),
                 blockDensityToOwnScans=str(F(paid,d)/F(sum(n-g for g in word[start:end]),n)),
                 wholeDensityToScans=str(F(whole,d)/F(sum(n-g for g in word),n)),
                 scope='ONE complete prefix-fixed original periodic trajectory per row, including paid actual block; no all-input upper or finite whole-cost equality.')
        outputs.append(row)
        (ROOT/'scratch-root-balanced-prefix-distance-paid-block-probe.json').write_text(json.dumps(outputs,indent=2),encoding='utf-8')
        print(json.dumps({key:row[key] for key in ['H','b','d','blockPasses','actualTargetDensity','actualBlockDensity','blockDensityToR','wholeDensityToScans']}),flush=True)


if __name__=='__main__':main()
