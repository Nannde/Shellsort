"""Fresh discovery: matching in mutually extreme actual inversion edges.

No registered verifier imported. No asymptotic bound is assumed.
"""
import random, json, argparse

def rarity_matching(l,r,alpha):
    q=len(l)
    out=[[j for j in range(i,q) if r[j]<l[i]] for i in range(q)]
    inc=[[i for i in range(j+1) if l[i]>r[j]] for j in range(q)]
    edges=[[] for _ in l]
    for i in range(q):
        for j in out[i]:
            a=sum(r[k]<=r[j] for k in out[i])
            b=sum(l[k]>=l[i] for k in inc[j])
            if a<=alpha*(len(out[i])+1) and b<=alpha*(len(inc[j])+1):
                edges[i].append(j)
    # Vertex-disjoint column pairs, not bipartite matching with duplicate roles.
    # This mutual-rank relation is a SUPERSET of true quantile bad pairs;
    # it is not assumed transitive. Use exact branch recursion q<=24.
    graph=[set() for _ in l]
    for i in range(q):
        for j in edges[i]:graph[i].add(j);graph[j].add(i)
    def solve(active):
        if not active:return 0
        i=max(active,key=lambda u:len(graph[u]&active))
        neighbors=graph[i]&active
        if not neighbors:return 0
        rest=active-{i}
        return max(solve(rest),max(1+solve(rest-{j}) for j in neighbors))
    return solve(frozenset(range(q))),edges

def run(q,count,alpha,seed):
    rng=random.Random(seed);best=(-1,None)
    for _ in range(count):
        p=rng.sample(range(2*q),2*q)
        l=[min(p[i],p[q+i]) for i in range(q)]
        r=[max(p[i],p[q+i]) for i in range(q)]
        m,edges=rarity_matching(l,r,alpha)
        if m>best[0]:best=(m,dict(left=l,right=r,edges=edges))
    return dict(q=q,count=count,alpha=alpha,maxmatching=best[0],ratio=best[0]/(alpha*q),witness=best[1])

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('q',type=int)
    p.add_argument('--count',type=int,default=1000);p.add_argument('--alpha',type=float,default=.125)
    p.add_argument('--seed',type=int,default=191019728)
    a=p.parse_args();print(json.dumps(run(a.q,a.count,a.alpha,a.seed)))
