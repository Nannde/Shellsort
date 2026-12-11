"""Independent audit for the paid <q,q+1> closure package."""
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent

def closure(N, gens):
    ok=[False]*N; ok[0]=True
    for d in range(1,N):
        ok[d]=any(d>=g and ok[d-g] for g in gens)
    return ok

def insertion(x,g):
    a=list(x); w=c=0
    for i in range(g,len(a)):
        key=a[i]; j=i
        while j>=g:
            c+=1
            if a[j-g]<key: break
            a[j]=a[j-g]; j-=g; w+=1
        a[j]=key
    return tuple(a),w,c

def held_entry(N, old):
    # Distinct rank assignment satisfying every old forward edge.
    # Place positions by a stable topological order of the old chains.
    indeg=[0]*N; adj=[[] for _ in range(N)]
    for g in old:
        for i in range(N-g):
            adj[i].append(i+g); indeg[i+g]+=1
    q=[i for i in range(N) if indeg[i]==0]; out=[]
    while q:
        i=q.pop(); out.append(i)
        for j in adj[i]:
            indeg[j]-=1
            if indeg[j]==0:q.append(j)
    assert len(out)==N
    x=[0]*N
    for rank,pos in enumerate(out): x[pos]=rank
    return tuple(x)

def main():
    audit=dict(leanVerified=False, parameterPairs=0, exactBasisChecks=0,
               symbolicScanChecks=0, literalScanChecks=0,
               rectangularHeldEntryChecks=0, rectangularBasisMoveChecks=0)
    for q in range(2,33):
        for t in range(1,33):
            H=t*q; N=2*H
            ok=closure(N,(q,q+1))
            B=[H+r for r in range(q) if not ok[H+r]]
            expected=[H+r for r in range(t+1,q)] if t<q-1 else []
            assert B==expected
            b=len(B)
            P=(N-q)+(N-q-1)+sum(N-g for g in B)
            closed=4*t*q-2*q-1+b*t*q-b*(t+q)//2
            assert 2*P==2*closed
            assert sum(N-g for g in B)==b*t*q-b*(t+q)//2
            audit['parameterPairs']+=1; audit['exactBasisChecks']+=1
            audit['symbolicScanChecks']+=1
            # On N=2H, every basis gap has chain length at most two, so
            # literal comparison count is exactly N-g for any entry.
            x=tuple(reversed(range(N)))
            total=0
            for g in B:
                _,_,c=insertion(x,g); assert c==N-g; total+=c
            assert total==sum(N-g for g in B)
            audit['literalScanChecks']+=1
    for H in range(8,65,4):
        for q in range(2,H//2+1):
            if H%q: continue
            t=H//q; N=3*H+1
            B=[H+r for r in range(q)
               if not closure(N,(q,q+1))[H+r]]
            # The span barrier requires every older gap >=2H to be held,
            # not merely the first one.
            x=held_entry(N,tuple(range(2*H,N)))
            for g in B:
                y,w,c=insertion(x,g)
                assert w<=N//2 and c<=w+N-g
                audit['rectangularBasisMoveChecks']+=1
            audit['rectangularHeldEntryChecks']+=1
    path=ROOT/'scratch-root-paid-consecutive-semigroup-closure-package-audit.json'
    path.write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(audit,ensure_ascii=False))

if __name__=='__main__': main()
