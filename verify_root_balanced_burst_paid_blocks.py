"""Independent direct original-label block-action replay on saved sources.

No candidate, affine kernel, discovery or frozen verifier imported. Seven
histories fully replayed; two larger histories only first-active-pass replay.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import hashlib
import json
import random


def construct(n):
    H=(n-1).bit_length();K=1
    while (K+1)*(1<<(K+1))<=H:K+=1
    R=(H+K-1)//K;rng=random.Random(345061+n*1000003);gaps={1}
    for j in range(H):
        m=1<<(H-j)
        for q in [m,m-1]:
            if 0<q<n:gaps.add(q)
        if j%K:continue
        width=m//2;count=min(R,width)
        for t in range(count):
            q=rng.randrange(width+t*width//count,width+(t+1)*width//count)
            if q<n:gaps.add(q)
    return sorted(gaps,reverse=True),H,K,R


def direct(v,q):
    d=len(v)
    if all(q+v[(r+q)%d]-v[r]>0 for r in range(d)):return v[:],0,0
    length=d//gcd(d,q);P=length*q;out=[None]*d;W=S=0
    for root in range(gcd(d,q)):
        indices=[(root+j*q)%d for j in range(length)]
        keys=[v[a]+j*q for j,a in enumerate(indices)]
        for i in range(length):
            for j in range(i+1,length):
                delta=keys[i]-keys[j]
                f=max(0,(delta+P-1)//P);b=max(0,(-delta-1)//P)
                W+=f+b
                S+=f*delta-P*f*(f-1)//2-b*delta-P*b*(b+1)//2
        residues=sorted(x%P for x in keys);mass=sum(keys)-sum(residues)
        assert len(set(residues))==length and mass%P==0
        common,rotation=divmod(mass//P,length)
        order=residues[rotation:]+[x+P for x in residues[:rotation]]
        for j,a in enumerate(indices):out[a]=order[j]+common*P-j*q
    assert sum(v)==sum(out)==0 and S>=W
    assert sum(x*x for x in v)-sum(x*x for x in out)==2*q*S
    return out,W,S


def inverse(v):
    d=len(v);u=[None]*d
    for r,x in enumerate(v):
        a=(r+x)%d
        assert u[a] is None
        u[a]=-x
    assert None not in u
    return u


def main():
    root=Path(__file__).resolve().parent
    path=root/'scratch-root-balanced-burst-paid-block-probe.json'
    data=json.loads(path.read_text())
    complete=directpasses=firstpasses=metadata=labels=0;rows=[]
    for c in data:
        n=1<<c['H'];d=c['d'];word,H,K,R=construct(n)
        assert word==list(map(int,c['word']))
        assert (H,K,R)==(c['H'],c['parameters']['K'],c['parameters']['R'])
        expected_starts=sorted(set([0]+[word.index((1<<(H-j))-1) for j in range(K,H,K)]))+[len(word)]
        assert [(g['startIndex'],g['endIndex']) for g in c['groups']]==list(zip(expected_starts,expected_starts[1:]))
        for g in c['groups']:
            start,end=g['startIndex'],g['endIndex']
            assert g['passes']==end-start
            assert [s['index'] for s in g['stages']]==list(range(start,end))
            assert [int(s['q']) for s in g['stages']]==word[start:end]
            moves=sum(int(s['moves']) for s in g['stages'])
            action=sum(F(s['chainAction']) for s in g['stages'])
            assert moves<=action<=2*moves
            assert F(moves,d)==F(g['movesPerN']) and action/d==F(g['chainActionPerN'])
            assert F(g['chainActionPerN'])==F(g['signedWeightedActionPerN'])+2*F(g['weightedReturnPerN'])
            scans=sum(n-q for q in word[start:end])
            assert F(moves,d)/F(scans,n)==F(g['moveToOwnScans'])
            assert F(moves,d*(R+K))==F(g['moveToRPlusK'])
            metadata+=1
        assert sum(F(g['movesPerN']) for g in c['groups'])==F(c['periodicMovesPerN'])
        assert F(c['periodicMovesPerN'])/F(sum(n-q for q in word),n)==F(c['wholeMoveToScans'])
        selected=max(c['groups'],key=lambda g:F(g['moveToOwnScans']))
        assert selected['moveToOwnScans']==c['largestBlockMoveToOwnScans']
        v=list(map(int,c['initialWindow']));u=inverse(v)
        full=d<=1024
        if full:
            for g in c['groups']:
                assert max(map(abs,v))==int(g['entryCap'])
                orig=u[:];up=[F(0)]*d;down=[F(0)]*d;W=0
                for s in g['stages']:
                    q=int(s['q']);v,w,span=direct(v,q);now=inverse(v)
                    assert (w,span)==(int(s['moves']),int(s['rankSpan']))
                    total=F(0)
                    for a,(before,after) in enumerate(zip(u,now)):
                        assert (after-before)%q==0
                        delta=F(after-before,q);total+=abs(delta)
                        up[a]+=max(F(0),delta);down[a]+=max(F(0),-delta);labels+=1
                    assert total==F(s['chainAction']) and w<=total<=2*w
                    u=now;W+=w;directpasses+=1
                signed=sum(abs(a-b) for a,b in zip(up,down));returns=sum(min(a,b) for a,b in zip(up,down))
                assert signed/d==F(g['signedWeightedActionPerN'])
                assert returns/d==F(g['weightedReturnPerN'])
                assert F(sum(abs(a-b) for a,b in zip(orig,u)),d)==F(g['originalKeyNetDisplacementPerN'])
                assert F(W,d)==F(g['movesPerN']) and max(map(abs,v))==int(g['exitCap'])
            assert v==[0]*d;complete+=1
        else:
            stages=[s for g in c['groups'] for s in g['stages']]
            first=next(i for i,s in enumerate(stages) if int(s['moves']))
            for s in stages[:first]:
                q=int(s['q'])
                assert all(q+v[(r+q)%d]-v[r]>0 for r in range(d))
            s=stages[first];q=int(s['q']);out,w,span=direct(v,q);now=inverse(out)
            assert (w,span)==(int(s['moves']),int(s['rankSpan']))
            action=sum(F(abs(a-b),q) for a,b in zip(u,now))
            assert action==F(s['chainAction'])
            firstpasses+=1
        row=dict(H=H,d=d,name=c['name'],completeIndependentReplay=full,
                 largePartialScope=None if full else 'Only initial inert prefix and first active pass independently replayed.',
                 wholeMoveToScans=c['wholeMoveToScans'],largestBlockMoveToOwnScans=c['largestBlockMoveToOwnScans'])
        rows.append(row);print(json.dumps(row),flush=True)
    audit=dict(scope='Specific paid-group original-label histories; no uniform block or all-input upper.',
               completeIndependentHistories=complete,completeDirectPasses=directpasses,
               largerFirstActivePassReplays=firstpasses,allBlockMetadataChecks=metadata,
               directOriginalLabelChainCoordinates=labels,rows=rows,
               dataSHA256=hashlib.sha256(path.read_bytes()).hexdigest())
    (root/'scratch-root-balanced-burst-paid-block-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
