"""Whole original inputs grouped between pre-burst negative anchors.

Exact original-label chain action; scalar block bounds are diagnostics only.
Frozen affine kernel imported read-only; no registered bytes modified.
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
from scratch_root_fast_affine_pass import step

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('balanced_readonly',ROOT/'scratch-root-balanced-burst-candidate.py')
balanced=importlib.util.module_from_spec(spec);spec.loader.exec_module(balanced)


def inverse(v):
    d=len(v);u=[None]*d
    for r,a in enumerate(v):
        residue=(r+a)%d
        assert u[residue] is None
        u[residue]=-a
    return u


def sources():
    rows=[]
    for c in json.loads((ROOT/'scratch-root-burst-hierarchical-paid-source-probe.json').read_text()):
        for name in ['increasing','gray']:
            source=next(r for r in c['rows'] if r['name']==name)
            values=list(map(int,source['sourceF']));d=c['d']
            rows.append(dict(H=c['H'],d=d,name='hierarchical-'+name,
                             v=[d*a-sum(values) for a in values]))
    for c in json.loads((ROOT/'scratch-root-balanced-burst-coherent-probe.json').read_text()):
        if c['H'] not in [64,128,256]:continue
        d=c['d'];A=int(c['initialSlope'])
        rows.append(dict(H=c['H'],d=d,name='coherent-ramp',v=[A*(2*a-(d-1))//2 for a in range(d)]))
    return rows


def main():
    results=[]
    for c in sources():
        H,d=c['H'],c['d'];n=1<<H;word,params=balanced.candidate(n);K,R=params['K'],params['R']
        startpoints=[0]+[word.index((1<<(H-j))-1) for j in range(K,H,K)]
        startpoints=sorted(set(startpoints))+[len(word)]
        v=c['v'][:];u=inverse(v);initial=v[:];groups=[];allW=allS=0;fees=[]
        for start,end in zip(startpoints,startpoints[1:]):
            entry=v[:];orig=u[:];up=[F(0)]*d;down=[F(0)]*d;W=S=0;actions=[]
            for index in range(start,end):
                q=word[index];v,w,s=step(v,q);now=inverse(v)
                chain_steps=[]
                for a,(old,new) in enumerate(zip(u,now)):
                    assert (new-old)%q==0
                    delta=F(new-old,q)
                    chain_steps.append(abs(delta))
                    up[a]+=max(F(0),delta);down[a]+=max(F(0),-delta)
                action=sum(chain_steps)
                assert w<=action<=2*w
                actions.append(dict(index=index,q=str(q),moves=str(w),rankSpan=str(s),chainAction=str(action)))
                fees.append(w);W+=w;S+=s;u=now
            action=sum(up)+sum(down)
            signed=sum(abs(a-b) for a,b in zip(up,down));returns=sum(min(a,b) for a,b in zip(up,down))
            assert action==signed+2*returns
            scans=sum(n-q for q in word[start:end])
            row=dict(startIndex=start,endIndex=end,passes=end-start,
                     movesPerN=str(F(W,d)),chainActionPerN=str(action/d),
                     signedWeightedActionPerN=str(signed/d),weightedReturnPerN=str(returns/d),
                     moveToOwnScans=str(F(W,d)/F(scans,n)),
                     moveToRPlusK=str(F(W,d*(R+K))),
                     entryCap=str(max(map(abs,entry))),exitCap=str(max(map(abs,v))),
                     originalKeyNetDisplacementPerN=str(F(sum(abs(a-b) for a,b in zip(orig,u)),d)),stages=actions)
            groups.append(row);allW+=W;allS+=S
        assert v==[0]*d and allW==sum(fees)
        selected=max(groups,key=lambda g:F(g['moveToOwnScans']))
        result=dict(H=H,d=d,name=c['name'],word=list(map(str,word)),parameters=params,
                    initialWindow=list(map(str,initial)),periodicMovesPerN=str(F(allW,d)),
                    wholeMoveToScans=str(F(allW,d)/F(sum(n-q for q in word),n)),
                    largestBlockMoveToOwnScans=selected['moveToOwnScans'],selectedBlockStart=selected['startIndex'],groups=groups,
                    scope='One original periodic history and exact original-label group action; no uniform group or whole-input upper.')
        results.append(result)
        (ROOT/'scratch-root-balanced-burst-paid-block-probe.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
        print(json.dumps({k:v for k,v in result.items() if k not in ['word','parameters','initialWindow','groups']}),flush=True)


if __name__=='__main__':main()
