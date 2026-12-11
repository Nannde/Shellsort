"""Parameterized real pass merges steep runs despite all older dyadic anchors.

Self-contained count/output and literal finite tests. Periodic formula used
only with explicitly checked cap and endpoints, no candidate upper claim.
"""
from pathlib import Path
import json


def inventory(v,q):
    d=len(v);edges=[v[a]-v[(a-1)%d]>q for a in range(d)]
    cut=edges.index(False);ls=[];length=0
    for j in range(1,d):
        if edges[(cut+j)%d]:length+=1
        else:ls.append(length);length=0
    ls.append(length)
    return sum(l*(l+1)//2 for l in ls)


def closed(v,g):
    d=len(v);U=[0]*d;D=[0]*d;S=0
    for a in range(d):
        for k in range(1,1+(max(v)-min(v))//g):
            b=(a+k*g)%d;span=v[a]-v[b]-k*g
            if span>0:U[a]+=1;D[b]+=1;S+=span
    out=[None]*d
    for a in range(d):
        t=U[a]-D[a];b=(a+g*t)%d
        assert out[b] is None
        out[b]=v[a]-g*t
    assert sum(a*a for a in v)-sum(a*a for a in out)==2*g*S
    return out,sum(U)


def literal(x,g):
    y=x[:];W=0
    for i in range(g,len(x)):
        value,j=y[i],i
        while j>=g and y[j-g]>value:
            y[j]=y[j-g];j-=g;W+=1
        y[j]=value
    return y,W


def main():
    cases=[];phaseChecks=finite=0
    for k in list(range(1,21))+[32,64,128]:
        m=1<<(6*k);T=(m-1)//63
        assert 63*T==m-1 and T%8==1
        p=m-1;q=m//2-1;g=39*T
        v=[T*a for a in [9,63,-55,-17]]
        expected=[T*a for a in [22,48,-54,-16]]
        assert sum(v)==0 and len({(a+v[a])%4 for a in range(4)})==4
        assert p>g>q>0 and q%4==g%4==p%4==3
        for h in [m,p,2*m,2*m-1,4*m,4*m-1]:
            assert all(h+v[(a+h)%4]-v[a]>0 for a in range(4))
            phaseChecks+=1
        out,L=closed(v,g)
        assert out==expected and L==3
        pairs=[(a,k,(v[a]-v[(a+k*g)%4]-k*g)//T)
               for a in range(4) for k in range(1,1+(max(v)-min(v))//g)
               if v[a]-v[(a+k*g)%4]>k*g]
        assert pairs==[(1,1,15),(1,2,2),(1,3,1)]
        assert all(p+out[(a+p)%4]-out[a]>0 for a in range(4))
        assert inventory(v,q)==2 and inventory(out,q)==3
        H=lambda z:sum(max(z[a]-z[(a-1)%4]-q,0) for a in range(4))
        assert H(v)==29*T+1 and H(out)==13*T+1
        V=63*T
        cases.append(dict(k=k,m=str(m),T=str(T),q=str(q),g=str(g),
                          beforeInventory=2,afterInventory=3,movesPerPeriod=3,
                          oldStopLoss=str(H(v)),newStopLoss=str(H(out)),cap=str(V)))
        if k<=2:
            n=16*m;x=[i+v[i%4] for i in range(n)]
            # Execute all older legal dyadic and -1 anchors, larger first.
            older=sorted(set([h for e in range((n-1).bit_length()+1)
                              for h in [1<<e,(1<<e)-1] if m-1<=h<n]),reverse=True)
            for h in older:
                y,W=literal(x,h);assert y==x and W==0
            y,W=literal(x,g)
            assert all(y[i]==i+expected[i%4] for i in range(4*V,n-4*V))
            for h in older:assert all(y[i]<y[i+h] for i in range(n-h))
            finite+=1
    result=dict(parameterizedDyadicFamilies=len(cases),oldAnchorPhaseChecks=phaseChecks,
                finiteFullOlderDyadicPrefixOrbits=finite,cases=cases,
                scope='Steep-run count birth on real retained-prefix pass; convex hinge decreases.')
    Path('scratch-root-steep-run-anchored-birth-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in result.items() if k!='cases'},indent=2))


if __name__=='__main__':main()
