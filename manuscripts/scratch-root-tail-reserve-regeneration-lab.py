"""Mutable whole-pass probe for extending the §364 tail reserve.

Literal insertion only. No theorem is inferred from finite extrema.
"""
from itertools import permutations
from pathlib import Path
import json
import random


def step(x,q):
    y=list(x);w=0
    for i in range(q,len(y)):
        v=y[i];j=i
        while j>=q and y[j-q]>v:
            y[j]=y[j-q];j-=q;w+=1
        y[j]=v
    return y,w


def tail(x):
    y,r=step(x,2);_,s=step(y,1)
    return r+s


def main():
    rows=[]
    for k in [1,2]:
        n=4*k;best={};total=0
        for x in permutations(range(n)):
            if not all(x[i]<x[i+g] for g in [2*k,2*k+1] for i in range(n-g)):continue
            before=tail(x);total+=1
            for q in range(1,n):
                y,w=step(x,q)
                if not w:continue
                gain=tail(y)-before
                score=(gain/w,gain,-w)
                if q not in best or score>best[q]['score']:
                    best[q]=dict(score=score,q=q,original=list(x),output=y,moves=w,
                                 tailBefore=before,tailAfter=tail(y),gain=gain)
        row=dict(k=k,compatibleInputs=total,best=list(best.values()));rows.append(row)
        print(json.dumps(row),flush=True)
    Path('scratch-root-tail-reserve-regeneration-lab.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')


def one_move_source(k,q,i,rng):
    n=4*k;j=i+q
    pred=[set() for _ in range(n)]
    for g in [2*k,2*k+1,q]:
        for t in range(n-g):
            if g==q and t==i:continue
            pred[t+g].add(t)
    pred[i].add(j)
    if i>=q:pred[j].add(i-q)
    if j+q<n:pred[j+q].add(i)
    remain=set(range(n));selected=set();x=[None]*n
    for rank in range(n):
        choices=[v for v in sorted(remain) if pred[v]<=selected]
        assert choices
        v=rng.choice(choices);x[v]=rank;selected.add(v);remain.remove(v)
    return x


def scan_single():
    rng=random.Random(365061);rows=[]
    for k in [2,3,4,6,8,12,16,24,32]:
        n=4*k;best=None
        for q in sorted(set([3,2*k-1,2*k+3,n-1])):
            if not 0<q<n:continue
            for _ in range(120):
                i=rng.randrange(n-q);x=one_move_source(k,q,i,rng);y,w=step(x,q)
                assert w==1
                gain=tail(y)-tail(x)
                if best is None or gain>best['gain']:
                    best=dict(k=k,q=q,i=i,original=x,output=y,moves=w,
                              gain=gain,tailBefore=tail(x),tailAfter=tail(y))
        rows.append(best);print(json.dumps({z:best[z] for z in ['k','q','i','gain','tailBefore','tailAfter']}),flush=True)
    Path('scratch-root-tail-single-move-regeneration-lab.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')


def scan_gate_search():
    rng=random.Random(365062);rows=[]
    for k in [4,8,16,32]:
        n=4*k;q=2*k-1
        # Generate unrestricted extensions of the TWO old gaps, with actual
        # prefix sharing. Optimize only the original compatible input.
        pred=[set() for _ in range(n)]
        for g in [2*k,2*k+1]:
            for i in range(n-g):pred[i+g].add(i)
        best=None
        for restart in range(4):
            selected=set();remain=set(range(n));seq=[]
            for rank in range(n):
                v=rng.choice([t for t in sorted(remain) if pred[t]<=selected])
                seq.append(v);selected.add(v);remain.remove(v)
            def evaluate(word):
                x=[None]*n
                for rank,site in enumerate(word):x[site]=rank
                y,w=step(x,q)
                return tail(y)-tail(x),x,y,w
            gain,x,y,w=evaluate(seq)
            for iteration in range(1600):
                j=rng.randrange(n-1);u,v=seq[j:j+2]
                if u in pred[v] or v in pred[u]:continue
                seq[j],seq[j+1]=v,u
                newer,xx,yy,ww=evaluate(seq)
                if newer>=gain or rng.random()<0.015:
                    gain,x,y,w=newer,xx,yy,ww
                else:seq[j],seq[j+1]=u,v
                if best is None or gain>best['gain']:
                    best=dict(k=k,q=q,gain=gain,scans=n-q,moves=w,original=x,output=y,
                              iterationsPerRestart=1600,restarts=4)
        rows.append(best);print('scan-gate',json.dumps({z:best[z] for z in ['k','q','gain','scans','moves']}),flush=True)
    Path('scratch-root-tail-scan-gate-search.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')


if __name__=='__main__':
    main()
    scan_single()
    scan_gate_search()
