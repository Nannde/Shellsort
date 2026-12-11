"""Independent exhaustive checks for the g=2q-1 same-source formulas."""
from math import comb
import json
from pathlib import Path

def source(t,q):
    L=2*t
    return tuple(L*(q-1-i%q)+i//q for i in range(L*q))

def insertion(x,word):
    a=list(x); W=C=0
    for g in word:
        for i in range(g,len(a)):
            key=a[i]; j=i
            while j>=g:
                C+=1
                if a[j-g]<key: break
                a[j]=a[j-g]; j-=g; W+=1
            a[j]=key
    return tuple(a),W,C

def closure(N,G):
    ok=[False]*N; ok[0]=True
    for i in range(1,N):
        ok[i]=any(i>=g and ok[i-g] for g in G)
    return ok

def basis(N,H,G):
    ok=closure(N,G); q=min(G)
    return tuple(e for e in range(H,H+q) if not ok[e])

def formula(t,q):
    h=(t+1)//2
    W=t*(t+1)*(2*t+1)//6
    C=W+2*t*q-2*q-2*t+2
    D=h*(t-1)*q+h*(h+1)//2
    return W,C,D,C-D

def main():
    checks=0
    # Literal insertion checks stay deliberately small; the displayed
    # identities are proved for all t,q by the residue/chain argument above.
    for t in range(1,16):
        for q in range(2*t,4*t+3):
            x=source(t,q); N=len(x); H=t*q; g=2*q-1
            assert sorted(x)==list(range(N))
            y,W,C=insertion(x,(g,))
            fW,fC,fD,fDelta=formula(t,q)
            assert (W,C)==(fW,fC)
            B=basis(N,H,(q,)); Bp=basis(N,H,(q,g))
            assert B==tuple(H+r for r in range(1,q))
            h=(t+1)//2
            assert Bp==tuple(H+r for r in range(1,q-h))
            D=sum(N-e for e in B)-sum(N-e for e in Bp)
            assert D==fD
            _,_,C0=insertion(x,B)
            _,_,C1=insertion(y,Bp)
            assert C1-C0==-D
            assert C-D==fDelta
            checks+=1
    # The negative-net regime is already present at q=2t from t=8 onward.
    for t in range(8,1000):
        q=2*t
        assert formula(t,q)[3] < 0
    result={"checks":checks,"negative_q_eq_2t_from":8,"leanVerified":False,
            "scope":"exact same-source net comparison for g=2q-1"}
    Path('scratch-root-long-generator-net-saving-audit.json').write_text(
        json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(result)

if __name__=='__main__': main()
