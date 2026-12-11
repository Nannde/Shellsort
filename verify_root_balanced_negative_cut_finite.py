"""Independent literal verification of revised negative-cut finite ledgers.

No discovery/candidate/cost-kernel/old-verifier import. Not an all-input gate.
"""
from pathlib import Path
from fractions import Fraction as F
import random
import hashlib
import json


def inv(values):
    if len(values)<2:return list(values),0
    mid=len(values)//2;left,L=inv(values[:mid]);right,R=inv(values[mid:])
    out=[];i=j=0;total=L+R
    while i<len(left) and j<len(right):
        if left[i]<right[j]:out.append(left[i]);i+=1
        else:out.append(right[j]);j+=1;total+=len(left)-i
    return out+left[i:]+right[j:],total


def tail(x):
    even,R=inv(x[::2]);odd,S=inv(x[1::2]);y=[]
    for i in range(len(x)):
        y.append(even[i//2] if i%2==0 else odd[i//2])
    _,ordinary=inv(y)
    return R+S+ordinary


def insertion(x,g):
    y=list(x);W=C=0
    for root in range(g):
        for i in range(root+g,len(y),g):
            key=y[i];j=i
            while j>=g:
                C+=1
                if y[j-g]<key:break
                y[j]=y[j-g];j-=g;W+=1
            y[j]=key
    return y,W,C


def word(H):
    n=1<<H;K=1
    while (K+1)*2**(K+1)<=H:K+=1
    R=(H+K-1)//K;rng=random.Random(345061+n*1000003);gaps={1}
    for j in range(H):
        m=1<<(H-j)
        for g in [m,m-1]:
            if 0<g<n:gaps.add(g)
        if j%K:continue
        w=m//2;c=min(R,w)
        for a in range(c):
            g=rng.randrange(w+a*w//c,w+(a+1)*w//c)
            if g<n:gaps.add(g)
    return sorted(gaps,reverse=True),K,R


def main():
    file=Path('scratch-root-balanced-negative-cut-finite-probe.json');data=json.loads(file.read_text())
    cases=passes=blocks=positions=allW=allC=0;rows=[]
    for row in data:
        n=row['n'];H=row['H'];cur=row['originalInput'];gaps,K,R=word(H)
        assert n==1<<H and sorted(cur)==list(range(n)) and (K,R)==(row['K'],row['R'])
        assert gaps==[s['gap'] for s in row['stages']]
        cuts={(1<<(H-j))-1:(1<<(H-j)) for j in range(K,H,K)};cuts[1]=1
        initialT=tail(cur);entryT=initialT;scale=n;start=0;BW=BC=W=C=0;computed=[]
        for index,(g,stage) in enumerate(zip(gaps,row['stages'])):
            cur,w,c=insertion(cur,g)
            assert (w,c)==(stage['moves'],stage['comparisons'])
            W+=w;C+=c;BW+=w;BC+=c;passes+=1;positions+=n
            if g not in cuts:continue
            newscale=cuts[g];newT=tail(cur);P=index-start+1
            price=F(BW)+F(newT,newscale)-F(entryT,scale)
            block=dict(start=start,end=index+1,entryScale=scale,exitScale=newscale,
                       moves=BW,comparisons=BC,entryTail=entryT,exitTail=newT,
                       passes=P,price=str(price),priceToNP=str(price/(n*P)))
            assert block==row['blocks'][len(computed)]
            computed.append(block);blocks+=1
            BW=BC=0;scale=newscale;entryT=newT;start=index+1
        assert cur==list(range(n)) and start==len(gaps) and scale==1
        assert (W,C)==(row['wholeMoves'],row['wholeComparisons'])
        maximum=max(F(b['priceToNP']) for b in computed)
        assert maximum==F(row['maxBlockPriceToNP'])
        assert sum(F(b['price']) for b in computed)==W-F(initialT,n)
        rows.append(dict(H=H,name=row['name'],maxBlockPriceToNP=str(maximum),wholeMoves=W))
        cases+=1;allW+=W;allC+=C
    audit=dict(scope='68 specified finite original inputs with every actual pass and boundary; finite evidence only, not all-input upper.',
               sourceSHA256=hashlib.sha256(file.read_bytes()).hexdigest(),cases=cases,
               literalWholePasses=passes,exactNegativeCutBlocks=blocks,
               literalCheckpointPositions=positions,literalWholeMoves=allW,
               literalWholeComparisons=allC,rows=rows)
    Path('scratch-root-balanced-negative-cut-finite-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps({key:audit[key] for key in audit if key!='rows'}))


if __name__=='__main__':main()
