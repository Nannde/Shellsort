"""Independent literal audit of the one-move actual-tail reserve drift.

Writes its own audit: do not rerun after registered bytes are frozen.
"""
from pathlib import Path
import json


def family(k):
    n=4*k;v=[None]*n
    v[0]=4*k-5
    for i in range(1,2*k-1):v[i]=i-1
    v[2*k-1]=2*k-2
    v[2*k]=4*k-4;v[2*k+1]=4*k-3
    for t in range(k-2):
        v[2*k+2+2*t]=2*k-1+t
        v[2*k+3+2*t]=3*k-3+t
    v[4*k-2]=4*k-2;v[4*k-1]=4*k-1
    assert sorted(v)==list(range(n))
    return v


def insertion(x,g):
    y=list(x);w=c=records=0;exchanges=[]
    for i in range(g,len(y)):
        key=y[i];j=i
        while j>=g:
            c+=1
            if y[j-g]<key:break
            exchanges.append((j-g,j,y[j-g],key))
            y[j]=y[j-g];j-=g;w+=1
        if j<g:records+=1
        y[j]=key
    assert c==w+len(x)-g-records
    return y,w,c,records,exchanges


def inversions(x):
    return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))


def statistics(x,k):
    a,b,c,d=0,0,0,0
    first=[list(range(0,2*k,2)),list(range(1,2*k,2))]
    second=[list(range(2*k,4*k,2)),list(range(2*k+1,4*k,2))]
    LA=sum(x[i]<x[j] for layer in first for r,i in enumerate(layer) for j in layer[r+1:])
    LB=sum(x[i]<x[j] for layer in second for r,i in enumerate(layer) for j in layer[r+1:])
    C=sum(x[j]<x[i] for p in [0,1] for i in first[p] for j in second[p])
    L0=sum(x[0]<x[j] for j in first[0][1:])+sum(x[2*k]<x[j] for j in second[0][1:])
    return LA,LB,C,L0


def tail(x,k):
    y,R,C2,records2,_=insertion(x,2)
    z,S,C1,records1,_=insertion(y,1)
    assert z==list(range(4*k))
    assert R==inversions(x[::2])+inversions(x[1::2])
    assert S==inversions(y)
    # Separate S calculation from rank credits; same source labels.
    E=O=credits=0
    for site in sorted(range(4*k),key=x.__getitem__):
        if site%2==0:
            credits+=max(O-E,0);E+=1
        else:
            credits+=max(E-O-1,0);O+=1
    assert credits==S
    return R,S,C2+C1,records2,records1


def main():
    rows=[];oldarcs=positions=passes=shifts=totalcomparisons=0
    for k in range(4,129):
        n=4*k;q=2*k-1;x=family(k);y,w,c,rec,ex=insertion(x,q)
        expected=list(x);expected[0],expected[q]=expected[q],expected[0]
        assert y==expected and w==1 and c==2*k+1 and rec==1
        assert ex==[(0,q,4*k-5,2*k-2)]
        for image in [x,y]:
            for g in [2*k,2*k+1,n-1]:
                assert all(image[i]<image[i+g] for i in range(n-g))
                oldarcs+=n-g
            positions+=n
        rx,sx,cx,_,_=tail(x,k);ry,sy,cy,r2,r1=tail(y,k)
        assert rx==ry==4*k-7 and sx==(k*k-5*k+14)//2 and sy==k*(k-1)//2
        assert rx+sx==k*(k+3)//2 and ry+sy==(k*k+7*k-14)//2
        assert ry+sy-rx-sx==2*k-7 and cy==ry+sy+8*k-5 and r2==r1==1
        expectedstats=((k-1)**2,k*k-3*k+4,k-2,1)
        assert statistics(x,k)==statistics(y,k)==expectedstats
        LA,LB,C,L0=expectedstats
        assert rx==2*k*(k-1)-LA-LB+C
        M=(7*k*k-3*k)//2;target=(3*k*k+k)//2
        Dx=M-rx-sx;Dy=M-ry-sy
        Ex=target-(sx+C-L0);Ey=target-(sy+C-L0)
        assert (Dx,Dy)==(3*k*(k-1),3*k*k-5*k+7)
        assert (Ex,Ey)==(k*k+2*k-4,k*k+3)
        assert Dx==(LA+LB-L0)+Ex and Dy==(LA+LB-L0)+Ey
        cur=x;W=Ctot=0
        for j,g in enumerate([2*k+1,2*k,q,2,1]):
            cur,ww,cc,_,_=insertion(cur,g);W+=ww;Ctot+=cc;passes+=1
            if j<2:assert ww==0
            if j==2:assert cur==y and ww==1
        assert cur==list(range(n))
        assert W==(k*k+7*k-12)//2 and Ctot==(k*k+35*k-24)//2
        shifts+=W;totalcomparisons+=Ctot
        rows.append(dict(k=k,n=n,q=q,activePassMoves=w,activePassComparisons=c,
                         tailBefore=rx+sx,tailAfter=ry+sy,gain=2*k-7,
                         fullWordMoves=W,fullWordComparisons=Ctot))
    audit=dict(scope='One genuine complete-pass move causes unbounded actual suffix drift; scans allowance NOT excluded.',
               leanVerified=False,familyCases=len(rows),oldOrderArcs=oldarcs,
               originalCheckpointPositions=positions,literalFullWordPasses=passes,
               literalFullWordMoves=shifts,literalFullWordComparisons=totalcomparisons,rows=rows)
    Path('scratch-root-exact-tail-reserve-one-move-drift-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({z:audit[z] for z in audit if z!='rows'},ensure_ascii=False))


if __name__=='__main__':main()
