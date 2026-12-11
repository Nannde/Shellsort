"""Periodic diagnostic on whole known sources; no finite cost equality.

Tests burst-sized cuts AFTER negative anchors, with actual source initialized
once. Frozen candidate/kernel imported read-only. No old evidence is changed.
"""
from pathlib import Path
from fractions import Fraction as F
import importlib.util
import json
from scratch_root_fast_affine_pass import step

spec=importlib.util.spec_from_file_location('balanced','scratch-root-balanced-burst-candidate.py')
balanced=importlib.util.module_from_spec(spec);spec.loader.exec_module(balanced)


def tail(v):
    y,r,_=step(v,2);z,s,_=step(y,1)
    assert z==[0]*len(v)
    return F(r+s,len(v))


def sources():
    old=json.loads(Path('scratch-root-balanced-burst-paid-block-probe.json').read_text())
    for r in old:
        if r['d']>1024:continue
        yield dict(H=r['H'],name=r['name'],v=list(map(int,r['initialWindow'])))
    distance=json.loads(Path('scratch-root-balanced-prefix-distance-paid-block-probe.json').read_text())
    for r in distance:
        if (r['H'],r['b']) not in [(64,12),(256,11)]:continue
        D=list(map(int,r['sourceF']));S=sum(D);d=len(D)
        yield dict(H=r['H'],name=f"distance-b{r['b']}",v=[d*a-S for a in D])


def main():
    rows=[]
    for c in sources():
        H=c['H'];N=1<<H;v=c['v'][:];d=len(v);gaps,par=balanced.candidate(N);K=par['K'];R=par['R']
        # First cut is the negative anchor at the next sampled burst scale.
        # Subsequent blocks include all true connectors until the next cut.
        cuts={((1<<(H-j))-1):(1<<(H-j)) for j in range(K,H,K)}
        cuts[1]=1
        beforeT=tail(v);scale=N;start=0;W=0;blocks=[];fees=[];total=F(0)
        for index,q in enumerate(gaps):
            v,w,_=step(v,q);W+=w;fees.append(w)
            if q not in cuts:continue
            afterScale=cuts[q];afterT=tail(v);P=index-start+1
            price=F(W,d)+afterT/afterScale-beforeT/scale
            total+=price
            blocks.append(dict(start=start,end=index+1,entryScale=str(scale),exitScale=str(afterScale),
                               movesPerN=str(F(W,d)),entryTailPerN=str(beforeT),exitTailPerN=str(afterT),
                               passes=P,pricePerN=str(price),priceToPasses=str(price/P)))
            beforeT=afterT;scale=afterScale;start=index+1;W=0
        assert start==len(gaps) and v==[0]*d and scale==1
        assert total==F(sum(fees),d)-tail(c['v'])/N
        worst=max(blocks,key=lambda r:F(r['priceToPasses']))
        row=dict(H=H,name=c['name'],d=d,K=K,R=R,sourceWindow=list(map(str,c['v'])),
                 word=list(map(str,gaps)),perPassMoves=list(map(str,fees)),
                 initialTailPerN=str(tail(c['v'])),wholeMovesPerN=str(F(sum(fees),d)),
                 maxBlockPriceToPasses=worst['priceToPasses'],blocks=blocks,
                 scope='Known periodic source, entire actual word; no all-input gate or finite fee equality.')
        rows.append(row)
        Path('scratch-root-balanced-negative-cut-normalized-tail-probe.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
        print(json.dumps({key:row[key] for key in ['H','name','d','K','R','wholeMovesPerN','maxBlockPriceToPasses']}),flush=True)


if __name__=='__main__':main()
