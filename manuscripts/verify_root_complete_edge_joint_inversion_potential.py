"""Independent complete-word numeric audit of joint Phi and color boundary.

No old source/verifier imports. Exact marginal recurrence and closed forms
are implemented here separately from direct Phi and C++ numeric reference.
"""
from pathlib import Path
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,permutations
from math import factorial
import subprocess
import tempfile
import json

ROOT=Path(__file__).resolve().parent


@lru_cache(None)
def A(p,q):
    if p==0 or q==0:return F(0)
    return ((p-1)*A(p-1,q-1)+1+B(p-1,q-1))/p


@lru_cache(None)
def B(s,t):
    if s==0 or t==0:return F(0)
    return (A(s,t)+t*B(s-1,t-1))/(t+1)


def phi(x,P):
    left=sorted(x[:P],reverse=True)
    right=sorted(x[P:])
    return sum((F(1,max(p,j)) for p,a in enumerate(left,1)
                for j,b in enumerate(right,1) if a>b),F(0))


def rank_sum(x,P):
    left=set(x[:P]);p=P;q=0;fee=F(0)
    for a in sorted(x):
        if a in left:fee+=A(p,q);p-=1
        else:fee+=B(p,q);q+=1
    return fee


def shell(x,H,word):
    a=list(x);moves=0
    for d in word:
        gap=H+d
        for i in range(gap,2*H):
            key=a[i];j=i
            while j>=gap and a[j-gap]>key:
                a[j]=a[j-gap];j-=gap;moves+=1
            a[j]=key
    return a,moves


def main():
    h=[F(0)]
    for i in range(1,257):h.append(h[-1]+F(1,i))
    curlchecks=closedforms=0
    for p in range(1,65):
        for q in range(65):
            curl=B(p,q)+A(p,q+1)-A(p,q)-B(p-1,q)
            assert curl==F(1,max(p,q+1));curlchecks+=1
            if 0<q<p:
                assert A(p,q)==(h[p-1]-h[p-q]+F(q+1,p))/2
                closedforms+=1
    with tempfile.TemporaryDirectory(prefix='shell395-') as td:
        exe=Path(td)/'complete-edge-reference.exe'
        subprocess.run(['g++','-O3','-std=c++17',str(ROOT/'scratch-root-complete-edge-joint-reference.cpp'),'-o',str(exe)],
                       check=True,capture_output=True,text=True)
        proc=subprocess.run([str(exe)],check=True,capture_output=True,text=True)
    rows=[json.loads(s) for s in proc.stdout.splitlines()]
    for row in rows:
        P,Q=row['P'],row['Q'];x=row['input']
        assert row['words']==factorial(P*Q)
        assert F(row['movesSum'],row['words'])==phi(x,P)==rank_sum(x,P)
    states=bellman=maxchecks=0
    for P in range(1,5):
        for Q in range(1,5):
            N=P+Q;r=min(P,Q);s=max(P,Q);peak=F(0)
            for L in combinations(range(N),P):
                R=sorted(set(range(N))-set(L));x=list(L)+R
                v=phi(x,P)
                assert v==rank_sum(x,P);states+=1
                peak=max(peak,v)
                count=0;drop=F(0)
                for i in range(P):
                    for j in range(P,N):
                        if x[i]>x[j]:
                            y=list(x);y[i],y[j]=y[j],y[i]
                            drop+=v-phi(y,P);count+=1
                assert drop==count;bellman+=1
            K=2*r-h[r]+r*(h[s]-h[r])
            assert peak==K<=P+Q-h[r];maxchecks+=1
    # Additional physical permutations, without collapsing them to side sets.
    for x in permutations(range(6)):
        v=phi(x,3);drop=F(0);count=0
        for i in range(3):
            for j in range(3,6):
                if x[i]>x[j]:
                    y=list(x);y[i],y[j]=y[j],y[i]
                    drop+=v-phi(y,3);count+=1
        assert drop==count;bellman+=1
    colorwords=familychecks=0
    examples=[]
    for H in range(1,81):
        x=list(range(1,2*H,2))+list(range(0,2*H,2))
        y,moves=shell(x,H,[0])
        delta=sum((F(1,max(p,H+1-p)) for p in range(1,H+1)),F(0))
        assert moves==H and phi(x,H)-phi(y,H)==delta<=2
        assert all(y[i]<y[H+j] for i in range(H) for j in range(i,H))
        if H%2==0:
            k=H//2;assert delta==2*(h[2*k]-h[k])
        else:
            k=H//2;assert delta==2*(h[2*k+1]-h[k+1])+F(1,k+1)
        familychecks+=1
        if H<=7:
            for word in permutations(range(H)):
                yy,mm=shell(x,H,word)
                assert yy==y and mm==H;colorwords+=1
        if H in [2,3,10,80]:examples.append(dict(H=H,moves=H,phiDrop=str(delta)))
    # An explicit exposure-prefix test for uniform remaining edge laws.
    conditional=0
    P=Q=2;edges=[(i,j) for i in range(P) for j in range(P,P+Q)]
    for x in permutations(range(4)):
        for word in permutations(range(4)):
            y=list(x)
            for cut in range(5):
                if cut:
                    i,j=edges[word[cut-1]]
                    if y[i]>y[j]:y[i],y[j]=y[j],y[i]
                remaining=word[cut:];total=0;num=0
                for suffix in permutations(remaining):
                    z=list(y);c=0
                    for edge in suffix:
                        i,j=edges[edge]
                        if z[i]>z[j]:z[i],z[j]=z[j],z[i];c+=1
                    total+=c;num+=1
                assert F(total,num)==phi(y,2);conditional+=1
    audit=dict(scope='Exact joint complete random-EDGE potential; constant-multiple color-drift transfer FALSE',
               leanVerified=False,curlIdentities=curlchecks,additionalAClosedForms=closedforms,
               fullWordNumericStates=len(rows),fullWordNumericHistories=sum(r['words'] for r in rows),
               completeRankSideStates=states,currentStateBellmanChecks=bellman,
               rectangularMaximumChecks=maxchecks,conditionalExposedPrefixLaws=conditional,
               colorBoundaryFamilyParameters=familychecks,completeSmallColorWords=colorwords,
               colorBoundaryExamples=examples,
               exactFormula='E_EDGE W = sum_[L_p>R_j] 1/max(p,j)',
               maximum='2r-h_r+r(h_s-h_r) < P+Q',
               unresolved='General colored-chain joint potential and final main/secondary bounds')
    (ROOT/'scratch-root-complete-edge-joint-inversion-potential-audit.json').write_text(
        json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))


if __name__=='__main__':main()
