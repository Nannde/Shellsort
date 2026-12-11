"""Exact MST products plus independent minimax closure on actual histories."""
from fractions import Fraction as F
import json
from verify_root_oct27_gray_wholeword_witnesses import gray
from verify_root_oct27_gray_compiled_cyclic_bill import direct


class Tree:
    def __init__(self,n):
        self.n=n
        self.adj=[{} for _ in range(n)]
        for i in range(1,n):self.adj[0][i]=n;self.adj[i][0]=n
        self.product=n**(n-1)
        self.ratio=F(1)
    def insert(self,a,b,delta):
        stack=[a];prev={a:None}
        while stack:
            v=stack.pop()
            if v==b:break
            for u in self.adj[v]:
                if u not in prev:prev[u]=v;stack.append(u)
        v=b;edges=[]
        while prev[v] is not None:
            u=prev[v];edges.append((self.adj[u][v],u,v));v=u
        bottleneck,u,v=max(edges)
        if delta<bottleneck:
            del self.adj[u][v];del self.adj[v][u]
            self.adj[a][b]=self.adj[b][a]=delta
            self.product=self.product//bottleneck*delta
            self.ratio*=F(bottleneck,delta)
        assert self.product*self.ratio==self.n**(self.n-1)
        return bottleneck


def replay(row):
    n,B=row['n'],row['B'];array=row['input'][:]
    p=list(range(n));size=[1]*n
    def root(i):
        while p[i]!=i:p[i]=p[p[i]];i=p[i]
        return i
    def join(i,j):
        i,j=root(i),root(j)
        if i==j:return
        if size[i]<size[j]:i,j=j,i
        p[j]=i;size[i]+=size[j]
    tree=Tree(n)
    distance=None
    if n<=64:
        distance=[[0 if i==j else n for j in range(n)] for i in range(n)]
    c=1
    while c<n:c*=B
    renewal=R=remaining=total=0
    seen_pairs=set()
    unit_remaining=0
    saved=[]
    while c>1:
        H=c//B
        for g in gray(c):
            if not H<=g<min(c,n):continue
            exceptional=g==3*(g&-g) and 3*g<c
            gaps=[g]
            if exceptional:
                gaps=[];h=g
                while h<c:gaps.append(h);h*=3
                gaps.reverse()
            for h in gaps:
                if h>=n:continue
                roots=[root(i) for i in range(n)]
                events=direct(array,h)
                for i,j,a,b in events:
                    delta=a-b
                    bn=tree.insert(a,b,delta)
                    if distance is not None:
                        assert bn==distance[a][b]
                        da=[distance[u][a] for u in range(n)]
                        db=[distance[u][b] for u in range(n)]
                        for u in range(n):
                            for v in range(n):
                                distance[u][v]=min(distance[u][v],max(da[u],delta,db[v]),max(db[u],delta,da[v]))
                    total+=1
                    isrenewal=bn>=2*delta
                    renewal+=isrenewal
                    if not exceptional and delta<H and roots[a]==roots[b]:
                        R+=1
                        if not isrenewal:
                            remaining+=1
                            if delta==1:
                                assert (a,b) in seen_pairs
                                unit_remaining+=1
                        elif len(saved)<5:saved.append(dict(a=a,b=b,delta=delta,bottleneck=bn,H=H))
                    seen_pairs.add((a,b))
                for i,j,a,b in events:join(a,b)
        c=H
    assert array==list(range(n))
    assert 2**renewal<=n**(n-1)
    assert R-remaining<=renewal
    return dict(n=n,B=B,total_moves=total,renewal=renewal,old_cyclic_thin=R,
                remaining_cyclic_thin=remaining,newly_paid=R-remaining,
                unit_remaining_direct_repeats=unit_remaining,
                final_tree_product=str(tree.product),sample_newly_paid=saved,
                independent_minimax_checked=distance is not None)


if __name__=='__main__':
    rows=[json.loads(s) for s in open('scratch-root-oct27-gray-wholeword-witnesses.jsonl',encoding='utf-8-sig')]
    results=[replay(row) for row in rows]
    out=dict(histories=len(results),results=results,
             scope='exact whole-history payment for renewal subset; remaining term unbounded')
    with open('scratch-root-oct27-historical-bottleneck-audit.json','w',encoding='utf-8') as f:
        json.dump(out,f,indent=2)
    print(json.dumps(dict(histories=len(results),largest=[r for r in results if r['n']==256])))
