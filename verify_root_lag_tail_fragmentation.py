"""One fixed-lag inversion fragments into linearly many unit intervals.

All real earlier gaps >=N/2 leave the same original input fixed. This is a
tail-to-unit-strip barrier, not a lower against the burst candidate.
"""
from pathlib import Path
import json


def insertion(x,q):
    y=x[:];W=C=0
    for i in range(q,len(x)):
        value,j=y[i],i
        while j>=q:
            C+=1
            if y[j-q]<=value:break
            y[j]=y[j-q];j-=q;W+=1
        y[j]=value
    return y,W,C


def main():
    parameters=prefixes=tailchecks=0;rows=[]
    for k in list(range(1,33))+[64,128]:
        m=2*k+1;n=2*m
        x=list(range(0,n,2))+list(range(1,n,2))
        assert sum(x[i]>x[i+1] for i in range(n-1))==1
        # ALL legal old gaps >=m, actually execute each on this original input.
        for g in range(n-1,m-1,-1):
            y,W,C=insertion(x,g)
            assert y==x and W==0 and C==n-g
            prefixes+=1
        y,W,C=insertion(x,2)
        expected=[]
        for j in range(k):expected += [4*j,4*j+1,4*j+3,4*j+2]
        expected += [4*k,4*k+1]
        assert y==expected and W==k*(k+1)
        assert C==k*k+5*k-1
        assert sum(y[i]>y[i+1] for i in range(n-1))==k
        oldPairs=[(x[i],x[i+1]) for i in range(n-1) if x[i]>x[i+1]]
        newPairs=[(y[i],y[i+1]) for i in range(n-1) if y[i]>y[i+1]]
        assert oldPairs==[(n-2,1)]
        assert newPairs==[(4*j+3,4*j+2) for j in range(k)]
        for u in range(n+1):
            for v in range(u,n+1):
                old=sum(a>=v and b<u for a,b in oldPairs)
                new=sum(a>=v and b<u for a,b in newPairs)
                assert old==int(u>=2 and v<=n-2)
                assert new==int(u==v and u in range(3,4*k,4))
                assert new<=old<=1
                tailchecks+=1
        y1,W1,C1=insertion(y,1)
        assert y1==list(range(n)) and W1==k and C1==n-1+k
        old,W0,C0=insertion(x,m)
        assert old==x and W0==0
        assert W0+W+W1==k*k+2*k
        assert C0+C+C1==k*k+12*k+1
        rows.append(dict(k=k,N=n,actualGap2Moves=W,actualGap2Comparisons=C,
                         oldLag1Inversions=1,newLag1Inversions=k,
                         completingGap1Moves=W1,
                         completeWordMoves=W0+W+W1,
                         completeWordComparisons=C0+C+C1))
        parameters+=1
    result=dict(parameterizedFamilies=parameters,literalAllEarlierPrefixPasses=prefixes,
                exactLagTailChecks=tailchecks,rows=rows,
                scope='Tail coordinates all<=1 while lag1 unit count grows; not a burst-word counterexample.')
    Path('scratch-root-lag-tail-fragmentation-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='rows'},indent=2))


if __name__=='__main__':main()
