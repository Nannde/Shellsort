"""One common first-band word, exact ordinary fields, q-order carry risk.

Pure diagnostic. Does not run a frozen verifier or certify an asymptotic bound.
The state graph is the full normalized retained-q graph, not a cut quotient.
"""
from itertools import permutations
from math import exp, log
from scratch_root_rank_block_cycle_envelope import graph_at_modulus


def fields(graph, word):
    q=graph['q']; totals=[]
    for original in graph['states']:
        a=list(original); rr=list(range(q)); f=[0]*q
        for g in word:
            t,s=divmod(g,q)
            e=[a[i]-a[(i-s)%q]-t-int(i<s) for i in range(q)]
            u=[max(0,v) for v in e]
            for j,r in enumerate(rr):
                left=int(e[r]>=0);right=int(e[(r+s)%q]>0)
                if left+right>1:
                    # An illegal marked extension is irrelevant to graph fields.
                    continue
                f[j]+=left;rr[j]=(r-s*left+s*right)%q
            a=[a[i]-u[i]+u[(i+s)%q] for i in range(q)]
        totals.append(f)
    return [totals[u][r] for u,v,r,_ in graph['edges']]


def carry_residual(graph,f,baseline=0):
    height=[sum(a) for a in graph['states']]
    carry=[(1+height[u]-height[v])//graph['q'] for u,v,r,_ in graph['edges']]
    out=[[] for _ in height]
    for j,(u,v,r,_) in enumerate(graph['edges']):
        if not carry[j]:out[u].append((v,f[j]-baseline))
    h=[0]*len(height)
    for u in sorted(range(len(h)),key=height.__getitem__):
        for v,w in out[u]:h[v]=max(h[v],h[u]+w)
    R=[f[j]-baseline+h[u]-h[v] for j,(u,v,r,_) in enumerate(graph['edges']) if carry[j]]
    return R,h


def logsumexp(xs):
    m=max(xs);return m+log(sum(exp(v-m) for v in xs))


def run(q,kappa=.25):
    H=q*(q-1)//2; basis=[g for g in range(H,H+q) if g//q<g%q]
    graph=graph_at_modulus((q,q+1),max_states=1000000,max_work=None)
    assert graph['status']=='exact'
    samples=[];byedge=None
    for word in permutations(basis):
        f=fields(graph,word)
        R,h=carry_residual(graph,f)
        risk=[kappa*q*log(1+max(0,r)/q) for r in R]
        if byedge is None:byedge=[[] for _ in R]
        for a,b in zip(byedge,risk):a.append(b)
        samples.append(dict(word=word,maxR=max(R),maxh=max(h),logmass=logsumexp(risk)))
    m=len(samples); logmeanmass=logsumexp([s['logmass'] for s in samples])-log(m)
    logmaxedgemoment=max(logsumexp(x)-log(m) for x in byedge)
    best=min(samples,key=lambda x:x['logmass'])
    # A selected common word has all carry residual <= this exact real risk bound.
    selected_price=exp(best['logmass']/(kappa*q))-1
    print(dict(q=q,states=len(graph['states']),edges=len(graph['edges']),carries=len(byedge),words=m,
               kappa=kappa,log_mean_mass_per_q=logmeanmass/q,
               log_max_edge_moment_per_q=logmaxedgemoment/q,
               best_word=best['word'],best_maxR_per_q=best['maxR']/q,
               worst_maxR_per_q=max(s['maxR'] for s in samples)/q,
               selected_risk_density_bound=selected_price),flush=True)


if __name__=='__main__':
    import sys
    for q in map(int,sys.argv[1:] or ['4','6','8']):run(q)
