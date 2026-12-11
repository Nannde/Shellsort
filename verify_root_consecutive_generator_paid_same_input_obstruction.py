"""Independent literal long-chain acquisition and SAME-input comparison.

No frozen imports. Writes only a new audit file, before registration.
"""
from collections import Counter
from math import comb
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent

def source(t,q):
    L=2*t
    return tuple(L*(q-1-i%q)+i//q for i in range(L*q))

def insertion(x,word):
    a=list(x);W=C=0
    for g in word:
        assert 0<g<len(a)
        for i in range(g,len(a)):
            key=a[i];j=i
            while j>=g:
                C+=1
                if a[j-g]<key:break
                a[j]=a[j-g];j-=g;W+=1
            a[j]=key
    return tuple(a),W,C

def inverse_record_reference(x,g):
    inv=nonrecords=0
    for r in range(g):
        chain=x[r::g]
        inv+=sum(chain[i]>chain[j] for i in range(len(chain))
                 for j in range(i+1,len(chain)))
        least=chain[0]
        for v in chain[1:]:
            nonrecords+=v>least
            least=min(least,v)
    return inv,nonrecords

def closure(N,G):
    ok=[False]*N;ok[0]=True
    for i in range(1,N):ok[i]=any(i>=g and ok[i-g] for g in G)
    return ok

def basis(N,H,G):
    q=min(G);yes=closure(N,G)
    return tuple(e for e in range(H,H+q) if not yes[e])

def held(x,g):return all(x[i]<x[i+g] for i in range(len(x)-g))

def main():
    audit=Counter()
    cases=[(t,q) for t in range(1,13) for q in range(2*t,4*t+1)]
    cases += [(16,32),(24,48),(32,64),(48,96)]
    for t,q in cases:
        L=2*t;N=L*q;H=t*q;g=q+1
        x=source(t,q)
        assert sorted(x)==list(range(N)) and held(x,q)
        y,w,c=insertion(x,(g,))
        U=(q-1)*comb(L,2)
        assert w==U-comb(L,3)
        assert c==w+comb(L-1,2)
        assert held(y,q) and held(y,g)
        inv,nonrecords=inverse_record_reference(x,g)
        assert inv==w and nonrecords==comb(L-1,2)
        for a in range(1,L):
            starts=range(N-a*g)
            wrapped=sum(i%q+a>=q for i in starts)
            assert wrapped==a*(L-a-1)
            actual=sum(x[i]>x[i+a*g] for i in starts)
            assert actual==N-a*g-wrapped
            audit['independentLagCounts']+=1
        B=basis(N,H,(q,));Bp=basis(N,H,(q,g))
        assert B==tuple(H+r for r in range(1,q))
        assert Bp==tuple(H+r for r in range(t+1,q))
        D=sum(N-e for e in B)-sum(N-e for e in Bp)
        assert 2*D==2*t*t*q-t*(t+1)
        out0,w0,c0=insertion(x,B)
        out1,w1,c1=insertion(y,Bp)
        assert c+c1-c0==c-D
        assert 6*(c-D)==(t-1)*(6*t*q-8*t*t+7*t-6)
        if t>=2:assert c-D>0
        else:assert c-D==0
        assert all(held(out0,h) and held(out1,h) for h in range(H,N))
        # One shared original pays a maximum q-prefix and returns x.
        z=list(x)
        for r in range(q):
            z[r::q]=reversed(z[r::q])
        restored,wp,cp=insertion(z,(q,))
        assert restored==x and wp==cp==q*comb(L,2)
        _,_,ca=insertion(z,(q,)+B)
        _,_,cb=insertion(z,(q,g)+Bp)
        assert cb-ca==c-D
        audit['ordinarySameInputCases']+=1
        audit['commonPaidPrefixHistories']+=2
        audit['directInverseAndRecordChecks']+=1
        audit['literalMovesCounted']+=w+wp+w0+w1
        if q==2*t:
            assert 6*(c-D)==4*t**3+3*t*t-13*t+6
            audit['growingGeometryIdentities']+=1

    # Scaled gaps and independent physical residue components, including
    # generic basis colors not divisible by the scaling factor.
    for t,q in ((1,2),(2,4),(3,6),(4,8),(5,10)):
        x=source(t,q);n=len(x);H=t*q
        y,w,c=insertion(x,(q+1,))
        B=basis(n,H,(q,));Bp=basis(n,H,(q,q+1))
        D=sum(n-e for e in B)-sum(n-e for e in Bp)
        for d in range(1,6):
            X=tuple((i%d)*n+x[i//d] for i in range(n*d))
            Y,wd,cd=insertion(X,((q+1)*d,))
            assert wd==d*w and cd==d*c and held(X,q*d)
            BB=basis(n*d,H*d,(q*d,))
            BP=basis(n*d,H*d,(q*d,(q+1)*d))
            DD=sum(n*d-e for e in BB)-sum(n*d-e for e in BP)
            assert DD==d*D
            _,_,C0=insertion(X,BB);_,_,C1=insertion(Y,BP)
            assert cd+C1-C0==d*(c-D)
            audit['scaledPhysicalCases']+=1

    # Pure integer all-parameter symbolic checks at larger geometry.
    for t in range(1,257):
        for q in (2*t,2*t+1,3*t,10*t,t*t+2*t):
            C=(q-1)*comb(2*t,2)-comb(2*t,3)+comb(2*t-1,2)
            D=t*t*q-t*(t+1)//2
            assert 6*(C-D)==(t-1)*(6*t*q-8*t*t+7*t-6)
            assert (C-D>0)==(t>1)
            audit['largeExactParameterIdentities']+=1
    result=dict(scope='Exact paid q+1 acquisition exceeds SAME-input Apéry closure saving on a legal q-sorted family',
                leanVerified=False,**dict(audit))
    (ROOT/'scratch-root-consecutive-generator-paid-same-input-obstruction-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':main()
