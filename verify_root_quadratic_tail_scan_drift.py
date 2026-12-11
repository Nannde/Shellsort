"""Independent literal audit of a closed quadratic actual-tail scan drift.

No constructor, laboratory, DP, or old verifier import. Writes its own audit;
do not rerun after registration freezes it.
"""
from pathlib import Path
import json


def source(t):
    x=[]
    for a in range(t):x.extend([a,4*t+a,5*t+a,t+a,8*t+a,2*t+a])
    for a in range(t):x.extend([3*t+a,11*t+a,6*t+a,7*t+a,10*t+a,9*t+a])
    return x


def insertion(x,g):
    a=list(x);w=c=records=0
    for r in range(g):
        for i in range(r+g,len(a),g):
            key=a[i];j=i
            while j>=g:
                c+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;w+=1
            if j<g:records+=1
            a[j]=key
    assert c==w+max(len(x)-g,0)-records
    return a,w,c,records


def inv(x):
    return sum(x[i]>x[j] for i in range(len(x)) for j in range(i+1,len(x)))


def tail(x):
    a,R,C2,r2=insertion(x,2);b,S,C1,r1=insertion(a,1)
    assert b==list(range(len(x))) and S==inv(a)
    assert R==inv(x[::2])+inv(x[1::2])
    # Independent exact rank-selection credits for the completed parity sort.
    E=O=credits=0
    for site in sorted(range(len(x)),key=x.__getitem__):
        if site%2==0:credits+=max(O-E,0);E+=1
        else:credits+=max(E-O-1,0);O+=1
    assert credits==S
    return R,S,C2+C1,r2,r1


def losses(x,t):
    m=6*t
    first=[range(0,m,2),range(1,m,2)]
    second=[range(m,2*m,2),range(m+1,2*m,2)]
    def loss(layers):
        return sum(x[i]<x[j] for layer in layers for i in layer for j in layer if i<j)
    LA=loss(first);LB=loss(second)
    C=sum(x[j]<x[i] for p in [0,1] for i in first[p] for j in second[p])
    L0=sum(x[0]<x[j] for j in first[0] if j>0)+sum(x[m]<x[j] for j in second[0] if j>m)
    return LA,LB,C,L0


def main():
    rows=[];positions=oldarcs=passes=moves=comparisons=0
    for t in range(1,97):
        n=12*t;m=6*t;q=m-1;k=3*t;x=source(t)
        assert sorted(x)==list(range(n))
        y,w,c,rec=insertion(x,q)
        expected=list(x)
        for a in range(t):
            for r in [1,4]:
                i=6*a+r;j=i+q
                expected[i],expected[j]=expected[j],expected[i]
        assert y==expected and w==2*t and c==6*t+1 and rec==2*t
        for z in [x,y]:
            for g in [m,m+1,n-1]:
                assert all(z[i]<z[i+g] for i in range(n-g))
                oldarcs+=n-g
            positions+=n
        rx,sx,cx,_,_=tail(x);ry,sy,cy,r2,r1=tail(y)
        assert rx==ry==9*t*t-2*t
        assert sx==3*t*t-t and sy==5*t*t-t and sy-sx==2*t*t
        assert rx+sx==12*t*t-3*t and ry+sy==14*t*t-3*t
        assert r2==1 and r1==0 and cy==14*t*t+21*t-4
        stock=(6*t*t-2*t,6*t*t-2*t,3*t*t,6*t-2)
        assert losses(x,t)==losses(y,t)==stock
        LA,LB,C,L0=stock
        assert rx==2*k*(k-1)-LA-LB+C
        target=(3*k*k+k)//2;M=(7*k*k-3*k)//2
        Ex=target-(sx+C-L0);Ey=target-(sy+C-L0)
        Dx=M-rx-sx;Dy=M-ry-sy
        assert (Ex,Ey)==((15*t*t+17*t-4)//2,(11*t*t+17*t-4)//2)
        assert (Dx,Dy)==((39*t*t-3*t)//2,(35*t*t-3*t)//2)
        assert Ex-Ey==Dx-Dy==2*t*t
        cur=x;W=Ctotal=0
        for j,g in enumerate([m+1,m,q,2,1]):
            cur,ww,cc,_=insertion(cur,g);W+=ww;Ctotal+=cc;passes+=1
            if j<2:assert ww==0
            if j==2:assert cur==y and ww==2*t
        assert cur==list(range(n)) and W==14*t*t-t and Ctotal==14*t*t+39*t-4
        moves+=W;comparisons+=Ctotal
        rows.append(dict(t=t,n=n,q=q,passMoves=w,passComparisons=c,
                         tailBefore=rx+sx,tailAfter=ry+sy,tailGain=2*t*t,
                         fullWordMoves=W,fullWordComparisons=Ctotal))
    result=dict(scope='All-t analytic family rejects constant scan/C allowances for actual (2,1) tail drift on the two-old-gap domain; no all-word optimum claim.',
                leanVerified=False,cases=len(rows),oldOrderArcs=oldarcs,
                checkpointPositions=positions,literalFullWordPasses=passes,
                literalFullWordMoves=moves,literalFullWordComparisons=comparisons,rows=rows)
    Path('scratch-root-quadratic-tail-scan-drift-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({key:result[key] for key in result if key!='rows'},ensure_ascii=False))


if __name__=='__main__':main()
