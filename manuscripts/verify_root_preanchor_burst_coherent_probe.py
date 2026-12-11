"""Independent same-set reorder and exact periodic whole-input replay.

No candidate, affine kernel, discovery driver or registered verifier import.
Finite input costs are not inferred from the periodic source values.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import hashlib
import json
import random


def construct(n):
    H=(n-1).bit_length();K=1
    while 1<<K<H+2:K+=1
    R=(H+K-1)//K;rng=random.Random(332061+n*1000003)
    word=[];used=set();dense=set()
    def add(q):
        if 0<q<n and q not in used:used.add(q);word.append(q)
    for j in range(H):
        m=1<<(H-j);add(m);samples=[]
        if j%K==0:
            width=m//2;count=min(R,width)
            for t in range(count):
                q=rng.randrange(width+t*width//count,width+(t+1)*width//count)
                if q<n:samples.append(q);dense.add(q)
        for q in sorted(set(samples)-{m-1},reverse=True):add(q)
        add(m-1)
    add(1)
    return word,H,K,R,dense


def direct(v,q):
    d=len(v)
    if all(q+v[(a+q)%d]-v[a]>0 for a in range(d)):return v[:],0,0
    length=d//gcd(d,q);P=length*q;out=[None]*d;W=S=0
    for root in range(gcd(d,q)):
        indices=[(root+j*q)%d for j in range(length)]
        values=[v[a]+j*q for j,a in enumerate(indices)]
        for i in range(length):
            for j in range(i+1,length):
                delta=values[i]-values[j]
                f=max(0,(delta+P-1)//P);b=max(0,(-delta-1)//P)
                W+=f+b
                S+=f*delta-P*f*(f-1)//2-b*delta-P*b*(b+1)//2
        residues=sorted(x%P for x in values);mass=sum(values)-sum(residues)
        assert mass%P==0 and len(set(residues))==length
        common,rotation=divmod(mass//P,length)
        ordered=residues[rotation:]+[x+P for x in residues[:rotation]]
        for j,a in enumerate(indices):out[a]=ordered[j]+common*P-j*q
    assert sum(out)==sum(v)==0 and S>=W
    assert sum(x*x for x in v)-sum(x*x for x in out)==2*q*S
    return out,W,S


def literal(a,word):
    b=a[:];W=C=0
    for q in word:
        for i in range(q,len(a)):
            value=b[i];j=i
            while j>=q:
                C+=1
                if b[j-q]<value:break
                b[j]=b[j-q];j-=q;W+=1
            b[j]=value
    assert b==sorted(b)
    return W,C


def main():
    root=Path(__file__).resolve().parent
    path=root/'scratch-root-preanchor-burst-coherent-probe.json'
    data=json.loads(path.read_text())
    old=json.loads((root/'scratch-root-burst-coherent-sawtooth-probe.json').read_text())
    old_by_H={c['H']:c for c in old}
    checks=finite=0;rows=[]
    for c in data:
        n=int(c['n']);word,H,K,R,dense=construct(n)
        assert word==list(map(int,c['word']))
        assert (H,K,R)==(c['H'],c['parameters']['K'],c['parameters']['R'])
        oldc=old_by_H[H];oldword=list(map(int,oldc['word']))
        assert set(word)==set(oldword) and len(word)==len(oldword)
        assert word[-1]==1 and len(word)==len(set(word))
        scans=sum(n-q for q in word);assert scans==sum(n-q for q in oldword)
        A=int(c['initialSlope']);d=c['d'];v=[A*(2*a-(d-1))//2 for a in range(d)]
        initial=v[:];W=0
        for q,w,s in zip(word,c['perPassMoves'],c['perPassRankSpans']):
            v,actual,span=direct(v,q)
            assert (actual,span)==(int(w),int(s))
            W+=actual;checks+=1
        assert v==[0]*d and sum(2*q*int(s) for q,s in zip(word,c['perPassRankSpans']))==sum(x*x for x in initial)
        assert F(W,d)==F(c['reorderedMovesPerN'])
        assert F(W,d)/F(scans,n)==F(c['exactMoveScanRatio'])
        assert F(W,d)/F(oldc['periodicMovesPerN'])==F(c['reorderedToDescendingMoves'])
        rows.append({k:c[k] for k in ['H','d','oldMovesPerN','reorderedMovesPerN','exactMoveScanRatio','reorderedToDescendingMoves']})
        print(json.dumps(rows[-1]),flush=True)
    rng=random.Random(345063)
    for n in [2,3,8,15,16,31,33,65,129,256]:
        word,H,K,R,dense=construct(n)
        for x in [list(range(n)),list(reversed(range(n))),rng.sample(range(n),n)]:
            w,c=literal(x,word)
            assert c>=w and c<=w+sum(n-q for q in word)
            finite+=1
    audit=dict(scope='Same fixed gap set and scans, new fixed order, specific exact periodic source costs only.',
               independentCompletePeriodicHistories=len(rows),directActualPasses=checks,
               literalFiniteInputHistories=finite,rows=rows,
               conclusion='Reordered fees higher on these five original sources; no asymptotic or all-input conclusion.',
               dataSHA256=hashlib.sha256(path.read_bytes()).hexdigest())
    (root/'scratch-root-preanchor-burst-coherent-probe-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in audit.items() if k!='rows'}),flush=True)


if __name__=='__main__':main()
