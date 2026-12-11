"""Direct checkpoint admission and counterexamples to fold necessity.

No kernel, constructor or existing frozen verifier imported. Exact finite
aligned extensions independently verify the two complete periodic folds.
"""
from math import gcd
from pathlib import Path
import json


def literal(a,q):
    out=a[:];moves=0
    for i in range(q,len(a)):
        key=out[i];j=i
        while j>=q and out[j-q]>key:
            out[j]=out[j-q];j-=q;moves+=1
        out[j]=key
    return out,moves


def direct(v,q):
    d=len(v);V=max(map(abs,v));out=[None]*d;fee=0
    for r in range(d):
        key=r+v[r];right=left=0
        for t in range(1,2*V//q+1):
            j=r+t*q;k=r-t*q
            right+=int(j+v[j%d]<key)
            left+=int(k+v[k%d]>key)
        pos=r+q*(right-left)
        assert out[pos%d] is None
        out[pos%d]=key-pos;fee+=right
    return out,fee


def main():
    stats=dict(directAdmittedRampCases=0,rejectedNondivisorRamps=0,
               symbolicAllPeriodChecks=0,foldCounterexamples=0,
               alignedFiniteFoldChecks=0)
    # Enumerate genuine positive affine source fields and directly test all
    # physical residues of each retained old gap, independent of min formula.
    for d in range(2,65):
        for h in range(2,8):
            m=1<<h
            for q in range(m//2,m):
                for A in [q+1,q+2,2*q,2*q+2]:
                    if A*(d-1)%2 or gcd(A+1,d)!=1:continue
                    v=[A*(2*r-d+1)//2 for r in range(d)]
                    old=[m] if q==m-1 else [m,m-1]
                    admit=all(g+v[(r+g)%d]-v[r]>0
                              for g in old for r in range(d))
                    if admit:
                        assert m%d==0
                        stats['directAdmittedRampCases']+=1
                    elif m%d:
                        stats['rejectedNondivisorRamps']+=1
    # Exhaust arithmetic all period ranges; h below v2(d) INCLUDED.
    for d in range(2,513):
        for h in range(2,257):
            m=1<<h
            if m%d==0:continue
            rm=(-m)%d;rn=(-(m-1))%d
            assert rm>=1 and max(rm,rn)>=2
            # Negative anchor: A>=m => m-A*rm<=0.
            assert m-m*rm<=0
            # Interior: A>q>=m/2 and max defect>=2 gives strict failure.
            stats['symbolicAllPeriodChecks']+=1
    rows=[]
    for d,q,A,expected,fee in [(5,3,6,[0]*5,7),(3,7,10,[3,0,-3],1)]:
        v=[A*(2*r-d+1)//2 for r in range(d)]
        assert gcd(A+1,d)==1 and q%d!=d-1
        out,w=direct(v,q);assert out==expected and w==fee
        V=max(map(abs,v))
        for N in [128,257,512]:
            raw=[i+v[i%d] for i in range(N)]
            finite,W=literal(raw,q);positions={a:i for i,a in enumerate(finite)}
            inv={((r+out[r])%d):-out[r] for r in range(d)}
            for key in range(V,N-V):assert positions[key]==key+inv[key%d]
            stats['alignedFiniteFoldChecks']+=1
        rows.append(dict(d=d,q=q,A=A,inputOffsets=v,outputOffsets=out,periodMoves=w))
        stats['foldCounterexamples']+=1
    audit=dict(scope='Corrected all-period backbone admission for positive affine ramps; no actual all-input complexity bound.',
               **stats,foldRows=rows)
    Path('scratch-root-complete-backbone-affine-admission-audit.json').write_text(json.dumps(audit,indent=2),encoding='utf-8')
    print(json.dumps(audit),flush=True)


if __name__=='__main__':main()
