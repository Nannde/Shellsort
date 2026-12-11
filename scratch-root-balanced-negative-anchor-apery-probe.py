"""Exact all-old-gap quotient genus before balanced pre-burst anchors.

One-pass all-input uppers only; no exact worst cost or full-word upper.
"""
from fractions import Fraction as F
from pathlib import Path
import heapq
import importlib.util
import json

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('balanced_readonly',ROOT/'scratch-root-balanced-burst-candidate.py')
balanced=importlib.util.module_from_spec(spec);spec.loader.exec_module(balanced)


def main():
    output=[]
    for H,b in [(64,12),(64,16),(128,12),(128,16),(256,11),(256,16),(512,14),(1024,16)]:
        n=1<<H;word,params=balanced.candidate(n);m=1<<b;q=m-1;cut=word.index(q);old=word[:cut]
        assert (H-b)%params['K']==0 and m in old and 2*m-1 in old
        ceiling=(m-1)*(2*m-1);edges={}
        for gap in old:
            r=gap%m
            if r and gap<=ceiling:edges[r]=min(gap,edges.get(r,gap))
        distances=[None]*m;parents=[None]*m;distances[0]=0;todo=[(0,0)]
        while todo:
            length,r=heapq.heappop(todo)
            if distances[r]!=length:continue
            for s,gap in edges.items():
                t=(r+s)%m;new=length+gap
                if distances[t] is None or new<distances[t]:
                    distances[t]=new;parents[t]=(r,gap);heapq.heappush(todo,(new,t))
        assert None not in distances and max(distances)<=ceiling
        assert all(x%m==r for r,x in enumerate(distances))
        # <m,2m-1> already makes all quotient lags>=m ordered.
        holes=[ell for ell in range(1,m) if ell*q<distances[(-ell)%m]]
        genus=len(holes);scans=sum(n-gap for gap in word)
        row=dict(H=H,b=b,n=str(n),m=m,q=q,K=params['K'],R=params['R'],
                 actualPrefixLength=cut,oldWord=list(map(str,old)),effectiveEdges=[[r,str(g)] for r,g in edges.items()],
                 aperyValues=list(map(str,distances)),parents=[None if a is None else [a[0],str(a[1])] for a in parents],
                 quotientGenus=genus,quotientHoles=holes,allInputStageMovesUpper=str(n*genus//2),
                 upperMovesPerN=str(F(genus,2)),upperToWholeScans=str(F(n*genus//2,scans)),
                 stageScan=n-q,wholeScans=str(scans),genusToSampleCount=str(F(genus,params['R'])),
                 scope='Exact quotient semigroup genus and all-input one-pass upper at one genuine checkpoint; earlier prefix unpaid.')
        output.append(row)
        (ROOT/'scratch-root-balanced-negative-anchor-apery-probe.json').write_text(json.dumps(output,indent=2),encoding='utf-8')
        print(json.dumps({k:v for k,v in row.items() if k not in ['oldWord','effectiveEdges','aperyValues','parents','quotientHoles','n']}),flush=True)


if __name__=='__main__':main()
