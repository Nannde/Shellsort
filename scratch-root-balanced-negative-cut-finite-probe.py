"""Finite actual-input stress test of revised negative-cut T/m gate.

No resets: every actual candidate pass and all boundaries are retained.
These finite witnesses are NOT all-input maxima or an asymptotic theorem.
"""
from pathlib import Path
from fractions import Fraction as F
import random
import json
from verify_root_balanced_macro_drift_probe import word,sorted_pass,tail


def rank(values):
    assert len(set(values))==len(values)
    ranks={v:i for i,v in enumerate(sorted(values))}
    return [ranks[v] for v in values]


def sources(H):
    n=1<<H;gaps,K,R=word(n);m=n//(1<<K)
    yield 'reverse',list(reversed(range(n)))
    yield 'half-rotation',list(range(n//2,n))+list(range(n//2))
    yield 'odd-even-block',[n//2+i//2 if i%2==0 else i//2 for i in range(n)]
    rng=random.Random(368061+H)
    for j in range(2):
        x=list(range(n));rng.shuffle(x);yield f'random-{j}',x
    for d in [2,4,8,16,32]:
        if d>n:continue
        for divisor in [1,4]:
            A=2*max(2,m//divisor)-2
            yield f'finite-ramp-d{d}-a{divisor}',rank([
                i+A*(2*(i%d)-(d-1))//2 for i in range(n)])
    B=H//2;d=1<<B
    for name in ['bitreverse','gray']:
        code=[int(f'{r:0{B}b}'[::-1],2) if name=='bitreverse' else r^(r>>1) for r in range(d)]
        yield f'local-{name}',[code[i%d]*(n//d)+i//d for i in range(n)]


def main():
    rows=[]
    for H in [6,8,10,12]:
        n=1<<H;gaps,K,R=word(n)
        cuts={(1<<(H-j))-1:(1<<(H-j)) for j in range(K,H,K)};cuts[1]=1
        for name,x in sources(H):
            assert sorted(x)==list(range(n))
            cur=x;initialT=tail(x);entryT=initialT;scale=n;start=0;W=C=BW=BC=0;blocks=[];stages=[]
            for index,q in enumerate(gaps):
                cur,w,c=sorted_pass(cur,q);W+=w;C+=c;BW+=w;BC+=c
                stages.append(dict(gap=q,moves=w,comparisons=c))
                if q not in cuts:continue
                exitScale=cuts[q];exitT=tail(cur);P=index-start+1
                price=F(BW)+F(exitT,exitScale)-F(entryT,scale)
                blocks.append(dict(start=start,end=index+1,entryScale=scale,exitScale=exitScale,
                                   moves=BW,comparisons=BC,entryTail=entryT,exitTail=exitT,
                                   passes=P,price=str(price),priceToNP=str(price/(n*P))))
                BW=BC=0;entryT=exitT;scale=exitScale;start=index+1
            assert cur==list(range(n)) and start==len(gaps) and scale==1
            assert sum(F(b['price']) for b in blocks)==W-F(initialT,n)
            maximum=max(F(b['priceToNP']) for b in blocks)
            row=dict(H=H,n=n,name=name,K=K,R=R,originalInput=x,stages=stages,blocks=blocks,
                     maxBlockPriceToNP=str(maximum),wholeMoves=W,wholeComparisons=C,
                     scope='Specified actual finite input, all boundaries paid; not a uniform gate.')
            rows.append(row)
        Path('scratch-root-balanced-negative-cut-finite-probe.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
        selected=max([r for r in rows if r['H']==H],key=lambda r:F(r['maxBlockPriceToNP']))
        print(json.dumps(dict(H=H,cases=sum(r['H']==H for r in rows),name=selected['name'],
                              maxBlockRatio=selected['maxBlockPriceToNP'],
                              wholeMoves=selected['wholeMoves'],wholeComparisons=selected['wholeComparisons'])),flush=True)


if __name__=='__main__':main()
