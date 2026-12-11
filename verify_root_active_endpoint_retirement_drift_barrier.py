"""Independent ordinary arrays and single-color retirements for Phi+C A.

No frozen code or verifier imports. Direct weighted-pair Phi is checked
against threshold drop sums; active graph recomputed after each color.
"""
from pathlib import Path
from fractions import Fraction as F
import json


def build(m,M=None):
    if M is None:M=m**3
    H=2*M+m*m+1
    left=[None]*H;right=[None]*H
    for i in range(m):
        left[M+i]=H-m+2*i+1
        right[M+m*(i+1)]=H-m+2*i
    for t in range(M):
        left[M+m*m+1+t]=H+m+t
        right[t]=H-M-m+t
    low=iter(range(H-M-m));high=iter(range(H+m+M,2*H))
    left=[next(low) if a is None else a for a in left]
    right=[next(high) if a is None else a for a in right]
    x=left+right
    assert sorted(x)==list(range(2*H))
    return H,x


def inverse_graph(x,H):
    return {(i,j) for i in range(H) for j in range(i,H) if x[i]>x[H+j]}


def active_count(E):return len({v for i,j in E for v in (i,('R',j))})


def phi(x,H):
    # Independent definition395, not the interval-drop formula under test.
    L=sorted(x[:H],reverse=True);R=sorted(x[H:])
    return sum((F(1,max(p,j)) for p,a in enumerate(L,1)
                for j,b in enumerate(R,1) if a>b),F(0))


def color(x,H,d):
    y=list(x);fee=0;gap=H+d
    for i in range(gap,2*H):
        key=y[i];j=i
        while j>=gap and y[j-gap]>key:
            y[j]=y[j-gap];j-=gap;fee+=1
        y[j]=key
    return y,fee


def main():
    geometry=ordinary=retirement=phichecks=0;rows=[]
    # Small literal arrays allow full inverse-graph and direct-Phi checks.
    for m in range(2,6):
        H,x=build(m);M=m**3
        E=inverse_graph(x,H)
        expected={(M+i,M+m*(j+1)) for i in range(m) for j in range(i+1)}
        assert E==expected and active_count(E)==2*m
        assert sorted(m*(j+1)-i for i in range(m) for j in range(m))==list(range(1,m*m+1))
        base=phi(x,H);drop=F(0);retires=0
        for i in range(m):
            for j in range(i+1):
                d=m*(j+1)-i;y,fee=color(x,H,d)
                assert fee==1
                actual=base-phi(y,H)
                threshold=F(0)
                for n in range(x[H+M+m*(j+1)]+1,x[M+i]+1):
                    p=H-sum(a<n for a in x[:H]);q=sum(a<n for a in x[H:])
                    assert min(p,q)>=M
                    threshold+=F(1,max(p,q))
                assert actual==threshold<=F(2*(i-j)+1,M)
                E2=inverse_graph(y,H)
                diff=2*m-active_count(E2)
                formula=int(j==0)+int(j==0 and i>0)+int(i==m-1)+int(i==m-1 and j<m-1)
                assert diff==formula
                drop+=actual;retires+=diff
                ordinary+=1;retirement+=1;phichecks+=1
        assert retires==4*m-2
        assert drop<=F(m*(m+1)*(2*m+1),6*M)<=1
        fees=F(m*(m+1),2);G=fees-drop
        rows.append(dict(m=m,H=H,activeEdges=int(fees),totalPhiDrop=str(drop),
                         summedRetirement=retires,requiredEndpointCoefficient=str(G/retires)))
        geometry+=1
    # Direct local active arrays separately verify the exact total retirement
    # count up to much larger m, independent of huge inert embeddings.
    local=0;bounds=0
    for m in range(2,81):
        x=list(range(1,2*m,2))+list(range(0,2*m,2))
        retired=0
        for i in range(m):
            for j in range(i+1):
                y=x.copy();y[i],y[m+j]=y[m+j],y[i]
                leftactive=sum(a>min(y[m:]) for a in y[:m])
                rightactive=sum(b<max(y[:m]) for b in y[m:])
                retired+=2*m-leftactive-rightactive;local+=1
        assert retired==4*m-2
        M=m**3;intervals=sum((i+1)**2 for i in range(m))
        assert intervals==m*(m+1)*(2*m+1)//6
        assert F(intervals,M)<=1
        for C in [0,1,2,5]:
            if m>=8*C+4:
                assert F(m*(m+1),2)-1-C*(4*m-2)>0
                bounds+=1
    audit=dict(scope='All-size one-step drift barrier for fixed a Phi+B active-endpoint-count; not a total-cost lower',
               leanVerified=False,literalEmbeddedInputGeometries=geometry,
               literalOrdinaryActiveColorTransitions=ordinary,
               directWeightedPhiThresholdCrosschecks=phichecks,
               literalEndpointRetirementChecks=retirement,
               independentLocalRetirementTransitions=local,
               fixedCoefficientDivergenceChecks=bounds,rows=rows,
               asymptotic='required coefficient >= (m(m+1)/2-1)/(4m-2) ~ m/8',
               boundary='Actual complete active graph retains E W<2m; only local drift potential excluded')
    Path('scratch-root-active-endpoint-retirement-drift-barrier-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
