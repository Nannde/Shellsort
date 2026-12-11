"""Exploratory full-rank versus short-cycle fees; never a claimed upper.

Pure imports of frozen graph routines, no registered audits/writes.
All reported maxima are for the named finite graph/word only.
"""
from fractions import Fraction as F
from math import log
from random import Random
from scratch_root_rank_block_cycle_envelope import graph_at_modulus
from scratch_root_anchored_rank_transfer import certify_cycle_price

def transforms(G,g):
    q=G['q'];index={a:u for u,a in enumerate(G['states'])}
    edgeindex={(u,r):j for j,(u,v,r,w) in enumerate(G['edges'])}
    out=[]
    for u,v,r,w in G['edges']:
        a=G['states'][u];B={s+q*k for s in range(q) for k in range(a[s])}
        z=r+q*a[r]
        fee=z//g-sum(b<z and (z-b)%g==0 for b in B)
        counts={}
        for b in B:counts[b%g]=counts.get(b%g,0)+1
        znew=z%g+g*counts.get(z%g,0)
        Bnew={s+g*k for s,c in counts.items() for k in range(c)}
        aq=tuple(sum(b%q==s for b in Bnew) for s in range(q));shift=min(aq)
        anew=tuple(c-shift for c in aq)
        rnew=znew%q
        assert znew//q==aq[rnew]
        out.append((edgeindex[index[anew],rnew],fee))
    return out

def field(G,word,cache):
    paths=list(range(len(G['edges'])));fees=[0]*len(paths)
    for g in word:
        if g not in cache:cache[g]=transforms(G,g)
        T=cache[g]
        for e in range(len(paths)):
            paths[e],add=T[paths[e]];fees[e]+=add
    return dict(G,word=tuple(word),edges=[(u,v,r,fees[j]) for j,(u,v,r,w) in enumerate(G['edges'])])

def shortprice(G):
    q=G['q'];adj=[[] for a in G['states']]
    for u,v,r,w in G['edges']:adj[u].append((v,w))
    best=F(0)
    for start in range(len(adj)):
        todo=[(start,0,0)]
        while todo:
            u,l,w=todo.pop()
            if l==q:
                if u==start:best=max(best,F(w,q))
            else:todo.extend((v,l+1,w+c) for v,c in adj[u])
    return best

def run(R,trials=12,q=3):
    G=graph_at_modulus((q,R),(),max_states=10000,max_work=30000000)
    assert G['status']=='exact'
    c=(q-1)*(R-1);held=[True]+[False]*c
    for a in range(1,c+1):held[a]=any(a>=g and held[a-g] for g in (q,R))
    holes=[a for a in range(2,c) if not held[a]]
    rng=Random(20261017+R);cache={};best=None
    words=[(1,),tuple(2**a for a in range(R.bit_length()-2,-1,-1))]
    for t in range(trials):
        word=holes[:];rng.shuffle(word)
        if t%2:word=word[:max(1,min(len(word),R.bit_length()))]
        words.append(tuple(word)+(1,))
    best_ratio=None
    for word in words:
        H=field(G,word,cache)
        C=certify_cycle_price(H,max_cycle_work=40000000,max_cells=4000000)
        if C['status']!='exact':continue
        rho=F(C['mean']);small=shortprice(H);delta=rho-small
        rec=dict(q=q,R=R,word=word,full=str(rho),short=str(small),delta=str(delta),
                 delta_over_logR=float(delta)/log(R),cycle_length=C['cycleLength'])
        if best is None or delta>F(best['delta']):best=rec
        if small and (best_ratio is None or rho/small>best_ratio[0]):best_ratio=(rho/small,rec)
    if best_ratio is None:
        print(dict(status='UNKNOWN',q=q,R=R,reason='no completed exact cycle certificate'),flush=True)
        return
    print(dict(max_delta=best,max_ratio=str(best_ratio[0]),ratio_witness=best_ratio[1]),flush=True)

if __name__=='__main__':
    import sys
    for R in tuple(map(int,sys.argv[1:])) or (4,8,16,32):run(R)
